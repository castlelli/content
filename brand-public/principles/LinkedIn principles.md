---
type: principles
scope: shared
domain: linkedin
id_prefix: LI
load: on-demand
load_when: planning, writing, publishing or engaging on LinkedIn (load with Brand principles)
version: 1
date: 2026-12-29
tags: [principles]
---

# LinkedIn principles

Strategy, engagement, mechanics and tools for Castelli's LinkedIn. Purpose: the biggest faithful audience possible, then leads and job opportunities when he opens that phase. Craft of text and visuals: see [[Brand principles]].

## Rules

### MUST

- **LI-01** Every post gets the pinned comment, and its call to action is a repost. A post that cites sources also gets a separate source comment, unless the links are already in the text.
  Why: reposts are the growth lever, and he checks that every post has them.
- **LI-02** Publish a carousel as one PDF document post, never as several images.
  Why: a multi-image post doesn't swipe like a carousel; he deleted the one that went out that way.
- **LI-18** Make every art stunning, every time. Before showing one, view it at phone feed size beside top creators' posts from the same week and run a design critique pass (LI-17 tools). Fix every flagged issue; when the art wouldn't stop the scroll, redo it rather than patch it. Craft rules: BRAND-12 to BRAND-14.
  Why: he demands impeccable design on every post (29-12-2026); plain or repeated arts were sent back.

### SHOULD

- **LI-03** Put the first line alone above "ver mais", followed by two lines that hold only U+2800, so that the reader sees only that line. When there is an art, use its main headline as that line.
  Why: the fold is the hook; plain blank lines collapse.
- **LI-04** Balance each day between posts built for reactions and posts built for comments. A comment post ends with one open question.
  Why: reach and conversation need different posts.
- **LI-05** Optimize for reach and followers. Add no lead, sales or job-seeking asks until he says that phase has started.
  Why: growth comes first; asks now cost reach.
- **LI-06** Make posts published on the same day differ in layout, hero element and format. Don't reuse the previous day's mold.
  Why: a feed of look-alike arts was rejected three times.
- **LI-07** Pick topics by evidence of performance from current research (last30days), never at random. When better topics appear, replace unpublished posts and tell him which ones changed.
  Why: the plan should follow what is spreading now.
- **LI-08** Reply to every commenter who gives an opinion, nested replies included. Start with their first name, briefly credit their view, keep his position, keep it to two lines, and end on an open, reflective question. Keep the discussion alive rather than winning it. Don't reply to comments with no opinion (thanks, tips, tags).
  Why: replies drive reach, and stiff or combative ones were rejected.
- **LI-09** Put no repost or share ask in the post body. It lives in the pinned comment.
  Why: share bait in the body reads as AI-made and cheap.
- **LI-10** Schedule approved posts in Shoutrr through the no-AI schedule script, which uploads the art file directly from the post's note. Pass times in UTC ending in Z: Shoutrr ignores offsets.
  Why: scheduling through Shoutrr costs no agent tokens; offsets shifted posts by hours; the art never needs a public link.
- **LI-11** Leave pinned and source comments to the no-AI automation, which runs right after each slot and posts them through the official LinkedIn API. Run a per-post agent comment task only as a fallback, when the automation hasn't posted within minutes of the slot.
  Why: mechanical work shouldn't spend AI tokens.
- **LI-12** An agent's job per post is to write the text and the art and to schedule them. It sets no reminders or wake-ups per post.
  Why: anything more repeats work the tools already do.

### PREFER

- **LI-13** Formats that have worked for him: a viral third-party claim plus an opinion he has stated, and free certified courses from famous institutions.
  Why: these drew the most comments and reach.
- **LI-14** Reposts are native, tapped by him. The agent only sends him candidates (2 to 7 days old, top third of the last 14 days, once per post) and never reshares through the API.
  Why: the API can't make a native repost; its embed looked wrong.
- **LI-15** A screenshot of a post he sends counts as a request for a releitura: translated, in his brand and voice, adapted to a Brazilian audience, with credit to the author. Schedule it in the next free slot under BRAND-02's standing approval.
  Why: his standing request.
- **LI-16** Change strategy only after reviewing metrics over a fixed window, never on a single post.
  Why: one post is noise.
- **LI-17** Tools: linkedin-engage for comments, replies and PDF posts; last30days, content-scout and content-review for topics and reviews; marketingskills social as a reference only, where his rules win. For LI-18: impeccable (critique, polish) and design-critique to review, canvas-design and frontend-design for direction, always inside his palette and type.
  Why: checked and approved for this work.

## Examples

**LI-08**
- Do: "@Lucas, boa, a manutenção pesa mesmo. Mas será que isso vale pra todo time?"
- Don't: "Excelente ponto! 😂 Concordo 100%, mas você está errado porque..."

## Not covered here

- Hooks, voice, visuals, truthfulness and approvals: see [[Brand principles]] (BRAND-02, BRAND-03, BRAND-07).
- Slots, posts per day, language, exact comment texts and account details live in his personal channel notes.

## Changelog

- 29-12-2026 | v1 | first version, with LI-18 (design quality) added before merge
