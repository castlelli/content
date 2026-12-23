# Brief: 24/12 12:30 — Médicos falsos de IA no YouTube

- **Slot:** quinta 24/12 (véspera de Natal), 12:30 BRT (15:30Z)
- **Goal:** `reactions`
- **Formato:** how-to (família) com fato forte na abertura
- **Origem:** mantido do plano (score 14/15), timing da ceia.

## Ganchos

1. O médico do vídeo não existe.
2. Sua tia vai citar um médico que não existe na ceia.
3. O Google foi condenado por médicos que não existem.

## Ângulo

Abre com a condenação (fato brasileiro, big tech, IA), mostra o estrago real (idosos trocando remédio por receita milagrosa) e entrega a utilidade: 4 sinais de que o "médico" do vídeo é feito por IA e como conferir o CRM em 30 segundos no site do CFM (busca de médicos). Termina com uma linha limpa, sem pergunta, que dá vontade de mandar pro grupo da família.

## Fatos com fonte

- 10ª Vara Cível do Foro Central de São Paulo, juíza Andrea de Abreu, condenou Google Brasil e a matriz a pagar R$ 2 milhões por danos morais coletivos, por manter no YouTube canais de falsos médicos criados por IA (decisão de 2 ou 3/12/2026; a reportagem cita os dois dias, conferir).
- Ação civil pública do IFC e do IT&E; pediram R$ 100 milhões, a juíza achou "excessivo". Cabe recurso, e os autores vão recorrer.
- Governo achou 97 perfis assim entre 1/1 e 10/7/2026; a decisão manda tirar 108 endereços, 14 que o Google tinha mantido.
- Casos relatados nos comentários: uma senhora de 85 anos trocou omeprazol por batata-doce; outra, de 80, parou o remédio da ginecologista.
- O Google argumentou que derrubar canais inteiros seria "censura prévia".
- Fontes: Folha via Bahia Notícias https://www.bahianoticias.com.br/folha/noticia/419117-justica-condena-google-a-pagar-r-2-mi-por-manter-no-youtube-canais-de-falsos-medicos-criados-por-ia · Diário do Nordeste https://diariodonordeste.verdesmares.com.br/ultima-hora/tecnologia/google-e-condenado-a-pagar-r-2-milhoes-por-videos-de-falsos-medicos-criados-por-ia-no-youtube-1.3809678 · AGU/97 perfis: https://istoe.com.br/agu-notifica-google-perfis-ia-desinformacao-saude-youtube
- Conferir o endereço da busca de médicos do CFM (portal.cfm.org.br) antes de citar.

## Assets reais

- Logos reais do YouTube/Google (Google em `brand/design/logos-third-party/google.svg`; baixar o do YouTube do site oficial).
- Ideia visual (reactions, uma ideia só): um jaleco/crachá vazio, ou "CRM: não encontrado" como elemento real da busca do CFM (print real, não mock).

## Regras que valem (ler antes de produzir)

- Vault `castlelli/castellismind`, branch `claude/project-thread-rphrx1` (as regras de marca ainda não estão na main): `brand/channels/LINKEDIN.md` (cadência, 2 testes, ganchos curtos, posts e comentários), `brand/VOICE.md` e `MY-VOICE.md` (Q27 é o post de referência), `WRITING-RULES.md`, `brand/design/DESIGN.md` e `tokens.json`, `brand/channels/COURSE-POST.md` (só no post das 20:30).
- Gancho: curto (cerca de duas linhas curtas na arte), instigante, provoca e não explica. Número redondo vale mais que precisão contábil no gancho; o corpo fica 100% verdadeiro. Nada de subtítulo explicativo embaixo da manchete da arte.
- Texto em português, na voz dele (skills `write-like-castelli` / `linkedin-post-castelli`), humanizer e lint PASS. 900 a 1.300 caracteres, links no primeiro comentário (exceto no post de cursos), sem "Concorda?" nem "comenta SIM". Sobre o conteúdo, não sobre ele (R-012). Sem lado político.
- Arte (a parte mais importante, tem que sair perfeita): feita no Claude Design, 1080x1350, paleta do zip (papel #F3F1EA, tinta #16181D, coomassie #24338F, marca-texto #F2D43B), Source Serif 4 600 nas manchetes e IBM Plex Sans no corpo. Logos e imagens reais, nunca desenhados. Sem elementos de engenharia (cota, carimbo, rev., tabela de datasheet). Rodapé só com a assinatura "Vinicius Castelli", sem legendinha.
- Comentário fixado: o texto fixo aprovado (Reposte ♻️ / Manda / Siga @Vinicius Castelli). Kit de comentários e banco de respostas conforme LINKEDIN.md; posts de `comments` levam o comentário de CTA em +60 min.
- Entrega: `post.md` (post, comentário fixado, comentário de fontes, kit de comentários) e `image.png` nesta mesma pasta. Agendar pelo Shoutrr em UTC com Z (08:00 = 11:00Z, 12:30 = 15:30Z, 15:30 = 18:30Z, 18:30 = 21:30Z, 20:30 = 23:30Z), conferir o `scheduled_at` devolvido e criar o lembrete de go-live com o kit de comentários.
- Conferir de novo cada fato na fonte no dia da produção. Se algum número não se confirmar, corta ou troca, nunca inventa.
