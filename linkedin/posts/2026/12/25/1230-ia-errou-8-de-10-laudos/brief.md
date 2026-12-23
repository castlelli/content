# Brief: 25/12 12:30 — A melhor IA errou 57 de 70 laudos

- **Slot:** sexta 25/12, 12:30 BRT (15:30Z)
- **Goal:** `reactions`
- **Formato:** X coisas sobre
- **Origem:** mantido do plano (score 12/15).

## Ganchos

1. A melhor IA errou 8 de cada 10 laudos.
2. Acerta 90% no raio-X. Erra 8 em 10 na tomografia.
3. Sua tomografia não está pronta pra IA.

## Ângulo

O contraste que todo mundo entende: no teste estreito (tem fratura ou não no raio-X) os melhores modelos acertam cerca de 90%; no laudo completo de tomografia, o melhor modelo entregou laudo limpo em só 13 de 70 casos. O que muda entre um teste e outro, e o que perguntar antes de confiar numa IA de saúde (qual tarefa exatamente foi testada, em que dado, comparado com quem). Fecha com uma linha limpa, sem pergunta.

## Fatos com fonte

- RadAI Bench, artigo atualizado em 18 e 22/12/2026: https://radaibench.org/articles/why-impressive-radiology-ai-scores-fall-apart-on-real-ct-reports/ (579 pontos e 354 comentários no HN, 16/12).
- Modelo mais forte testado: GPT-6.3 Astra (High). Em laudos completos de tórax e abdome com fatias amostradas: 13 de 70 limpos, 57 com pelo menos um erro grave e acionável (81,4%). Com os volumes 3D completos: 19 de 70 limpos.
- "Erro grave" = erro clinicamente acionável: achado importante que passou, anormalidade inventada, local errado; julgado por um juiz clínico automático contra o laudo original do radiologista.
- No raio-X de membros, os melhores modelos pegam "cerca de 90% das fraturas".
- Cuidado: o juiz é automático; dizer isso no corpo ou no comentário de fontes.

## Assets reais

- Uma ideia visual: grade de 70 quadradinhos, 57 em marca-texto (repetição estilo Wendt), ou o gráfico real do site.

## Regras que valem (ler antes de produzir)

- Vault `castlelli/castellismind`, branch `claude/project-thread-rphrx1` (as regras de marca ainda não estão na main): `brand/channels/LINKEDIN.md` (cadência, 2 testes, ganchos curtos, posts e comentários), `brand/VOICE.md` e `MY-VOICE.md` (Q27 é o post de referência), `WRITING-RULES.md`, `brand/design/DESIGN.md` e `tokens.json`, `brand/channels/COURSE-POST.md` (só no post das 20:30).
- Gancho: curto (cerca de duas linhas curtas na arte), instigante, provoca e não explica. Número redondo vale mais que precisão contábil no gancho; o corpo fica 100% verdadeiro. Nada de subtítulo explicativo embaixo da manchete da arte.
- Texto em português, na voz dele (skills `write-like-castelli` / `linkedin-post-castelli`), humanizer e lint PASS. 900 a 1.300 caracteres, links no primeiro comentário (exceto no post de cursos), sem "Concorda?" nem "comenta SIM". Sobre o conteúdo, não sobre ele (R-012). Sem lado político.
- Arte (a parte mais importante, tem que sair perfeita): feita no Claude Design, 1080x1350, paleta do zip (papel #F3F1EA, tinta #16181D, coomassie #24338F, marca-texto #F2D43B), Source Serif 4 600 nas manchetes e IBM Plex Sans no corpo. Logos e imagens reais, nunca desenhados. Sem elementos de engenharia (cota, carimbo, rev., tabela de datasheet). Rodapé só com a assinatura "Vinicius Castelli", sem legendinha.
- Comentário fixado: o texto fixo aprovado (Reposte ♻️ / Manda / Siga @Vinicius Castelli). Kit de comentários e banco de respostas conforme LINKEDIN.md; posts de `comments` levam o comentário de CTA em +60 min.
- Entrega: `post.md` (post, comentário fixado, comentário de fontes, kit de comentários) e `image.png` nesta mesma pasta. Agendar pelo Shoutrr em UTC com Z (08:00 = 11:00Z, 12:30 = 15:30Z, 15:30 = 18:30Z, 18:30 = 21:30Z, 20:30 = 23:30Z), conferir o `scheduled_at` devolvido e criar o lembrete de go-live com o kit de comentários.
- Conferir de novo cada fato na fonte no dia da produção. Se algum número não se confirmar, corta ou troca, nunca inventa.
