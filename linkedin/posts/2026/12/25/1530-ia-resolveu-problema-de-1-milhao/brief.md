# Brief: 25/12 15:30 — A IA resolveu um problema de US$ 1 milhão?

- **Slot:** sexta 25/12, 15:30 BRT (18:30Z)
- **Goal:** `comments`
- **Formato:** X coisas sobre (o que foi provado e o que não foi)
- **Troca:** entra no lugar de "Crianças enjoando de vídeo de IA" (relatório de maio, velho; ficou em `descartados/`). Motivo: tema grande e polêmico de ciência e IA, desta semana.

## Ganchos

1. A IA resolveu um problema de US$ 1 milhão. Será?
2. 900 páginas que nenhum matemático conferiu.
3. A IA diz que resolveu. Os matemáticos não assinaram.

## Ângulo

O que a OpenAI diz (prova da parte do "posto" da conjectura de Birch e Swinnerton-Dyer, um dos Problemas do Milênio), o que a checagem por computador (Lean) garante e o que não garante, e por que o prêmio não sai agora (Clay exige publicação e dois anos de escrutínio). Ele toma lado na questão científica: verificação formal é enorme, mas ciência é aceitação pela comunidade, não anúncio. Sem hype e sem desdém.

Pergunta final: "Pra quem é da área: você aceitaria uma prova que só um computador conseguiu checar inteira?"

## Fatos com fonte

- OpenAI publicou o material em 19/12/2026; um modelo interno não lançado teria provado a igualdade do posto na conjectura de BSD para curvas elípticas sobre ℚ. O coeficiente principal da fórmula completa fica em aberto no caso geral.
- Manuscrito principal com cerca de 900 páginas (The Verge, citado pela TNW). Três artigos companheiros.
- 23.600 arquivos Lean. Um funcionário da OpenAI comparou os seis teoremas principais com versões de referência e todos bateram, mas escreveu que não rodou o Lean localmente.
- A OpenAI não disse que alguém de fora conferiu; o próprio repositório chama os manuscritos de "dados brutos de pesquisa" e avisa que partes não formalizadas podem ter problemas.
- Clay: exige publicação, pelo menos dois anos de escrutínio e aceitação geral. Não aceitou publicamente nada ainda. Prêmio: US$ 1 milhão.
- Fontes: https://thenextweb.com/news/openai-birch-swinnerton-dyer-rank-conjecture-proof · checagem do que foi verificado: https://opentools.ai/news/openai-birch-swinnerton-dyer-rank-conjecture-proof-lean-mit-check-what-is-verified · Achar o post/repo oficial da OpenAI e citar como fonte primária. Ver se já saiu reação de matemático conhecido desde 20/12 e usar se houver.

## Assets reais

- Print real da primeira página do manuscrito ou do repositório (evidência embaixo da pergunta). Logo OpenAI em `brand/design/logos-third-party/openai.svg`.

## Regras que valem (ler antes de produzir)

- Vault `castlelli/castellismind`, branch `claude/project-thread-rphrx1` (as regras de marca ainda não estão na main): `brand/channels/LINKEDIN.md` (cadência, 2 testes, ganchos curtos, posts e comentários), `brand/VOICE.md` e `MY-VOICE.md` (Q27 é o post de referência), `WRITING-RULES.md`, `brand/design/DESIGN.md` e `tokens.json`, `brand/channels/COURSE-POST.md` (só no post das 20:30).
- Gancho: curto (cerca de duas linhas curtas na arte), instigante, provoca e não explica. Número redondo vale mais que precisão contábil no gancho; o corpo fica 100% verdadeiro. Nada de subtítulo explicativo embaixo da manchete da arte.
- Texto em português, na voz dele (skills `write-like-castelli` / `linkedin-post-castelli`), humanizer e lint PASS. 900 a 1.300 caracteres, links no primeiro comentário (exceto no post de cursos), sem "Concorda?" nem "comenta SIM". Sobre o conteúdo, não sobre ele (R-012). Sem lado político.
- Arte (a parte mais importante, tem que sair perfeita): feita no Claude Design, 1080x1350, paleta do zip (papel #F3F1EA, tinta #16181D, coomassie #24338F, marca-texto #F2D43B), Source Serif 4 600 nas manchetes e IBM Plex Sans no corpo. Logos e imagens reais, nunca desenhados. Sem elementos de engenharia (cota, carimbo, rev., tabela de datasheet). Rodapé só com a assinatura "Vinicius Castelli", sem legendinha.
- Comentário fixado: o texto fixo aprovado (Reposte ♻️ / Manda / Siga @Vinicius Castelli). Kit de comentários e banco de respostas conforme LINKEDIN.md; posts de `comments` levam o comentário de CTA em +60 min.
- Entrega: `post.md` (post, comentário fixado, comentário de fontes, kit de comentários) e `image.png` nesta mesma pasta. Agendar pelo Shoutrr em UTC com Z (08:00 = 11:00Z, 12:30 = 15:30Z, 15:30 = 18:30Z, 18:30 = 21:30Z, 20:30 = 23:30Z), conferir o `scheduled_at` devolvido e criar o lembrete de go-live com o kit de comentários.
- Conferir de novo cada fato na fonte no dia da produção. Se algum número não se confirmar, corta ou troca, nunca inventa.
