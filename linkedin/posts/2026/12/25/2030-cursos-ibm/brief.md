# Brief: 25/12 20:30 — Cursos grátis da IBM

- **Slot:** sexta 25/12, 20:30 BRT (23:30Z)
- **Goal:** `reactions`
- **Regra principal:** `brand/channels/COURSE-POST.md`. Rotação: Harvard 23/12, Google 24/12, IBM hoje.

## Ganchos

1. A IBM ajudou a levar o homem à Lua. Agora ensina IA de graça.
2. Certificado da IBM, preço zero.
3. No Coursera, a IBM cobra. Aqui, não.

(Gancho 1 só se a participação da IBM no Apollo for confirmada numa fonte oficial da IBM; gancho 3 só com o preço real do certificado profissional da IBM no Coursera.)

## Ângulo

Lista por nível no IBM SkillsBuild ("Pra começar do zero", "Pra quem já mexe com dados", "Pra quem quer trabalhar com IA"), cada item com uma linha e o link. Só entra curso que dá selo digital (Credly) ou certificado sem pagar.

## Fatos com fonte (conferir no dia)

- IBM SkillsBuild: cursos, trilhas e credenciais digitais gratuitos em IA, cibersegurança, dados, nuvem. https://skillsbuild.org/badges/
- Credenciais que existem no Credly, emitidas pela IBM: "AI Literacy", "Getting Started with Artificial Intelligence", "IBM SkillsBuild Artificial Intelligence Certificate". https://www.credly.com/org/ibm-skillsbuild/badge/getting-started-with-artificial-intelligence · https://www.credly.com/org/ibm/badge/ibm-skillsbuild-artificial-intelligence-certificate · https://www.credly.com/org/ibm/badge/ai-literacy
- Conferir em cada página: carga horária, se está em português, se é aberto pra qualquer pessoa no Brasil (não só estudantes) e o link de inscrição que abre (HTTP 200).
- Reserva: IBM Cognitive Class (80+ cursos, selo/certificado com 70% de nota, segundo a Class Central).

## Assets reais

- Logo oficial da IBM (as 8 listras), baixado de ibm.com, salvo em `brand/design/logos-third-party/`, grande no papel.

## Regras que valem (ler antes de produzir)

- Vault `castlelli/castellismind`, branch `claude/project-thread-rphrx1` (as regras de marca ainda não estão na main): `brand/channels/LINKEDIN.md` (cadência, 2 testes, ganchos curtos, posts e comentários), `brand/VOICE.md` e `MY-VOICE.md` (Q27 é o post de referência), `WRITING-RULES.md`, `brand/design/DESIGN.md` e `tokens.json`, `brand/channels/COURSE-POST.md` (só no post das 20:30).
- Gancho: curto (cerca de duas linhas curtas na arte), instigante, provoca e não explica. Número redondo vale mais que precisão contábil no gancho; o corpo fica 100% verdadeiro. Nada de subtítulo explicativo embaixo da manchete da arte.
- Texto em português, na voz dele (skills `write-like-castelli` / `linkedin-post-castelli`), humanizer e lint PASS. 900 a 1.300 caracteres, links no primeiro comentário (exceto no post de cursos), sem "Concorda?" nem "comenta SIM". Sobre o conteúdo, não sobre ele (R-012). Sem lado político.
- Arte (a parte mais importante, tem que sair perfeita): feita no Claude Design, 1080x1350, paleta do zip (papel #F3F1EA, tinta #16181D, coomassie #24338F, marca-texto #F2D43B), Source Serif 4 600 nas manchetes e IBM Plex Sans no corpo. Logos e imagens reais, nunca desenhados. Sem elementos de engenharia (cota, carimbo, rev., tabela de datasheet). Rodapé só com a assinatura "Vinicius Castelli", sem legendinha.
- Comentário fixado: o texto fixo aprovado (Reposte ♻️ / Manda / Siga @Vinicius Castelli). Kit de comentários e banco de respostas conforme LINKEDIN.md; posts de `comments` levam o comentário de CTA em +60 min.
- Entrega: `post.md` (post, comentário fixado, comentário de fontes, kit de comentários) e `image.png` nesta mesma pasta. Agendar pelo Shoutrr em UTC com Z (08:00 = 11:00Z, 12:30 = 15:30Z, 15:30 = 18:30Z, 18:30 = 21:30Z, 20:30 = 23:30Z), conferir o `scheduled_at` devolvido e criar o lembrete de go-live com o kit de comentários.
- Conferir de novo cada fato na fonte no dia da produção. Se algum número não se confirmar, corta ou troca, nunca inventa.
