# Brief: 25/12 08:00 — Quem demorou pra começar se saiu melhor

- **Slot:** sexta 25/12 (Natal), 08:00 BRT (11:00Z)
- **Goal:** `comments`
- **Formato:** processo (lição)
- **Origem:** mantido do plano (score 12/15). Bom pra manhã de Natal: leve, mas com ideia forte.

## Ganchos

1. Os mais lentos venceram.
2. Quem começou depois terminou melhor.
3. Pare de abrir o ChatGPT tão rápido.

## Ângulo

O estudo clássico dos anos 1960 com estudantes de arte (Getzels e Csikszentmihalyi): quem passou mais tempo explorando o problema antes de desenhar fez trabalhos melhores e teve carreira melhor. Liga com IA: a maioria abre o chat antes de saber o que quer. Fecha com um processo de 3 perguntas pra fazer antes do primeiro prompt.

Pergunta final: "Qual problema você resolveu rápido demais e depois descobriu que era outro?"

## Fatos com fonte

- fast.ai, 9/12/2026, sobre "problem finding": https://www.fast.ai/posts/2026-12-09-problem-finding/ (631 pontos no HN). Ler o post inteiro e tirar dele os números do estudo (o rascunho anterior cita alunos que exploraram por 50 dos 60 minutos: confirmar).
- Ir à fonte original do estudo (Getzels & Csikszentmihalyi, "The Creative Vision", 1976, e o artigo de seguimento) pra conferir o resultado de carreira antes de afirmar.

## Assets reais

- Reactions não, aqui é `comments`: manchete com o gancho e a evidência real embaixo (foto/print do estudo ou do post da fast.ai). Se não houver imagem real boa, uma ideia visual simples tipo relógio de 60 minutos com 50 em marca-texto.

## Regras que valem (ler antes de produzir)

- Vault `castlelli/castellismind`, branch `claude/project-thread-rphrx1` (as regras de marca ainda não estão na main): `brand/channels/LINKEDIN.md` (cadência, 2 testes, ganchos curtos, posts e comentários), `brand/VOICE.md` e `MY-VOICE.md` (Q27 é o post de referência), `WRITING-RULES.md`, `brand/design/DESIGN.md` e `tokens.json`, `brand/channels/COURSE-POST.md` (só no post das 20:30).
- Gancho: curto (cerca de duas linhas curtas na arte), instigante, provoca e não explica. Número redondo vale mais que precisão contábil no gancho; o corpo fica 100% verdadeiro. Nada de subtítulo explicativo embaixo da manchete da arte.
- Texto em português, na voz dele (skills `write-like-castelli` / `linkedin-post-castelli`), humanizer e lint PASS. 900 a 1.300 caracteres, links no primeiro comentário (exceto no post de cursos), sem "Concorda?" nem "comenta SIM". Sobre o conteúdo, não sobre ele (R-012). Sem lado político.
- Arte (a parte mais importante, tem que sair perfeita): feita no Claude Design, 1080x1350, paleta do zip (papel #F3F1EA, tinta #16181D, coomassie #24338F, marca-texto #F2D43B), Source Serif 4 600 nas manchetes e IBM Plex Sans no corpo. Logos e imagens reais, nunca desenhados. Sem elementos de engenharia (cota, carimbo, rev., tabela de datasheet). Rodapé só com a assinatura "Vinicius Castelli", sem legendinha.
- Comentário fixado: o texto fixo aprovado (Reposte ♻️ / Manda / Siga @Vinicius Castelli). Kit de comentários e banco de respostas conforme LINKEDIN.md; posts de `comments` levam o comentário de CTA em +60 min.
- Entrega: `post.md` (post, comentário fixado, comentário de fontes, kit de comentários) e `image.png` nesta mesma pasta. Agendar pelo Shoutrr em UTC com Z (08:00 = 11:00Z, 12:30 = 15:30Z, 15:30 = 18:30Z, 18:30 = 21:30Z, 20:30 = 23:30Z), conferir o `scheduled_at` devolvido e criar o lembrete de go-live com o kit de comentários.
- Conferir de novo cada fato na fonte no dia da produção. Se algum número não se confirmar, corta ou troca, nunca inventa.
