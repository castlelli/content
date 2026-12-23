# Brief: 26/12 08:00 — 3 golpes contra quem usa IA

- **Slot:** sábado 26/12, 08:00 BRT (11:00Z)
- **Goal:** `reactions` (troca de goal com o default do slot pra fechar o dia 2 e 2: é conteúdo de salvar)
- **Formato:** how-to em carrossel (um golpe por slide + como se proteger)
- **Origem:** mantido do plano (score 13/15).

## Ganchos

1. Baixou um modelo de IA? Pode ter baixado um vírus.
2. Os golpistas agora miram quem usa IA.
3. 3 golpes novos pra quem usa IA.

## Ângulo

Três golpes do último mês que miram quem usa IA, cada um com "o que é" e "como não cair" em uma frase. Público: quem baixa modelo, usa agente ou instala extensão. Liga com o post de 24/12 18:30 (IA no notebook). Fecha com o closer "♻️ Salva pra não perder...".

## Fatos com fonte (todos a reconferir: vieram da pesquisa de 21 e 22/12)

- Modelos GGUF com malware no Hugging Face, cerca de 2.400 vítimas: https://malspark.com/blog/malicious-gguf-models-hugging-face/ (324 pontos no HN, 28/11).
- Campanha "AI Hulud" contra agentes de código: https://www.air.security/blog-posts/ai-hulud (109 pontos no HN, 13/12).
- Correções falsas postadas em issues do Claude Code e do Codex: achar a fonte primária; se não achar, troca por outro golpe com fonte (ex.: extensões falsas de IA no navegador, apps falsos de chatbot).
- Conferir o número de vítimas na fonte e dizer de onde ele vem.

## Assets reais

- Carrossel 6 a 8 slides, capa com o gancho, logos reais de Hugging Face, GitHub (`brand/design/logos-third-party/github.png`) e das ferramentas citadas. Visual simples, sem "ficha policial" com elementos de engenharia.

## Regras que valem (ler antes de produzir)

- Vault `castlelli/castellismind`, branch `claude/project-thread-rphrx1` (as regras de marca ainda não estão na main): `brand/channels/LINKEDIN.md` (cadência, 2 testes, ganchos curtos, posts e comentários), `brand/VOICE.md` e `MY-VOICE.md` (Q27 é o post de referência), `WRITING-RULES.md`, `brand/design/DESIGN.md` e `tokens.json`, `brand/channels/COURSE-POST.md` (só no post das 20:30).
- Gancho: curto (cerca de duas linhas curtas na arte), instigante, provoca e não explica. Número redondo vale mais que precisão contábil no gancho; o corpo fica 100% verdadeiro. Nada de subtítulo explicativo embaixo da manchete da arte.
- Texto em português, na voz dele (skills `write-like-castelli` / `linkedin-post-castelli`), humanizer e lint PASS. 900 a 1.300 caracteres, links no primeiro comentário (exceto no post de cursos), sem "Concorda?" nem "comenta SIM". Sobre o conteúdo, não sobre ele (R-012). Sem lado político.
- Arte (a parte mais importante, tem que sair perfeita): feita no Claude Design, 1080x1350, paleta do zip (papel #F3F1EA, tinta #16181D, coomassie #24338F, marca-texto #F2D43B), Source Serif 4 600 nas manchetes e IBM Plex Sans no corpo. Logos e imagens reais, nunca desenhados. Sem elementos de engenharia (cota, carimbo, rev., tabela de datasheet). Rodapé só com a assinatura "Vinicius Castelli", sem legendinha.
- Comentário fixado: o texto fixo aprovado (Reposte ♻️ / Manda / Siga @Vinicius Castelli). Kit de comentários e banco de respostas conforme LINKEDIN.md; posts de `comments` levam o comentário de CTA em +60 min.
- Entrega: `post.md` (post, comentário fixado, comentário de fontes, kit de comentários) e `image.png` nesta mesma pasta. Agendar pelo Shoutrr em UTC com Z (08:00 = 11:00Z, 12:30 = 15:30Z, 15:30 = 18:30Z, 18:30 = 21:30Z, 20:30 = 23:30Z), conferir o `scheduled_at` devolvido e criar o lembrete de go-live com o kit de comentários.
- Conferir de novo cada fato na fonte no dia da produção. Se algum número não se confirmar, corta ou troca, nunca inventa.
