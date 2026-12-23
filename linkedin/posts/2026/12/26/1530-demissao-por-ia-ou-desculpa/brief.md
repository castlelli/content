# Brief: 26/12 15:30 — Demissão por IA ou desculpa?

- **Slot:** sábado 26/12, 15:30 BRT (18:30Z)
- **Goal:** `comments`
- **Formato:** X coisas sobre (números)
- **Origem:** mantido do plano. Não repetir aqui a lei da Califórnia: ela é o post de 28/12 12:30.

## Ganchos

1. As demissões caíram. As "por IA" dispararam.
2. Demitido pela IA. Ou pela desculpa?
3. A IA virou a desculpa preferida pra demitir?

## Ângulo

O paradoxo dos números: o total de cortes anunciados nos EUA caiu muito em 2026, mas os que citam IA mais que dobraram. A pergunta real: a IA está substituindo gente ou virou a justificativa que soa melhor pro investidor? Ele toma lado com evidência (pesquisa com executivos: a maioria cortou pelo que a IA ainda vai fazer, poucos pelo que ela já faz). Fecha com o que isso significa pra quem está começando (as portas de entrada fecham antes das demissões).

Pergunta final: "Na sua empresa, a IA já substituiu alguém de verdade ou só virou justificativa?"

## Fatos com fonte

- Challenger, Gray & Christmas, relatório de 3/12/2026 (jan a nov de 2026): 692.510 cortes anunciados, 41% menos que no mesmo período de 2025. Cortes atribuídos à IA: 142.393, cerca de 21% do total, alta de 160% sobre os 54.694 até nov/2025. Só em novembro: 75.321 cortes, 20.992 (28%) citando IA. https://www.ai-first.company/evidence/claim-checks/challenger-ai-job-cuts/ (ir ao release oficial da Challenger e citar ele).
- Pesquisa da HBR citada pelo O Tempo: 60% dos executivos cortaram pelo que a IA ainda vai fazer, 2% fizeram grandes cortes pelo que ela já faz. https://www.otempo.com.br/opiniao/2026/11/23/ia-nao-gera-demissao-em-massa-mas-fecha-portas-para-juniores (achar o artigo original da HBR e conferir os números).
- Cuidado: a Challenger conta pelo motivo que a empresa declarou. Dizer isso no corpo; é justamente o ponto.

## Assets reais

- Gráfico simples e real com as duas barras (total caindo, IA subindo), feito com os números da Challenger, ou print do release.

## Regras que valem (ler antes de produzir)

- Vault `castlelli/castellismind`, branch `claude/project-thread-rphrx1` (as regras de marca ainda não estão na main): `brand/channels/LINKEDIN.md` (cadência, 2 testes, ganchos curtos, posts e comentários), `brand/VOICE.md` e `MY-VOICE.md` (Q27 é o post de referência), `WRITING-RULES.md`, `brand/design/DESIGN.md` e `tokens.json`, `brand/channels/COURSE-POST.md` (só no post das 20:30).
- Gancho: curto (cerca de duas linhas curtas na arte), instigante, provoca e não explica. Número redondo vale mais que precisão contábil no gancho; o corpo fica 100% verdadeiro. Nada de subtítulo explicativo embaixo da manchete da arte.
- Texto em português, na voz dele (skills `write-like-castelli` / `linkedin-post-castelli`), humanizer e lint PASS. 900 a 1.300 caracteres, links no primeiro comentário (exceto no post de cursos), sem "Concorda?" nem "comenta SIM". Sobre o conteúdo, não sobre ele (R-012). Sem lado político.
- Arte (a parte mais importante, tem que sair perfeita): feita no Claude Design, 1080x1350, paleta do zip (papel #F3F1EA, tinta #16181D, coomassie #24338F, marca-texto #F2D43B), Source Serif 4 600 nas manchetes e IBM Plex Sans no corpo. Logos e imagens reais, nunca desenhados. Sem elementos de engenharia (cota, carimbo, rev., tabela de datasheet). Rodapé só com a assinatura "Vinicius Castelli", sem legendinha.
- Comentário fixado: o texto fixo aprovado (Reposte ♻️ / Manda / Siga @Vinicius Castelli). Kit de comentários e banco de respostas conforme LINKEDIN.md; posts de `comments` levam o comentário de CTA em +60 min.
- Entrega: `post.md` (post, comentário fixado, comentário de fontes, kit de comentários) e `image.png` nesta mesma pasta. Agendar pelo Shoutrr em UTC com Z (08:00 = 11:00Z, 12:30 = 15:30Z, 15:30 = 18:30Z, 18:30 = 21:30Z, 20:30 = 23:30Z), conferir o `scheduled_at` devolvido e criar o lembrete de go-live com o kit de comentários.
- Conferir de novo cada fato na fonte no dia da produção. Se algum número não se confirmar, corta ou troca, nunca inventa.
