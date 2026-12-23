# Brief: 27/12 20:30 — Cursos grátis da Cisco

- **Slot:** domingo 27/12, 20:30 BRT (23:30Z)
- **Goal:** `reactions`
- **Regra principal:** `brand/channels/COURSE-POST.md`. Atenção: a releitura das 08:00 de hoje já lista cursos da OpenAI e da Anthropic; não repetir nenhum deles aqui.

## Ganchos

1. A Cisco faz a internet funcionar. E ensina de graça.
2. Curso de hacker ético da Cisco. Preço zero.
3. A internet passa pela Cisco. O curso também é dela.

(Se achar o número oficial de pessoas treinadas pela Networking Academy, um gancho com ele funciona: "X milhões de pessoas aprenderam aqui. É de graça.")

## Ângulo

Cisco Networking Academy: cursos online grátis e no seu ritmo, com selo digital da Cisco no Credly ao passar na prova final. Lista por nível: "Pra começar" (Introduction to Modern AI, Introduction to Cybersecurity), "Pra programar" (Python Essentials 1), "Pra ir fundo" (Ethical Hacker). Uma linha e o link por curso.

## Fatos com fonte (conferir no dia)

- "Explore our free, self-paced online courses." Cursos e cargas: Introduction to Modern AI (6 h), Introduction to Cybersecurity (6 h), Ethical Hacker (70 h), Python Essentials 1 (30 h). https://www.cisco.com/site/us/en/learn/training-certifications/training/netacad/index.html
- Selo "Introduction to Cybersecurity" emitido pela Cisco; critério: nota de aprovação na prova final da Networking Academy. https://www.credly.com/org/cisco/badge/introduction-to-cybersecurity
- Conferir em netacad.com: cada curso dá selo ou certificado grátis, se tem versão em português, e o número de alunos.
- Reserva se a Cisco não fechar: AWS (AWS Educate e Skill Builder, selos grátis) ou Universidade de Helsinque (Elements of AI, certificado grátis).

## Assets reais

- Logo oficial da Cisco baixado de cisco.com, salvo em `brand/design/logos-third-party/`, grande no papel.

## Regras que valem (ler antes de produzir)

- Vault `castlelli/castellismind`, branch `claude/project-thread-rphrx1` (as regras de marca ainda não estão na main): `brand/channels/LINKEDIN.md` (cadência, 2 testes, ganchos curtos, posts e comentários), `brand/VOICE.md` e `MY-VOICE.md` (Q27 é o post de referência), `WRITING-RULES.md`, `brand/design/DESIGN.md` e `tokens.json`, `brand/channels/COURSE-POST.md` (só no post das 20:30).
- Gancho: curto (cerca de duas linhas curtas na arte), instigante, provoca e não explica. Número redondo vale mais que precisão contábil no gancho; o corpo fica 100% verdadeiro. Nada de subtítulo explicativo embaixo da manchete da arte.
- Texto em português, na voz dele (skills `write-like-castelli` / `linkedin-post-castelli`), humanizer e lint PASS. 900 a 1.300 caracteres, links no primeiro comentário (exceto no post de cursos), sem "Concorda?" nem "comenta SIM". Sobre o conteúdo, não sobre ele (R-012). Sem lado político.
- Arte (a parte mais importante, tem que sair perfeita): feita no Claude Design, 1080x1350, paleta do zip (papel #F3F1EA, tinta #16181D, coomassie #24338F, marca-texto #F2D43B), Source Serif 4 600 nas manchetes e IBM Plex Sans no corpo. Logos e imagens reais, nunca desenhados. Sem elementos de engenharia (cota, carimbo, rev., tabela de datasheet). Rodapé só com a assinatura "Vinicius Castelli", sem legendinha.
- Comentário fixado: o texto fixo aprovado (Reposte ♻️ / Manda / Siga @Vinicius Castelli). Kit de comentários e banco de respostas conforme LINKEDIN.md; posts de `comments` levam o comentário de CTA em +60 min.
- Entrega: `post.md` (post, comentário fixado, comentário de fontes, kit de comentários) e `image.png` nesta mesma pasta. Agendar pelo Shoutrr em UTC com Z (08:00 = 11:00Z, 12:30 = 15:30Z, 15:30 = 18:30Z, 18:30 = 21:30Z, 20:30 = 23:30Z), conferir o `scheduled_at` devolvido e criar o lembrete de go-live com o kit de comentários.
- Conferir de novo cada fato na fonte no dia da produção. Se algum número não se confirmar, corta ou troca, nunca inventa.
