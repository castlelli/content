---
type: post
channel: linkedin
stage: published
language: pt
date: 2026-12-25
slot: "12:30"
published: 2026-12-25T15:30Z
shoutrr_id: 01a2a9f0-dda9-72a7-b8a9-d67d6735dd09
hook: "A IA ia substituir o radiologista. Errou 8 de cada 10 laudos"
image: "media/1230-ia-errou-8-de-10-laudos.png"
metrics:
  impressions:
  reactions:
  comments:
  reposts:
tags: [linkedin]
---
![[media/1230-ia-errou-8-de-10-laudos.png]]

# Post

A IA ia substituir o radiologista. Errou 8 de cada 10 laudos.

Em 2016, o Geoffrey Hinton, Nobel e um dos pais do deep learning, disse que era pra parar de formar radiologista. Dez anos depois, um radiologista resolveu testar.

O RadAIBench, do australiano Mark Bekhit, deu 70 tomografias reais de tórax e abdome pros melhores modelos e pediu o laudo completo. O campeão, GPT-6.3 Astra, entregou 13 laudos sem erro grave. Nos outros 57 passou um achado importante, apareceu lesão inventada ou o local veio trocado. Com o volume 3D inteiro, subiu pra 19 de 70.

E essa mesma IA acha 90% das fraturas num raio-X de braço ou perna. É daí que sai a manchete de "IA bate médico": de uma pergunta de sim ou não, vendida como se fosse o trabalho inteiro.

Hoje eu não deixaria uma IA laudar sozinha a tomografia de ninguém da minha família. Como segunda leitura, todo dia. Assinando sozinha, nem perto.

O juiz do estudo também foi uma IA, e dá pra discutir isso. Só que nenhum juiz transforma 13 de 70 em fim da radiologia.

Pra quem trabalha com imagem médica: você assinaria um laudo de IA sem revisar?

O link do estudo está no primeiro comentário.

# Pinned comment

Reposte ♻️ pra mais gente ver isso no feed.
Manda pro amigo que sempre pergunta onde você acha essas coisas.
Siga @Vinicius Castelli: todo dia um post de tecnologia, carreira e ciência que vale o seu tempo.

# Source comment

Fonte: RadAIBench, do radiologista Mark Bekhit, atualizado em 22/12. Leia a parte do juiz automático antes de tirar conclusão.
https://radaibench.org/articles/why-impressive-radiology-ai-scores-fall-apart-on-real-ct-reports/

# Reply bank

- Raio-X de fratura é a pergunta mais fácil que existe pra uma IA. Laudo de tomografia é a prova inteira.
- Pior que no estudo quem corrigiu também foi IA. Tem um quê de aluno corrigindo a própria prova.
- Se você tem amigo que trabalha com imagem médica, reposta pra ele ver. Quero saber o que um radiologista acha desse 13 de 70.

# Meta

- Slot: sexta 25/12, 12:30 BRT (15:30Z). Goal: reactions.
- Art: Claude Design canvas https://claude.ai/artifact/EN19rxm9s7JDiuFY5fmnwU (artboard Main), exported to image.png (1080x1350).
- Alt text: Grade de 70 ícones de laudo. 57 em amarelo, com erro grave, e 13 em branco, sem erro. Título: A IA ia substituir o radiologista. Errou 8 de cada 10 laudos.
- Facts checked at the source on 23/12 (RadAIBench, updated 22/12): GPT-6.3 Astra (High) 13/70 reports with no major error (81,4% with at least one), 19/70 with full 3D volumes; about 90% of fractures caught on limb X-ray; judge is automated (Claude Opus 5.5) against the original radiologist report.
- v2 (24/12, Castelli pediu gancho mais chamativo e polêmico): gancho Hinton/substituir o radiologista, opinião em primeira pessoa, pergunta final pra quem trabalha com imagem. Hinton 2016 "parar de formar radiologistas" citado no próprio artigo do RadAIBench.
- Lint: post PASS (1.145 chars), source comment PASS, reply bank PASS.
- Status: v2 waiting for Castelli's review. Not scheduled.

# Brief

## Brief: 25/12 12:30 — A melhor IA errou 57 de 70 laudos

- **Slot:** sexta 25/12, 12:30 BRT (15:30Z)
- **Goal:** `reactions`
- **Formato:** X coisas sobre
- **Origem:** mantido do plano (score 12/15).

### Ganchos

1. A melhor IA errou 8 de cada 10 laudos.
2. Acerta 90% no raio-X. Erra 8 em 10 na tomografia.
3. Sua tomografia não está pronta pra IA.

### Ângulo

O contraste que todo mundo entende: no teste estreito (tem fratura ou não no raio-X) os melhores modelos acertam cerca de 90%; no laudo completo de tomografia, o melhor modelo entregou laudo limpo em só 13 de 70 casos. O que muda entre um teste e outro, e o que perguntar antes de confiar numa IA de saúde (qual tarefa exatamente foi testada, em que dado, comparado com quem). Fecha com uma linha limpa, sem pergunta.

### Fatos com fonte

- RadAI Bench, artigo atualizado em 18 e 22/12/2026: https://radaibench.org/articles/why-impressive-radiology-ai-scores-fall-apart-on-real-ct-reports/ (579 pontos e 354 comentários no HN, 16/12).
- Modelo mais forte testado: GPT-6.3 Astra (High). Em laudos completos de tórax e abdome com fatias amostradas: 13 de 70 limpos, 57 com pelo menos um erro grave e acionável (81,4%). Com os volumes 3D completos: 19 de 70 limpos.
- "Erro grave" = erro clinicamente acionável: achado importante que passou, anormalidade inventada, local errado; julgado por um juiz clínico automático contra o laudo original do radiologista.
- No raio-X de membros, os melhores modelos pegam "cerca de 90% das fraturas".
- Cuidado: o juiz é automático; dizer isso no corpo ou no comentário de fontes.

### Assets reais

- Uma ideia visual: grade de 70 quadradinhos, 57 em marca-texto (repetição estilo Wendt), ou o gráfico real do site.

### Regras que valem (ler antes de produzir)

- Vault `castlelli/castellismind`, branch `claude/project-thread-rphrx1` (as regras de marca ainda não estão na main): `brand/channels/LINKEDIN.md` (cadência, 2 testes, ganchos curtos, posts e comentários), `brand/VOICE.md` e `MY-VOICE.md` (Q27 é o post de referência), `WRITING-RULES.md`, `brand/design/DESIGN.md` e `tokens.json`, `brand/channels/COURSE-POST.md` (só no post das 20:30).
- Gancho: curto (cerca de duas linhas curtas na arte), instigante, provoca e não explica. Número redondo vale mais que precisão contábil no gancho; o corpo fica 100% verdadeiro. Nada de subtítulo explicativo embaixo da manchete da arte.
- Texto em português, na voz dele (skills `write-like-castelli` / `linkedin-post-castelli`), humanizer e lint PASS. 900 a 1.300 caracteres, links no primeiro comentário (exceto no post de cursos), sem "Concorda?" nem "comenta SIM". Sobre o conteúdo, não sobre ele (R-012). Sem lado político.
- Arte (a parte mais importante, tem que sair perfeita): feita no Claude Design, 1080x1350, paleta do zip (papel #F3F1EA, tinta #16181D, coomassie #24338F, marca-texto #F2D43B), Source Serif 4 600 nas manchetes e IBM Plex Sans no corpo. Logos e imagens reais, nunca desenhados. Sem elementos de engenharia (cota, carimbo, rev., tabela de datasheet). Rodapé só com a assinatura "Vinicius Castelli", sem legendinha.
- Comentário fixado: o texto fixo aprovado (Reposte ♻️ / Manda / Siga @Vinicius Castelli). Kit de comentários e banco de respostas conforme LINKEDIN.md; posts de `comments` levam o comentário de CTA em +60 min.
- Entrega: `post.md` (post, comentário fixado, comentário de fontes, kit de comentários) e `image.png` nesta mesma pasta. Agendar pelo Shoutrr em UTC com Z (08:00 = 11:00Z, 12:30 = 15:30Z, 15:30 = 18:30Z, 18:30 = 21:30Z, 20:30 = 23:30Z), conferir o `scheduled_at` devolvido e criar o lembrete de go-live com o kit de comentários.
- Conferir de novo cada fato na fonte no dia da produção. Se algum número não se confirmar, corta ou troca, nunca inventa.
