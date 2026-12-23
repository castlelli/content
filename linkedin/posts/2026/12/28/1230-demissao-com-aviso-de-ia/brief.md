# Brief: 28/12 12:30 — Califórnia: demissão por IA vai ter que ser avisada

- **Slot:** segunda 28/12, 12:30 BRT (15:30Z)
- **Goal:** `reactions`
- **Formato:** X coisas sobre (a lei em 4 pontos)
- **Origem:** mantido do plano; timing: a lei vale em 1/1, quatro dias depois. Não repetir os números da Challenger (já usados em 26/12 15:30); pode citar aquele post de passagem.

## Ganchos

1. Em 4 dias, a demissão vai ter que dizer: "foi a IA".
2. Demitido por IA? Vai estar escrito.
3. A primeira lei que obriga a dizer "foi a IA".

## Ângulo

O que a lei exige, pra quem vale e o que ficou vago ("em parte substancial" não tem teste). Por que importa fora da Califórnia: a primeira vez que a IA aparece como causa oficial numa demissão, o que cria dado público pela primeira vez. Ele toma lado na questão técnica: medir é melhor que achar. Sem entrar em partido ou político (não citar quem assinou além do necessário). Linha final limpa, sem pergunta.

## Fatos com fonte

- SB 951, emenda ao Cal/WARN Act, vale a partir de 1/1/2027.
- Vale pros limites que já existiam: estabelecimentos com 75 ou mais funcionários e demissões de 50 ou mais pessoas em 30 dias.
- Quando a demissão em massa for causada "no todo ou em parte substancial" por IA ou automação, o aviso precisa trazer: a frase "This notice is for a technology displacement" no topo; número, cargo e local dos afetados; as funções que serão automatizadas; e o tipo de IA ou tecnologia usada.
- A lei não dá um teste pra "em parte substancial".
- Fontes: https://www.fisherphillips.com/en/insights/insights/california-employers-will-soon-need-to-say-when-ai-causes-a-mass-layoff · https://ogletree.com/insights-resources/blog-posts/california-amends-cal-warn-act-to-require-ai-and-automation-disclosures-in-layoff-notices/ · Gizmodo (fonte do plano original): https://gizmodo.com/employers-in-california-required-to-announce-ai-based-layoffs-starting-jan-1-2000852008 · conferir o texto da SB 951 no site do legislativo da Califórnia.

## Assets reais

- Ideia visual: um aviso de demissão real em branco com a frase "This notice is for a technology displacement" em marca-texto (texto real da lei, não um documento falso de empresa).

## Regras que valem (ler antes de produzir)

- Vault `castlelli/castellismind`, branch `claude/project-thread-rphrx1` (as regras de marca ainda não estão na main): `brand/channels/LINKEDIN.md` (cadência, 2 testes, ganchos curtos, posts e comentários), `brand/VOICE.md` e `MY-VOICE.md` (Q27 é o post de referência), `WRITING-RULES.md`, `brand/design/DESIGN.md` e `tokens.json`, `brand/channels/COURSE-POST.md` (só no post das 20:30).
- Gancho: curto (cerca de duas linhas curtas na arte), instigante, provoca e não explica. Número redondo vale mais que precisão contábil no gancho; o corpo fica 100% verdadeiro. Nada de subtítulo explicativo embaixo da manchete da arte.
- Texto em português, na voz dele (skills `write-like-castelli` / `linkedin-post-castelli`), humanizer e lint PASS. 900 a 1.300 caracteres, links no primeiro comentário (exceto no post de cursos), sem "Concorda?" nem "comenta SIM". Sobre o conteúdo, não sobre ele (R-012). Sem lado político.
- Arte (a parte mais importante, tem que sair perfeita): feita no Claude Design, 1080x1350, paleta do zip (papel #F3F1EA, tinta #16181D, coomassie #24338F, marca-texto #F2D43B), Source Serif 4 600 nas manchetes e IBM Plex Sans no corpo. Logos e imagens reais, nunca desenhados. Sem elementos de engenharia (cota, carimbo, rev., tabela de datasheet). Rodapé só com a assinatura "Vinicius Castelli", sem legendinha.
- Comentário fixado: o texto fixo aprovado (Reposte ♻️ / Manda / Siga @Vinicius Castelli). Kit de comentários e banco de respostas conforme LINKEDIN.md; posts de `comments` levam o comentário de CTA em +60 min.
- Entrega: `post.md` (post, comentário fixado, comentário de fontes, kit de comentários) e `image.png` nesta mesma pasta. Agendar pelo Shoutrr em UTC com Z (08:00 = 11:00Z, 12:30 = 15:30Z, 15:30 = 18:30Z, 18:30 = 21:30Z, 20:30 = 23:30Z), conferir o `scheduled_at` devolvido e criar o lembrete de go-live com o kit de comentários.
- Conferir de novo cada fato na fonte no dia da produção. Se algum número não se confirmar, corta ou troca, nunca inventa.
