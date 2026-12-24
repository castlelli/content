# Brief: 26/12 18:30 — Ferramentas pagas com alternativa grátis

- **Slot:** sábado 26/12, 18:30 BRT (21:30Z)
- **Goal:** `reactions`
- **Formato:** lista de recursos
- **Origem:** mantido do plano (score 11/15, formato forte).

## Ganchos

1. Para de pagar por essas ferramentas.
2. Tudo isso tem versão grátis.
3. 7 assinaturas que você pode cancelar.

## Ângulo

Pares "pago → grátis e de código aberto", um por linha, com o que cada alternativa faz e uma ressalva honesta quando houver (ex.: precisa instalar). Só entra projeto ativo (commit recente, release em 2026). Fecha com "♻️ Salva pra não perder...".

## Fatos com fonte

- Base: https://github.com/awesome-selfhosted/awesome-selfhosted e Show HN de dezembro (ex.: https://news.ycombinator.com/item?id=50921190).
- Pares sugeridos na pesquisa (conferir cada um): Readwise, monday.com, NotebookLM, Grammarly, Linear. Outros candidatos com logo já no vault: AppFlowy (Notion), Immich (Google Fotos), LocalSend (AirDrop), Stirling-PDF (Adobe Acrobat), n8n (Zapier). Conferir licença e atividade no GitHub de cada um.
- Não chamar de "grátis" o que é só freemium.

## Assets reais

- Logos reais já no vault: `brand/design/logos-third-party/` (appflowy.png, immich.png, localsend.png, stirling-pdf.png, n8n.jpg, notion.svg). Baixar os que faltarem dos sites oficiais. Ideia visual: grade de pares pago → grátis.

## Regras que valem (ler antes de produzir)

- Vault `castlelli/castellismind`, branch `claude/project-thread-rphrx1` (as regras de marca ainda não estão na main): `brand/channels/LINKEDIN.md` (cadência, 2 testes, ganchos curtos, posts e comentários), `brand/VOICE.md` e `MY-VOICE.md` (Q27 é o post de referência), `WRITING-RULES.md`, `brand/design/DESIGN.md` e `tokens.json`, `brand/channels/COURSE-POST.md` (só no post das 20:30).
- Gancho: curto (cerca de duas linhas curtas na arte), instigante, provoca e não explica. Número redondo vale mais que precisão contábil no gancho; o corpo fica 100% verdadeiro. Nada de subtítulo explicativo embaixo da manchete da arte.
- Texto em português, na voz dele (skills `write-like-castelli` / `linkedin-post-castelli`), humanizer e lint PASS. 900 a 1.300 caracteres, links no primeiro comentário (exceto no post de cursos), sem "Concorda?" nem "comenta SIM". Sobre o conteúdo, não sobre ele (R-012). Sem lado político.
- Arte (a parte mais importante, tem que sair perfeita): feita no Claude Design, 1080x1350, paleta do zip (papel #F3F1EA, tinta #16181D, coomassie #24338F, marca-texto #F2D43B), Source Serif 4 600 nas manchetes e IBM Plex Sans no corpo. Logos e imagens reais, nunca desenhados. Sem elementos de engenharia (cota, carimbo, rev., tabela de datasheet). Rodapé só com a assinatura "Vinicius Castelli", sem legendinha.
- Comentário fixado: o texto fixo aprovado (Reposte ♻️ / Manda / Siga @Vinicius Castelli). Kit de comentários e banco de respostas conforme LINKEDIN.md; posts de `comments` levam o comentário de CTA em +60 min.
- Entrega: `post.md` (post, comentário fixado, comentário de fontes, kit de comentários) e `image.png` nesta mesma pasta. Agendar pelo Shoutrr em UTC com Z (08:00 = 11:00Z, 12:30 = 15:30Z, 15:30 = 18:30Z, 18:30 = 21:30Z, 20:30 = 23:30Z), conferir o `scheduled_at` devolvido e criar o lembrete de go-live com o kit de comentários.
- Conferir de novo cada fato na fonte no dia da produção. Se algum número não se confirmar, corta ou troca, nunca inventa.
