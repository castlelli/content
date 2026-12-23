# Brief: 27/12 12:30 — Computação virou carreira ruim?

- **Slot:** domingo 27/12, 12:30 BRT (15:30Z)
- **Goal:** `comments` (o dia tem 2 reactions e 1 comments nas releituras; este fecha 2 e 2)
- **Formato:** X coisas sobre (números) com posição clara
- **Troca:** entra no lugar de "250 currículos e 10 anos depois" (história pessoal sensível de terceiro, sobre tratamento; ficou em `descartados/`). Motivo: tema grande e polêmico de IA e carreira, com dados.

## Ganchos

1. Fazer computação ainda vale a pena?
2. Computação virou carreira ruim?
3. A IA matou o curso de computação?

## Ângulo

Os números de 2026 mostram a porta de entrada mais estreita (desemprego e subemprego de recém-formados, salário inicial menor nas áreas mais expostas à IA, matrícula em computação caindo). Ele toma lado: a carreira não morreu, a entrada mudou; quem chega agora precisa mostrar o que nenhum júnior precisava mostrar antes (projeto real, domínio de outra área, saber revisar código de IA). Sem lado político, só evidência e o que fazer.

Pergunta final: "Pra quem contrata em tech: o que um recém-formado precisa mostrar hoje pra você chamar?"

## Fatos com fonte

- NY Fed (2º tri de 2026, via Fortune 17/9/2026): subemprego de recém-formados em 42%, desemprego desse grupo em 5,6%, acima da taxa nacional. https://fortune.com/2026/09/17/ai-chatgpt-college-majors-retail-jobs/ (buscar a página do NY Fed "Labor Market for Recent College Graduates" e pegar a taxa específica de ciência da computação e engenharia de computação de lá).
- Matrícula de graduação em computação caiu 8,4% no 1º semestre de 2026 (mesma matéria). Goldman Sachs (jun/2026): matrícula em computação e programação caiu mais de 10% no ano letivo 2025-26.
- Paper do Census CES-WP-26-56 (set/2026): nos 10% de cursos mais expostos à IA, a chance de estar empregado um trimestre depois de formar caiu 5 pontos percentuais e o salário inicial caiu 13%.
- Sinal: r/cscareerquestions, 2/12, "Por que todo mundo acha que computação virou carreira ruim por causa da IA?", 533 comentários.
- Brasil: buscar um dado nacional recente (Brasscom sobre falta de profissionais, ou Caged de TI) pra dar o contraponto local. Se não achar dado confiável, deixa só os EUA e diz que são dados dos EUA.

## Assets reais

- Manchete com a pergunta e um gráfico real (série do NY Fed) embaixo, ou print da matéria.

## Regras que valem (ler antes de produzir)

- Vault `castlelli/castellismind`, branch `claude/project-thread-rphrx1` (as regras de marca ainda não estão na main): `brand/channels/LINKEDIN.md` (cadência, 2 testes, ganchos curtos, posts e comentários), `brand/VOICE.md` e `MY-VOICE.md` (Q27 é o post de referência), `WRITING-RULES.md`, `brand/design/DESIGN.md` e `tokens.json`, `brand/channels/COURSE-POST.md` (só no post das 20:30).
- Gancho: curto (cerca de duas linhas curtas na arte), instigante, provoca e não explica. Número redondo vale mais que precisão contábil no gancho; o corpo fica 100% verdadeiro. Nada de subtítulo explicativo embaixo da manchete da arte.
- Texto em português, na voz dele (skills `write-like-castelli` / `linkedin-post-castelli`), humanizer e lint PASS. 900 a 1.300 caracteres, links no primeiro comentário (exceto no post de cursos), sem "Concorda?" nem "comenta SIM". Sobre o conteúdo, não sobre ele (R-012). Sem lado político.
- Arte (a parte mais importante, tem que sair perfeita): feita no Claude Design, 1080x1350, paleta do zip (papel #F3F1EA, tinta #16181D, coomassie #24338F, marca-texto #F2D43B), Source Serif 4 600 nas manchetes e IBM Plex Sans no corpo. Logos e imagens reais, nunca desenhados. Sem elementos de engenharia (cota, carimbo, rev., tabela de datasheet). Rodapé só com a assinatura "Vinicius Castelli", sem legendinha.
- Comentário fixado: o texto fixo aprovado (Reposte ♻️ / Manda / Siga @Vinicius Castelli). Kit de comentários e banco de respostas conforme LINKEDIN.md; posts de `comments` levam o comentário de CTA em +60 min.
- Entrega: `post.md` (post, comentário fixado, comentário de fontes, kit de comentários) e `image.png` nesta mesma pasta. Agendar pelo Shoutrr em UTC com Z (08:00 = 11:00Z, 12:30 = 15:30Z, 15:30 = 18:30Z, 18:30 = 21:30Z, 20:30 = 23:30Z), conferir o `scheduled_at` devolvido e criar o lembrete de go-live com o kit de comentários.
- Conferir de novo cada fato na fonte no dia da produção. Se algum número não se confirmar, corta ou troca, nunca inventa.
