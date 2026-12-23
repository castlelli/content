# Brief: 26/12 12:30 — Sua IA vai poder fazer Pix

- **Slot:** sábado 26/12, 12:30 BRT (15:30Z)
- **Goal:** `comments`
- **Formato:** X coisas sobre
- **Origem:** mantido do plano; tema divide opinião (confiança em agente com dinheiro).

## Ganchos

1. Sua IA vai fazer Pix.
2. Você deixaria a IA pagar suas compras?
3. O Nubank deu o Pix pra IA.

## Ângulo

O que o Nubank liberou (conexão do ChatGPT, Claude e outros com a conta via MCP), o que a IA pode e não pode fazer, e a trava principal (você aprova cada pagamento no app com senha). Ele toma lado: aprovação humana em cada Pix é o desenho certo; agente com dinheiro sem essa trava seria erro. Contexto: primeiro grande banco brasileiro a abrir isso.

Pergunta final: "Qual limite por dia você daria pra uma IA gastar no seu nome?"

## Fatos com fonte (página oficial https://nu-mcp.nubank.com.br/?lang=en)

- "Nubank para IAs" conecta um assistente de IA à conta pra consultar conta e cartão e iniciar pagamentos, usando o padrão aberto MCP. A página lista ChatGPT, Claude e Grok como compatíveis. Conectar é grátis.
- Com autorização, saldo, transações e dados do cartão podem ser compartilhados com a IA conectada.
- Pix só pra compras em lojas online. A IA não manda Pix pra pessoas, não paga com cartão, não pede empréstimo.
- A IA só prepara o pagamento; ele chega no app, você confere destinatário e valor e aprova com a senha. Limites por pagamento e por dia não substituem essa aprovação.
- Liberação gradual no Brasil pra clientes pessoa física, sem data; lista de espera pelo app (QR code).
- Sinal: 133 pontos e 66 comentários no HN (15/12). Buscar se saiu matéria em português (Exame, Valor, Tecnoblog) e usar como segunda fonte.

## Assets reais

- Print real da página nu-mcp ou da tela de aprovação (se houver imagem oficial). Logo oficial do Nubank baixado do site.

## Regras que valem (ler antes de produzir)

- Vault `castlelli/castellismind`, branch `claude/project-thread-rphrx1` (as regras de marca ainda não estão na main): `brand/channels/LINKEDIN.md` (cadência, 2 testes, ganchos curtos, posts e comentários), `brand/VOICE.md` e `MY-VOICE.md` (Q27 é o post de referência), `WRITING-RULES.md`, `brand/design/DESIGN.md` e `tokens.json`, `brand/channels/COURSE-POST.md` (só no post das 20:30).
- Gancho: curto (cerca de duas linhas curtas na arte), instigante, provoca e não explica. Número redondo vale mais que precisão contábil no gancho; o corpo fica 100% verdadeiro. Nada de subtítulo explicativo embaixo da manchete da arte.
- Texto em português, na voz dele (skills `write-like-castelli` / `linkedin-post-castelli`), humanizer e lint PASS. 900 a 1.300 caracteres, links no primeiro comentário (exceto no post de cursos), sem "Concorda?" nem "comenta SIM". Sobre o conteúdo, não sobre ele (R-012). Sem lado político.
- Arte (a parte mais importante, tem que sair perfeita): feita no Claude Design, 1080x1350, paleta do zip (papel #F3F1EA, tinta #16181D, coomassie #24338F, marca-texto #F2D43B), Source Serif 4 600 nas manchetes e IBM Plex Sans no corpo. Logos e imagens reais, nunca desenhados. Sem elementos de engenharia (cota, carimbo, rev., tabela de datasheet). Rodapé só com a assinatura "Vinicius Castelli", sem legendinha.
- Comentário fixado: o texto fixo aprovado (Reposte ♻️ / Manda / Siga @Vinicius Castelli). Kit de comentários e banco de respostas conforme LINKEDIN.md; posts de `comments` levam o comentário de CTA em +60 min.
- Entrega: `post.md` (post, comentário fixado, comentário de fontes, kit de comentários) e `image.png` nesta mesma pasta. Agendar pelo Shoutrr em UTC com Z (08:00 = 11:00Z, 12:30 = 15:30Z, 15:30 = 18:30Z, 18:30 = 21:30Z, 20:30 = 23:30Z), conferir o `scheduled_at` devolvido e criar o lembrete de go-live com o kit de comentários.
- Conferir de novo cada fato na fonte no dia da produção. Se algum número não se confirmar, corta ou troca, nunca inventa.
