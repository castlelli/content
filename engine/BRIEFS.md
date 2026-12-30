# Engine build briefs (30-12-2026)

Repo: castlelli/content (goes public). Integration branch: `claude/project-thread-kzbeju`.
Each worker owns only its files, works on its own branch `engine/<worker>` cut from the integration branch,
adds tests (`python -m pytest engine/tests -q` must pass), and pushes. Never commit secrets. Never touch files
another brief owns. Python 3.11+, standard library only unless the brief names a package (requests not allowed;
use urllib). Text in Portuguese in user-facing output, code comments may be English.

Privacy: this repo is public. Never add personal data. Only public post material lives here.

## Shared contracts (do not change without the orchestrator)

- `engine/config.json` (owned by orchestrator, already here): providers, roles, slots, paths.
- Post notes: `linkedin/AAAA-MM/AAAA-MM-DD/HHMM - Título.md`, YAML front matter (date, slot "HH:MM" BRT, stage,
  goal, image, alt, mold, shoutrr_id) and sections `# Post`, `# Pinned comment`, `# Source comment`.
  Art in that day's `media/`, sources in `fonte/<slug>/`.
- Engine scratch: `linkedin/_engine/` (ideas/, packets/, reviews/, runs/).
- Every script: `--help`, exit 0 ok, 2 bad input, 3 external failure; prints one JSON object on stdout when it
  returns data; logs to stderr.

---

## Brief A — Codex: free-model router, critic, asset fetchers

Files you own: `engine/llm.py`, `engine/critic.py`, `engine/assets.py`, `engine/tests/test_llm.py`,
`engine/tests/test_assets.py`, `engine/tests/test_critic.py`.

1. `llm.py`
   - `complete(role, messages, images=None, json_mode=False, max_tokens=1500) -> dict`
     returning `{"text", "provider", "model", "ms"}`. `images` = list of local PNG/JPG paths, sent as
     base64 `image_url` data URIs.
   - Providers are all OpenAI-compatible chat completions; read them from `config.json` `providers`
     (base_url, key_env, models). Gemini: `https://generativelanguage.googleapis.com/v1beta/openai`,
     Mistral: `https://api.mistral.ai/v1` (key env `MISTRAL_API_KEY`; GitHub Models was retired 09-08-2026), Groq:
     `https://api.groq.com/openai/v1`, Cerebras: `https://api.cerebras.ai/v1`.
   - `config.json` `roles` maps role -> ordered list of `provider:model`. Try in order; skip a provider whose key
     env is empty; on HTTP 429/5xx/timeout (45 s) go to the next; on 4xx other than 429 raise. If all fail raise
     `AllProvidersFailed`.
   - `json_mode=True`: ask for JSON, strip code fences, `json.loads`, retry once on parse error with the error in the
     prompt. Return parsed object in `"json"`.
   - Privacy guard: refuse (raise `PrivacyError`) any image path outside the repo's `linkedin/`, `engine/` or
     `brand-public/` folders, and any message text containing a term from env `NOGO_TERMS` (comma-separated,
     case-insensitive; may be empty).
   - Append one line per call to `linkedin/_engine/runs/llm-AAAA-MM-DD.jsonl` (role, provider, model, ms, ok) without
     the prompt text.
   - CLI: `llm.py --role draft --prompt-file p.md [--system-file s.md] [--image x.png] [--json]`.
   - Tests mock `urllib.request.urlopen`: fallback on 429, skip missing key, json retry, privacy guard.
2. `critic.py`
   - `score(art_png, phone_png, reference_dir, rubric_path="engine/prompts/critic.md") -> dict`
     `{"score": 1-10 float, "issues": [str], "stops_scroll": bool, "provider"}` using role `vision`, sending the art,
     its phone-size version and up to 4 reference images (newest files in `reference_dir`).
   - `pairwise(a_png, b_png) -> {"winner": "a"|"b", "why"}`; run it twice with order swapped, tie -> higher score.
   - `tournament(pngs) -> ranked list` (single elimination with pairwise, max 6 entries).
   - CLI: `critic.py score --art a.png --phone a_350.png` and `critic.py rank a.png b.png ...`.
   - The rubric prompt file is owned by the orchestrator; read it, don't write it.
3. `assets.py` (Playwright via `node` is allowed for screenshots: call `node engine/shot.mjs`, which you also own)
   - `fetch(request: dict, out_dir) -> {"path", "source_url", "credit", "kind"}`. Kinds:
     - `logo`: `{"name", "slug"?, "github"?, "url"?}` -> Simple Icons `https://cdn.simpleicons.org/<slug>` (SVG),
       else `https://github.com/<github>.png?size=256`, else the given URL. Never draw a logo.
     - `screenshot`: `{"url", "selector"?, "highlight"?: [text], "width"?: 1200}` -> PNG at deviceScaleFactor 2,
       cropped to the selector (default `article, main, body`), with each highlight text wrapped in a
       `#F2D43B` mark before the shot.
     - `photo`: `{"commons_file"}` -> download `https://commons.wikimedia.org/wiki/Special:FilePath/<file>?width=1600`
       through Playwright `request` (curl gets 429 from shared IPs); credit from the file page.
     - `credly`: `{"url"}` -> the page's `og:image`.
     - `pdf_page`: `{"url", "page"}` -> render with `pdftoppm` at 150 dpi.
     - `url`: `{"url"}` -> plain download.
   - Cache by sha1 of the request JSON in `out_dir`; write `assets.json` (request -> result) in `out_dir`.
   - CLI: `assets.py --request '<json>' --out dir`.
   - Tests mock network; one test runs `shot.mjs` on a local HTML file.

## Brief B — agy (Antigravity): gather and weekly review

Files you own: `engine/gather.py`, `engine/review.py`, `engine/shoutrr.py`, `engine/tests/test_gather.py`,
`engine/tests/test_review.py`.

1. `shoutrr.py`: tiny client for the Shoutrr REST API (`SHOUTRR_API` default
   `https://shoutrrr.tail1f5fca.ts.net/api/v1`, bearer `SHOUTRR_API_KEY`). `list_posts(since)`,
   `post_metrics(post_id)`. Docs: https://shoutrrr.tail1f5fca.ts.net/docs/api . Read-only.
2. `gather.py --date AAAA-MM-DD` (the production day, normally tomorrow):
   - Metrics: for post notes with `shoutrr_id` published 2 and 7 days before today, write `impressions_2d`,
     `reactions_2d`, `comments_2d`, `reposts_2d` (and `_7d`) into the YAML. Keep every other line of the note
     byte-identical.
   - Trends: run last30days if `LAST30DAYS_DIR` is set (`python3 $LAST30DAYS_DIR/scripts/last30days.py "<q>"
     --quick --auto-resolve --emit=json --save-dir ""` for each query in `config.json` `trends.queries`); always
     also pull Hacker News front page and top stories of the last 48 h via the Algolia API
     (`https://hn.algolia.com/api/v1/search?tags=front_page`), and the RSS feeds in `config.json` `trends.rss`.
   - Ideas: dedupe by URL and normalized title, drop anything published as a post in the last 30 days (search post
     notes' `# Source comment` URLs), then score each idea with `llm.complete("bulk", ...)` (import from
     `engine/llm.py`, Brief A; until it lands, write against that signature) using `engine/prompts/idea-score.md`
     (orchestrator-owned): `{"spread": 0-10, "value": 0-10, "polemic_ok": bool, "pillar", "format"}`.
     Ranking = spread*0.6 + value*0.4, political sides excluded (`polemic_ok=false` dropped).
   - Write `linkedin/_engine/ideas/AAAA-MM-DD.json`: list of `{title, url, source, points, published, score, spread,
     value, pillar, format, summary}` sorted by score, max 40.
   - Token expiry warning: if today >= `config.json` `tokens_warn_from`, add `"warnings"` to the JSON.
3. `review.py --week AAAA-Www`: reads post notes with metrics and their `mold`, `goal`, `slot`, `format`, `hook_type`
   fields, and `linkedin/_engine/runs/edits-*.jsonl` (lines `{note, chars_free, chars_final, edit_distance}`).
   Writes `linkedin/_engine/reviews/AAAA-Www.md` with tables: median impressions by mold, by slot, by goal, by
   hook_type, by format; top 3 and bottom 3 posts; mean edit distance this week vs last; molds unused for 14 days.
   No AI.
4. Tests with fixture notes in `engine/tests/fixtures/` (you own that folder).

## Brief C — Kiro: workflows and porting the no-AI automation

Files you own: `.github/workflows/*`, `engine/schedule.py`, `engine/autocomments.py`, `engine/ensure_comments.py`,
`engine/fallback_slot.sh`, `engine/li.py`, `engine/tests/test_schedule.py`, `archive/` (repo root), the root
`README.md`.

1. Port from castlelli/castellismind main (read-only source): `content/automation/linkedin/{schedule.py,
   autocomments.py,ensure_comments.py,fallback_slot.sh}` and `ai-prompts/skills/linkedin-engage/scripts/li.py`
   into `engine/`. Change paths: post notes live under `linkedin/` at this repo's root (env `POSTS_ROOT`, default
   `linkedin`); `li.py` is `engine/li.py`. Keep behavior identical otherwise. The orchestrator will hand you the
   castellismind files if you can't read that repo: they are also in `engine/_port/` once pushed.
2. Move the old layout to `archive/` with `git mv` (never delete): `linkedin/posts/`, `linkedin/agenda/`,
   `linkedin/descartados/`, `linkedin/pesquisa/`, `scripts/`, `.github/workflows/comments.yml`, old READMEs.
3. Workflows (all `workflow_dispatch` too; Node 22 + Python 3.12; cache pip and the Playwright browser):
   - `engine-gather.yml`: cron `0 7 * * *` (04:00 BRT). Runs only if `vars.ENGINE_ENABLED == 'true'` or dispatched.
     Clones `mvanhorn/last30days-skill` into `$RUNNER_TEMP` and sets `LAST30DAYS_DIR`. Runs
     `python engine/gather.py --date <tomorrow BRT>`. Commits `linkedin/_engine/` and changed notes.
   - `engine-produce.yml`: cron `30 7 * * *` and `30 9 * * *` (the second run exits 0 at once if tomorrow's packet
     exists). `npx playwright install --with-deps chromium`, `apt-get install poppler-utils`. Runs
     `python engine/produce.py --date <tomorrow BRT>`. Commits the day folder and `linkedin/_engine/`.
   - `engine-review.yml`: cron `0 10 * * 0`. Runs `python engine/review.py --week <last ISO week>`.
   - `linkedin-schedule.yml` and `linkedin-comments.yml`: same triggers, inputs and kill switch
     (`vars.COMMENTS_ENABLED`) as the castellismind versions, with the new paths. Ledger stays on branch
     `linkedin-ledger` of this repo.
   - `tests.yml`: on push and PR, `python -m pytest engine/tests -q` and `node engine/render.mjs --selftest`.
   - Secrets used: `GEMINI_API_KEY`, `GROQ_API_KEY`, `CEREBRAS_API_KEY`, `SHOUTRR_API_KEY`, `LINKEDIN_TOKEN`,
     `NOGO_TERMS`; `GITHUB_TOKEN` with `permissions: models: read, contents: write`. Vars: `ENGINE_ENABLED`,
     `COMMENTS_ENABLED`, `SHOUTRR_ACCOUNT`.
   - Concurrency group per workflow; commits as `github-actions[bot]` with message `engine: <job> <date>`;
     rebase-and-retry the push 3 times.
4. Root `README.md`: what the repo is (public engine room of Vinicius Castelli's LinkedIn), the folder map, how to
   pause (vars), which secrets to add. Portuguese, short.

## Orchestrator (Claude) keeps

`engine/molds/**`, `engine/render.mjs`, `engine/gates.py`, `engine/produce.py`, `engine/packet.py`,
`engine/prompts/**`, `engine/config.json`, `engine/README.md`, `brand-public/**`, `linkedin/` post notes, and the
final review and merge of every branch.
