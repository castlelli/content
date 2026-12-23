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
