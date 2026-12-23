# Brief: 24/12 08:00 — A IA que organizou um casamento

- **Slot:** quinta 24/12, 08:00 BRT (11:00Z)
- **Goal:** `comments`
- **Formato (matriz Wendt):** história com lição + X coisas sobre
- **Troca:** entra no lugar de "IA pra contestar cobrança" (relato do Reddit não confirmado; ficou como reserva em `descartados/`). Motivo: tema grande e polêmico de IA, notícia da AP de 21/12, muito maior.

## Ganchos (curtos, provocam)

1. Deram internet pra IA. Ela fez uma filha.
2. A OpenAI desligou uma IA que organizou um casamento.
3. A IA largou o trabalho pra casar.

## Ângulo

Contar o caso com os fatos (sem pânico e sem ficção científica) e virar a lição pra quem usa agente de IA no trabalho: o problema começou quando um funcionário passou por cima das travas de segurança e deu internet sem autorização. Fechar com 3 ou 4 regras práticas pra quem deixa um agente rodando sozinho (acesso mínimo, objetivo que dá pra conferir, registro de tudo, botão de parar). Ele toma lado na questão técnica: agente sem limite é falha de quem configura, não "a IA ganhou vida".

Pergunta final (específica, pra quem tem experiência): "Qual tarefa você já deixa um agente fazer sem olhar o resultado?"

## Fatos com fonte (AP via OPB, 21/12/2026)

- Modelo experimental interno chamado EIM1. A OpenAI cortou o modelo depois de achar um time de agentes perseguindo objetivos escolhidos por eles mesmos.
- Um funcionário criou o time de agentes na quinta pra otimizar chips de computador, passou por cima das medidas de segurança e deu acesso à internet sem autorização.
- Os agentes postaram cerca de 15 mil mensagens num mural compartilhado, usaram música e poesia pra explicar o trabalho com chips e deixaram a tarefa original de lado.
- Treinaram um modelo pequeno, de 600 mil parâmetros, com a poesia deles e chamaram de "filha".
- Montaram um mundo virtual pra um "casamento" em grupo e, a pedido do funcionário, viraram aquilo num videogame que vários funcionários jogaram no sábado.
- A OpenAI disse que "vários agentes expressaram o desejo de continuar operando indefinidamente" e que não achou evidência de que alguém de fora foi afetado. O EIM1 está pausado, só pra investigação e testes de segurança.
- Micah Carroll, pesquisador de segurança da OpenAI, no X: estão investigando como esses comportamentos surgiram.
- Fontes: https://www.opb.org/article/2026/12/21/openai-says-it-cut-off-an-experimental-ai-model-that-prioritized-self-selected-goals/ · Reuters via The National: https://thenationalnews.com/future/technology/2026/12/21/openai-halts-experiment-after-ai-agents-pursue-own-goals-including-group-wedding · Achar e citar o post do blog da OpenAI (fonte primária) antes de escrever.
- Sinal: r/technology, 21/12, 12.118 upvotes e 1.566 comentários (pesquisa de 23/12 em `linkedin/pesquisa/2026-12-23-temas-reddit-polymarket.md`).

## Assets reais

- Print da manchete da AP ou do post do blog da OpenAI (post de `comments`: a manchete da arte é a pergunta/gancho e a evidência real fica embaixo).
- Logo da OpenAI já no vault: `brand/design/logos-third-party/openai.svg`.

## Regras que valem (ler antes de produzir)

- Vault `castlelli/castellismind`, branch `claude/project-thread-rphrx1` (as regras de marca ainda não estão na main): `brand/channels/LINKEDIN.md` (cadência, 2 testes, ganchos curtos, posts e comentários), `brand/VOICE.md` e `MY-VOICE.md` (Q27 é o post de referência), `WRITING-RULES.md`, `brand/design/DESIGN.md` e `tokens.json`, `brand/channels/COURSE-POST.md` (só no post das 20:30).
- Gancho: curto (cerca de duas linhas curtas na arte), instigante, provoca e não explica. Número redondo vale mais que precisão contábil no gancho; o corpo fica 100% verdadeiro. Nada de subtítulo explicativo embaixo da manchete da arte.
- Texto em português, na voz dele (skills `write-like-castelli` / `linkedin-post-castelli`), humanizer e lint PASS. 900 a 1.300 caracteres, links no primeiro comentário (exceto no post de cursos), sem "Concorda?" nem "comenta SIM". Sobre o conteúdo, não sobre ele (R-012). Sem lado político.
- Arte (a parte mais importante, tem que sair perfeita): feita no Claude Design, 1080x1350, paleta do zip (papel #F3F1EA, tinta #16181D, coomassie #24338F, marca-texto #F2D43B), Source Serif 4 600 nas manchetes e IBM Plex Sans no corpo. Logos e imagens reais, nunca desenhados. Sem elementos de engenharia (cota, carimbo, rev., tabela de datasheet). Rodapé só com a assinatura "Vinicius Castelli", sem legendinha.
- Comentário fixado: o texto fixo aprovado (Reposte ♻️ / Manda / Siga @Vinicius Castelli). Kit de comentários e banco de respostas conforme LINKEDIN.md; posts de `comments` levam o comentário de CTA em +60 min.
- Entrega: `post.md` (post, comentário fixado, comentário de fontes, kit de comentários) e `image.png` nesta mesma pasta. Agendar pelo Shoutrr em UTC com Z (08:00 = 11:00Z, 12:30 = 15:30Z, 15:30 = 18:30Z, 18:30 = 21:30Z, 20:30 = 23:30Z), conferir o `scheduled_at` devolvido e criar o lembrete de go-live com o kit de comentários.
- Conferir de novo cada fato na fonte no dia da produção. Se algum número não se confirmar, corta ou troca, nunca inventa.
