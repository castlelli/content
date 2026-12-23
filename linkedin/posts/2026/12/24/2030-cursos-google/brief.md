# Brief: 24/12 20:30 — Cursos grátis do Google

- **Slot:** quinta 24/12, 20:30 BRT (23:30Z)
- **Goal:** `reactions`
- **Regra principal:** `brand/channels/COURSE-POST.md` (instituição famosa, grátis E com certificado, links no corpo, um curso por item, rotação). Log em `brand/inbox/cursos-postados.md` (23/12 foi Harvard CS50).

## Ganchos (contraste verificado, curto)

1. No Coursera, custa por mês. No Google, zero.
2. O curso de IA do Google está de graça.
3. O Google treina gente em IA. De graça.

(Se o preço do Google AI Essentials no Coursera se confirmar, um gancho tipo "Esse curso do Google custa US$ 49 por mês. Tem um jeito de fazer de graça." funciona. Gancho provoca, não lista quantos cursos.)

## Ângulo

Lista dividida por nível ("Pra quem não é de tecnologia", "Pra quem programa"), cada curso com uma linha e o link embaixo. Só entra o que der certificado ou selo SEM pagar. Dizer exatamente o que é grátis.

## Fatos com fonte (conferir tudo no dia: o post do blog é de 2/12/2025)

- Google Skills: o Google Developer Program, gratuito, dá 35 créditos de aprendizado por mês; vários cursos não pedem crédito nenhum.
- Sem crédito: Google AI Essentials ("earn a certificate upon completion"), Generative AI Leader | Beyond the Chat Bot, Introduction to Gemini Enterprise, Streamline App Development with Gemini Code Assist, Google Cloud AI Infrastructure.
- Com crédito (cabem nos 35 grátis do mês): Get Started with Vibe Coding and Gemini CLI (3, leva a skill badge), Kickstarting Application Development with Gemini Code Assist (5, skill badge), Use MCP Tools with ADK Agents (7).
- O exame de certificação Generative AI Leader não está claro se é grátis: não prometer.
- Fontes: https://cloud.google.com/blog/topics/training-certifications/upskill-for-the-holidays-no-cost-ai-training-from-google-skills · https://blog.google/products-and-platforms/products/education/google-skills/
- Reserva se algo não fechar: Kaggle Learn (do Google), cursos curtos com certificado grátis.

## Assets reais

- Logo oficial do Google (`brand/design/logos-third-party/google.svg`), grande e centralizado no papel, manchete com uma frase em itálico coomassie.

## Regras que valem (ler antes de produzir)

- Vault `castlelli/castellismind`, branch `claude/project-thread-rphrx1` (as regras de marca ainda não estão na main): `brand/channels/LINKEDIN.md` (cadência, 2 testes, ganchos curtos, posts e comentários), `brand/VOICE.md` e `MY-VOICE.md` (Q27 é o post de referência), `WRITING-RULES.md`, `brand/design/DESIGN.md` e `tokens.json`, `brand/channels/COURSE-POST.md` (só no post das 20:30).
- Gancho: curto (cerca de duas linhas curtas na arte), instigante, provoca e não explica. Número redondo vale mais que precisão contábil no gancho; o corpo fica 100% verdadeiro. Nada de subtítulo explicativo embaixo da manchete da arte.
- Texto em português, na voz dele (skills `write-like-castelli` / `linkedin-post-castelli`), humanizer e lint PASS. 900 a 1.300 caracteres, links no primeiro comentário (exceto no post de cursos), sem "Concorda?" nem "comenta SIM". Sobre o conteúdo, não sobre ele (R-012). Sem lado político.
- Arte (a parte mais importante, tem que sair perfeita): feita no Claude Design, 1080x1350, paleta do zip (papel #F3F1EA, tinta #16181D, coomassie #24338F, marca-texto #F2D43B), Source Serif 4 600 nas manchetes e IBM Plex Sans no corpo. Logos e imagens reais, nunca desenhados. Sem elementos de engenharia (cota, carimbo, rev., tabela de datasheet). Rodapé só com a assinatura "Vinicius Castelli", sem legendinha.
- Comentário fixado: o texto fixo aprovado (Reposte ♻️ / Manda / Siga @Vinicius Castelli). Kit de comentários e banco de respostas conforme LINKEDIN.md; posts de `comments` levam o comentário de CTA em +60 min.
- Entrega: `post.md` (post, comentário fixado, comentário de fontes, kit de comentários) e `image.png` nesta mesma pasta. Agendar pelo Shoutrr em UTC com Z (08:00 = 11:00Z, 12:30 = 15:30Z, 15:30 = 18:30Z, 18:30 = 21:30Z, 20:30 = 23:30Z), conferir o `scheduled_at` devolvido e criar o lembrete de go-live com o kit de comentários.
- Conferir de novo cada fato na fonte no dia da produção. Se algum número não se confirmar, corta ou troca, nunca inventa.
