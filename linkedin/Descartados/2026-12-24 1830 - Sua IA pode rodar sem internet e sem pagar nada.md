---
type: post
channel: linkedin
stage: dropped
language: pt
date: 2026-12-24
slot: "18:30"
planned_slot: "2026-12-24 18:30"
hook: "Sua IA pode rodar sem internet e sem pagar nada"
image: "media/1830-ia-no-seu-notebook.png"
metrics:
  impressions:
  reactions:
  comments:
  reposts:
tags: [linkedin]
---
![[media/1830-ia-no-seu-notebook.png]]

# Post

Sua IA pode rodar sem internet e sem pagar nada.

Dá pra baixar um modelo aberto e conversar com ele no seu notebook. O texto que você cola não sai da máquina, e não tem mensalidade.

Cinco jeitos de começar:

Ollama, o mais usado
Instala, digita um comando e o modelo roda. A documentação recomenda 8 GB de memória pro modelo do tutorial.

LM Studio, pra quem não quer terminal
Você procura o modelo, baixa e conversa. Grátis pra uso local. Pede 16 GB, mas roda modelo pequeno em Mac de 8 GB.

Jan, com cara de ChatGPT
Open source e todo local. Mínimo de 8 GB, 16 GB recomendado.

llama.cpp, o motor
Está por baixo de boa parte desses apps. Pra quem gosta de terminal e quer controle total.

WebLLM, sem instalar nada
Roda dentro do navegador. Precisa de um navegador com WebGPU, como o Chrome.

Regra rápida: 8 GB roda modelo de uns 3 bilhões de parâmetros, 16 GB roda 7 bilhões com folga.

Não espere o nível dos modelos pagos mais fortes. Pra resumir PDF, revisar texto e mexer com dado sensível, já resolve.

E um cuidado: só baixe modelo de fonte oficial. Arquivo de desconhecido pode trazer código junto.

Os links estão no primeiro comentário.

♻️ Salva pra não perder e reposta pra ajudar alguém que não quer mandar dado sensível pra nuvem.

# Pinned comment (fixe este)

Reposte ♻️ pra mais gente ver isso no feed.
Manda pro amigo que sempre pergunta onde você acha essas coisas.
Siga @Vinicius Castelli: todo dia um post de tecnologia, carreira e ciência que vale o seu tempo.

# Source comment (+0 min)

Links:
Ollama: https://ollama.com
LM Studio: https://lmstudio.ai
Jan: https://jan.ai
llama.cpp: https://github.com/ggml-org/llama.cpp
WebLLM: https://chat.webllm.ai

# +20 min

Antes de baixar qualquer coisa, abre o gerenciador de tarefas e vê quanta memória o seu notebook tem. Com 8 GB, começa por um modelo pequeno, de uns 3 bilhões de parâmetros. Pedir 70 bilhões pra um notebook de 8 GB é pedir pra ele virar aquecedor.

# +45 min

Pra quem trabalha com contrato, prontuário ou dado de cliente: modelo local é o jeito mais simples de usar IA nesses arquivos sem mandar nada pra servidor de ninguém. Qual tarefa do seu trabalho você ainda não passa pra IA por causa disso?

# Reply bank

- Funciona offline depois que o modelo baixou. O download é a única hora que precisa de internet.
- Pra programar no dia a dia os modelos pagos ainda ganham. Pra resumir, revisar e organizar texto, o local já dá conta.
- Sem placa de vídeo roda também, só que mais devagar. Começa por um modelo pequeno.
- Mac com chip M1 pra cima vai muito bem nisso, a memória é compartilhada com a GPU.
- Baixa sempre da biblioteca oficial de cada app. Arquivo de modelo de fonte desconhecida é risco.

# Sources (verified 2026-12-23)

- Ollama, grátis e MIT; quickstart recomenda 8 GB de VRAM ou memória unificada pro Gemma 4 E2B do tutorial; Ollama também tem modelos na nuvem (:cloud), que não são locais: https://docs.ollama.com/quickstart , https://github.com/ollama/ollama/blob/main/LICENSE
- LM Studio, plano Free US$ 0 "Run local LLMs on your machine"; 16 GB recomendado, Macs de 8 GB com modelos menores; usa llama.cpp e MLX: https://lmstudio.ai/pricing , https://lmstudio.ai/docs/app/system-requirements
- Jan, Apache 2.0; Windows 8 GB mínimo, 16 GB recomendado; Mac 8 GB ~3B, 16 GB ~7B: https://www.jan.ai/docs/desktop/install/windows , https://www.jan.ai/docs/desktop/install/mac
- llama.cpp, MIT, inferência em C/C++: https://github.com/ggml-org/llama.cpp
- WebLLM, roda no navegador com WebGPU, sem servidor: https://webllm.mlc.ai
- Sinal do tema: "Local LLM development is here?" (Klabbet, 7/12) e discussão no Hacker News: https://blog.klabbet.com/2026/12/07/local-llm-development-is-here/ , https://news.ycombinator.com/item?id=50807306

# Two tests

- Spreads: lista salvável, grátis, privacidade e "cancela a assinatura" são temas que circulam fora da bolha tech.
- Utility: 5 ferramentas com o que cada uma faz e quanto de memória pede, mais a regra 8 GB / 16 GB.
- Format (Wendt): lista de recursos. Goal: reactions. Fecha com o ♻️ aprovado.

# Visual

Claude Design: https://claude.ai/artifact/JkKcNKfdMM7hAwbsXbY5To (artboard Main). Manchete "Sua IA pode rodar sem internet." e 4 linhas com os logos oficiais em tile branco (Ollama, LM Studio, Jan, llama.cpp). WebLLM fica só no texto: o único logo oficial é o do grupo MLC, não do produto.

# Checks

- Lint post: PASS (0 severe, 0 mild). Lint comentários +20 e +45: PASS.
- Arte conferida no PNG exportado 1080x1350.
- Agendamento: NÃO agendado. Aguarda aprovação do Castelli (Shoutrr, 21:30Z, URL raw fixada no commit).

# Brief

## Brief: 24/12 18:30 — IA rodando no seu notebook

- **Slot:** quinta 24/12, 18:30 BRT (21:30Z)
- **Goal:** `reactions`
- **Formato:** lista de recursos
- **Origem:** mantido do plano (score 13/15).

### Ganchos

1. Sua IA pode rodar sem internet.
2. IA de graça, offline, no seu notebook.
3. Cancela a assinatura. Roda no notebook.

### Ângulo

Lista salvável de 4 ou 5 ferramentas pra rodar modelo local, cada uma com uma frase do que faz e quanto de máquina pede (RAM). Quem é: estudante e profissional que não quer mandar dado sensível pra nuvem ou pagar assinatura. Inclui o cuidado: modelo baixado de desconhecido é código (gancho pro post de 26/12 08:00 sobre golpes). Fecha com "♻️ Salva pra não perder..." (closer aprovado).

### Fatos com fonte

- Ferramentas: Ollama, LM Studio, llama.cpp, Jan (e um app que roda no navegador). Conferir no site oficial de cada uma: licença, sistemas suportados, se é grátis, e a RAM mínima recomendada pra um modelo pequeno.
- Sinal: "Local LLM development is here?" — 516 pontos e 431 comentários no HN (8/12). https://blog.klabbet.com/2026/12/07/local-llm-development-is-here/ · https://news.ycombinator.com/item?id=50807306
- Reddit (r/stocks, 19/12, 3.187 upvotes): "como não é bolha se um modelo grátis no laptop já escreve meu código?" — bom contexto, não usar como dado.

### Assets reais

- Logos oficiais de Ollama, LM Studio, llama.cpp (ggml), Jan, baixados dos sites/repos oficiais e salvos em `brand/design/logos-third-party/`.

### Regras que valem (ler antes de produzir)

- Vault `castlelli/castellismind`, branch `claude/project-thread-rphrx1` (as regras de marca ainda não estão na main): `brand/channels/LINKEDIN.md` (cadência, 2 testes, ganchos curtos, posts e comentários), `brand/VOICE.md` e `MY-VOICE.md` (Q27 é o post de referência), `WRITING-RULES.md`, `brand/design/DESIGN.md` e `tokens.json`, `brand/channels/COURSE-POST.md` (só no post das 20:30).
- Gancho: curto (cerca de duas linhas curtas na arte), instigante, provoca e não explica. Número redondo vale mais que precisão contábil no gancho; o corpo fica 100% verdadeiro. Nada de subtítulo explicativo embaixo da manchete da arte.
- Texto em português, na voz dele (skills `write-like-castelli` / `linkedin-post-castelli`), humanizer e lint PASS. 900 a 1.300 caracteres, links no primeiro comentário (exceto no post de cursos), sem "Concorda?" nem "comenta SIM". Sobre o conteúdo, não sobre ele (R-012). Sem lado político.
- Arte (a parte mais importante, tem que sair perfeita): feita no Claude Design, 1080x1350, paleta do zip (papel #F3F1EA, tinta #16181D, coomassie #24338F, marca-texto #F2D43B), Source Serif 4 600 nas manchetes e IBM Plex Sans no corpo. Logos e imagens reais, nunca desenhados. Sem elementos de engenharia (cota, carimbo, rev., tabela de datasheet). Rodapé só com a assinatura "Vinicius Castelli", sem legendinha.
- Comentário fixado: o texto fixo aprovado (Reposte ♻️ / Manda / Siga @Vinicius Castelli). Kit de comentários e banco de respostas conforme LINKEDIN.md; posts de `comments` levam o comentário de CTA em +60 min.
- Entrega: `post.md` (post, comentário fixado, comentário de fontes, kit de comentários) e `image.png` nesta mesma pasta. Agendar pelo Shoutrr em UTC com Z (08:00 = 11:00Z, 12:30 = 15:30Z, 15:30 = 18:30Z, 18:30 = 21:30Z, 20:30 = 23:30Z), conferir o `scheduled_at` devolvido e criar o lembrete de go-live com o kit de comentários.
- Conferir de novo cada fato na fonte no dia da produção. Se algum número não se confirmar, corta ou troca, nunca inventa.
