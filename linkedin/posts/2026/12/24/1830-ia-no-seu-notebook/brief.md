# Brief: 24/12 18:30 — IA rodando no seu notebook

- **Slot:** quinta 24/12, 18:30 BRT (21:30Z)
- **Goal:** `reactions`
- **Formato:** lista de recursos
- **Origem:** mantido do plano (score 13/15).

## Ganchos

1. Sua IA pode rodar sem internet.
2. IA de graça, offline, no seu notebook.
3. Cancela a assinatura. Roda no notebook.

## Ângulo

Lista salvável de 4 ou 5 ferramentas pra rodar modelo local, cada uma com uma frase do que faz e quanto de máquina pede (RAM). Quem é: estudante e profissional que não quer mandar dado sensível pra nuvem ou pagar assinatura. Inclui o cuidado: modelo baixado de desconhecido é código (gancho pro post de 26/12 08:00 sobre golpes). Fecha com "♻️ Salva pra não perder..." (closer aprovado).

## Fatos com fonte

- Ferramentas: Ollama, LM Studio, llama.cpp, Jan (e um app que roda no navegador). Conferir no site oficial de cada uma: licença, sistemas suportados, se é grátis, e a RAM mínima recomendada pra um modelo pequeno.
- Sinal: "Local LLM development is here?" — 516 pontos e 431 comentários no HN (8/12). https://blog.klabbet.com/2026/12/07/local-llm-development-is-here/ · https://news.ycombinator.com/item?id=50807306
- Reddit (r/stocks, 19/12, 3.187 upvotes): "como não é bolha se um modelo grátis no laptop já escreve meu código?" — bom contexto, não usar como dado.

## Assets reais

- Logos oficiais de Ollama, LM Studio, llama.cpp (ggml), Jan, baixados dos sites/repos oficiais e salvos em `brand/design/logos-third-party/`.

## Regras que valem (ler antes de produzir)

- Vault `castlelli/castellismind`, branch `claude/project-thread-rphrx1` (as regras de marca ainda não estão na main): `brand/channels/LINKEDIN.md` (cadência, 2 testes, ganchos curtos, posts e comentários), `brand/VOICE.md` e `MY-VOICE.md` (Q27 é o post de referência), `WRITING-RULES.md`, `brand/design/DESIGN.md` e `tokens.json`, `brand/channels/COURSE-POST.md` (só no post das 20:30).
- Gancho: curto (cerca de duas linhas curtas na arte), instigante, provoca e não explica. Número redondo vale mais que precisão contábil no gancho; o corpo fica 100% verdadeiro. Nada de subtítulo explicativo embaixo da manchete da arte.
- Texto em português, na voz dele (skills `write-like-castelli` / `linkedin-post-castelli`), humanizer e lint PASS. 900 a 1.300 caracteres, links no primeiro comentário (exceto no post de cursos), sem "Concorda?" nem "comenta SIM". Sobre o conteúdo, não sobre ele (R-012). Sem lado político.
- Arte (a parte mais importante, tem que sair perfeita): feita no Claude Design, 1080x1350, paleta do zip (papel #F3F1EA, tinta #16181D, coomassie #24338F, marca-texto #F2D43B), Source Serif 4 600 nas manchetes e IBM Plex Sans no corpo. Logos e imagens reais, nunca desenhados. Sem elementos de engenharia (cota, carimbo, rev., tabela de datasheet). Rodapé só com a assinatura "Vinicius Castelli", sem legendinha.
- Comentário fixado: o texto fixo aprovado (Reposte ♻️ / Manda / Siga @Vinicius Castelli). Kit de comentários e banco de respostas conforme LINKEDIN.md; posts de `comments` levam o comentário de CTA em +60 min.
- Entrega: `post.md` (post, comentário fixado, comentário de fontes, kit de comentários) e `image.png` nesta mesma pasta. Agendar pelo Shoutrr em UTC com Z (08:00 = 11:00Z, 12:30 = 15:30Z, 15:30 = 18:30Z, 18:30 = 21:30Z, 20:30 = 23:30Z), conferir o `scheduled_at` devolvido e criar o lembrete de go-live com o kit de comentários.
- Conferir de novo cada fato na fonte no dia da produção. Se algum número não se confirmar, corta ou troca, nunca inventa.
