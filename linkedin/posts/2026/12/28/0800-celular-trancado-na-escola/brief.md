# Brief: 28/12 08:00 — Celular trancado na escola

- **Slot:** segunda 28/12, 08:00 BRT (11:00Z)
- **Goal:** `reactions` (as duas releituras do dia são `comments`)
- **Formato:** X coisas sobre (estudo)
- **Troca:** entra no lugar de "Seu app de IA está aberto" (dado de 11/11, fraco; ficou em `descartados/`). Motivo: tema grande e polêmico de ciência e educação, estudo de Harvard com 3,3 milhões de alunos, ligação direta com a lei brasileira.

## Ganchos

1. Trancar o celular vale 2 semanas de aula.
2. Celular trancado, nota maior.
3. Harvard mediu o efeito de trancar o celular.

## Ângulo

O que o maior estudo até agora mediu (efeito real, mas pequeno, e só nas escolas que trancam o celular de verdade), o tamanho disso explicado em semanas de aula, e o paralelo com o Brasil, onde a lei de 2025 já foi adotada por quase todas as escolas. Ele toma lado com evidência: proibir no papel não basta, o que funciona é tirar o celular do alcance. Fecha com a lição pra quem estuda em casa (celular em outro cômodo), linha limpa, sem pergunta.

## Fatos com fonte

- Tom Kane (Harvard CEPR), com NWEA e Dartmouth (coautor Douglas Staiger): cerca de 3,3 milhões de alunos em 4.600 escolas, 2021-22 a 2025-26, dados NWEA MAP Growth de 49 estados e DC, do 4º ao 10º ano.
- Escolas com bolsas que trancam o celular: ganho anual de 0,01 desvio-padrão, o equivalente a "1 a 2 semanas a mais de aprendizado por ano".
- Proibições estaduais mais frouxas: só ganhos "sugestivos", que podem vir de tendência anterior.
- O aprendizado caiu cerca de 2 a 3 semanas por ano depois de 2013; Kane: proibições estritas "parecem tapar metade desse vazamento".
- Fontes: https://www.gse.harvard.edu/ideas/news/26/11/strict-school-cellphone-bans-could-give-students-weeks-more-time-learn-each-year · https://fortune.com/2026/11/19/harvard-phone-ban-study-school-kids-learn-two-weeks · página do CEPR: https://cepr.harvard.edu/news/2026/11/strict-cell-phone-bans-seem-plug-about-half-leak-harvard-economist-finds-locking
- Brasil: Lei 15.100/2025; 92% das escolas já tinham aderido em jun/2026 (Agência Brasil): https://agenciabrasil.ebc.com.br/educacao/noticia/2026-06/lei-que-restringe-uso-de-celulares-ja-e-adotada-por-92-das-escolas · pesquisa do MEC sobre participação e convivência: https://agenciagov.ebc.com.br/noticias/202607/lei-que-regulamenta-celulares-nas-escolas-amplia-participacao-dos-estudantes-e-fortalece-convivencia
- Sinal: 163 pontos e 106 comentários no HN (2/12).

## Assets reais

- Uma ideia visual: foto real de bolsa trancada (Yondr ou similar, de fonte com licença) ou um cadeado sobre um celular. Brasão de Harvard já no vault (`harvard-shield.png`) só se ajudar; não roubar a cena.

## Regras que valem (ler antes de produzir)

- Vault `castlelli/castellismind`, branch `claude/project-thread-rphrx1` (as regras de marca ainda não estão na main): `brand/channels/LINKEDIN.md` (cadência, 2 testes, ganchos curtos, posts e comentários), `brand/VOICE.md` e `MY-VOICE.md` (Q27 é o post de referência), `WRITING-RULES.md`, `brand/design/DESIGN.md` e `tokens.json`, `brand/channels/COURSE-POST.md` (só no post das 20:30).
- Gancho: curto (cerca de duas linhas curtas na arte), instigante, provoca e não explica. Número redondo vale mais que precisão contábil no gancho; o corpo fica 100% verdadeiro. Nada de subtítulo explicativo embaixo da manchete da arte.
- Texto em português, na voz dele (skills `write-like-castelli` / `linkedin-post-castelli`), humanizer e lint PASS. 900 a 1.300 caracteres, links no primeiro comentário (exceto no post de cursos), sem "Concorda?" nem "comenta SIM". Sobre o conteúdo, não sobre ele (R-012). Sem lado político.
- Arte (a parte mais importante, tem que sair perfeita): feita no Claude Design, 1080x1350, paleta do zip (papel #F3F1EA, tinta #16181D, coomassie #24338F, marca-texto #F2D43B), Source Serif 4 600 nas manchetes e IBM Plex Sans no corpo. Logos e imagens reais, nunca desenhados. Sem elementos de engenharia (cota, carimbo, rev., tabela de datasheet). Rodapé só com a assinatura "Vinicius Castelli", sem legendinha.
- Comentário fixado: o texto fixo aprovado (Reposte ♻️ / Manda / Siga @Vinicius Castelli). Kit de comentários e banco de respostas conforme LINKEDIN.md; posts de `comments` levam o comentário de CTA em +60 min.
- Entrega: `post.md` (post, comentário fixado, comentário de fontes, kit de comentários) e `image.png` nesta mesma pasta. Agendar pelo Shoutrr em UTC com Z (08:00 = 11:00Z, 12:30 = 15:30Z, 15:30 = 18:30Z, 18:30 = 21:30Z, 20:30 = 23:30Z), conferir o `scheduled_at` devolvido e criar o lembrete de go-live com o kit de comentários.
- Conferir de novo cada fato na fonte no dia da produção. Se algum número não se confirmar, corta ou troca, nunca inventa.
