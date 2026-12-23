# Brief: 28/12 20:30 — Cursos grátis da NVIDIA

> 23/12: a NVIDIA não tem hoje curso grátis com certificado (ver post.md). O post virou AWS Educate, a reserva deste brief.

- **Slot:** segunda 28/12, 20:30 BRT (23:30Z)
- **Goal:** `reactions`
- **Regra principal:** `brand/channels/COURSE-POST.md`.

## Ganchos

1. A NVIDIA vale trilhões. Esse curso dela é de graça.
2. A empresa dos chips de IA ensina de graça.
3. Curso da NVIDIA, com certificado, preço zero.

(Não dizer "a empresa mais valiosa do mundo": em dez/2026 ela não está no topo. Conferir o valor de mercado do dia e arredondar.)

## Ângulo

Os cursos do Deep Learning Institute da NVIDIA que são grátis e dão certificado, mais os grátis curtos sem certificado separados e marcados como tal. Um jeito bom de agrupar: "Com certificado" e "Pra entender em 1 a 2 horas". Destacar o de satélite e risco de desastres (enchentes, ligação com o Brasil).

## Fatos com fonte (catálogo de cursos online da NVIDIA; conferir preço "Free" e "Certificate Available" no dia)

- Grátis com certificado: Getting Started with AI on Jetson Nano (8 h), Building Video AI Applications at the Edge on Jetson Nano (8 h), Disaster Risk Monitoring Using Satellite Imagery (8 h), Develop, Customize, and Publish in Omniverse With Extensions (8 h).
- Grátis sem certificado: Generative AI Explained (2 h), An Even Easier Introduction to CUDA (1 h), Augmenting LLMs using Retrieval Augmented Generation (1 h), Building RAG Agents for LLMs (8 h).
- Fonte: https://www.nvidia.com/en-us/training/online · trilha "AI Learning Essentials": https://www.nvidia.com/ai-essentials
- Cuidado: os dois de Jetson pedem a placa; dizer isso ou deixar de fora.
- Reserva se não fechar 4 cursos com certificado grátis: AWS (AWS Educate, selos grátis): https://aws.amazon.com/educate

## Assets reais

- Logo oficial da NVIDIA baixado de nvidia.com, salvo em `brand/design/logos-third-party/`, grande no papel.

## Regras que valem (ler antes de produzir)

- Vault `castlelli/castellismind`, branch `claude/project-thread-rphrx1` (as regras de marca ainda não estão na main): `brand/channels/LINKEDIN.md` (cadência, 2 testes, ganchos curtos, posts e comentários), `brand/VOICE.md` e `MY-VOICE.md` (Q27 é o post de referência), `WRITING-RULES.md`, `brand/design/DESIGN.md` e `tokens.json`, `brand/channels/COURSE-POST.md` (só no post das 20:30).
- Gancho: curto (cerca de duas linhas curtas na arte), instigante, provoca e não explica. Número redondo vale mais que precisão contábil no gancho; o corpo fica 100% verdadeiro. Nada de subtítulo explicativo embaixo da manchete da arte.
- Texto em português, na voz dele (skills `write-like-castelli` / `linkedin-post-castelli`), humanizer e lint PASS. 900 a 1.300 caracteres, links no primeiro comentário (exceto no post de cursos), sem "Concorda?" nem "comenta SIM". Sobre o conteúdo, não sobre ele (R-012). Sem lado político.
- Arte (a parte mais importante, tem que sair perfeita): feita no Claude Design, 1080x1350, paleta do zip (papel #F3F1EA, tinta #16181D, coomassie #24338F, marca-texto #F2D43B), Source Serif 4 600 nas manchetes e IBM Plex Sans no corpo. Logos e imagens reais, nunca desenhados. Sem elementos de engenharia (cota, carimbo, rev., tabela de datasheet). Rodapé só com a assinatura "Vinicius Castelli", sem legendinha.
- Comentário fixado: o texto fixo aprovado (Reposte ♻️ / Manda / Siga @Vinicius Castelli). Kit de comentários e banco de respostas conforme LINKEDIN.md; posts de `comments` levam o comentário de CTA em +60 min.
- Entrega: `post.md` (post, comentário fixado, comentário de fontes, kit de comentários) e `image.png` nesta mesma pasta. Agendar pelo Shoutrr em UTC com Z (08:00 = 11:00Z, 12:30 = 15:30Z, 15:30 = 18:30Z, 18:30 = 21:30Z, 20:30 = 23:30Z), conferir o `scheduled_at` devolvido e criar o lembrete de go-live com o kit de comentários.
- Conferir de novo cada fato na fonte no dia da produção. Se algum número não se confirmar, corta ou troca, nunca inventa.
