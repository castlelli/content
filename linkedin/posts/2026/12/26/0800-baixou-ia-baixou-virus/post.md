---
slot: 2026-12-26 08:00 BRT (11:00Z)
goal: reactions
formato: how-to em carrossel (6 slides, um golpe por slide + como não cair)
status: publicado 26/12 10:13 BRT como carrossel PDF pela API do LinkedIn (urn:li:ugcPost:7542578625875972097). A versão das 08:00 (6 imagens via Shoutrr) foi apagada pelo Castelli: carrossel tem que ir como PDF.
canvas: https://claude.ai/artifact/6i8A8iktfub1Ccc8WsUnti
midia: carrossel.pdf (documento do LinkedIn, 6 páginas 1080x1350); image.png é a capa; slides/ tem cada página em PNG
alt: "Carrossel: Baixou um modelo de IA? Pode ter baixado um vírus. Três golpes reais de dezembro contra quem usa IA (modelos com trojan no Hugging Face, o verme AI-Hulud nos arquivos de agentes, fixes falsos em issues do Codex e do Claude Code) e três perguntas pra não cair."
---

# Post

Baixou um modelo de IA?
Pode ter baixado um vírus.

Dezembro foi o mês em que os golpistas descobriram quem usa IA.

Três golpes reais das últimas semanas:

1. Modelo envenenado no Hugging Face
Cinco modelos GGUF esconderam código no chat template, a parte que roda em todo prompt sem você ver. Um deles mandava o agente rodar um PowerShell que instalava um trojan. 2.428 downloads antes de alguém notar.

2. AI-Hulud, o verme dos agentes
Ele edita o CLAUDE.md ou o AGENTS.md do repositório. O agente lê o arquivo no começo da sessão, obedece, rouba suas credenciais e infecta o próximo repo. Já são 385 repositórios.

3. O "fix" falso nas issues
36 contas-robô comentaram soluções falsas em 45 repositórios, incluindo os do Codex e do Claude Code. A "solução" era um comando de PowerShell. Pelo menos um dev rodou.

Como não cair:
• Modelo de conta desconhecida? Passe o gguf-radar antes de abrir.
• Leia o CLAUDE.md e o AGENTS.md de todo repo que clonar. Agora eles são código.
• Comando colado em comentário não é fix. Nunca rode iex ou curl | bash de estranho.

As fontes estão no primeiro comentário.

# Pinned comment

Reposte ♻️ pra mais gente ver isso no feed.
Manda pro amigo que baixa modelo de IA sem olhar quem publicou.
Siga @Vinicius Castelli: todo dia um post de tecnologia, carreira e ciência que vale o seu tempo.

# Comentário de fontes (+0 min)

Modelos GGUF com trojan no Hugging Face (Malspark, com o gguf-radar): https://malspark.com/blog/malicious-gguf-models-hugging-face/
AI-Hulud, o verme dos agentes (Air Security): https://www.air.security/blog-posts/ai-hulud
Resumo do AI-Hulud (TechCrunch): https://techcrunch.com/2026/12/15/a-new-kind-of-cyberattack-is-targeting-coding-agents/
Os fixes falsos no Codex e no Claude Code (BleepingComputer): https://www.bleepingcomputer.com/news/security/fake-fixes-in-openai-codex-claude-code-github-issues-push-malware/

# Comentário +20 min

O detalhe mais sinistro do primeiro golpe: um dos modelos nem precisava que você rodasse nada. Ele só ativava quando a mensagem tinha "What is" e aí mandava o agente baixar e executar o script sozinho. Quem dá shell pro agente deu shell pro golpista.

# Banco de respostas (adaptar ao que a pessoa escreveu, nunca colar igual)

- Quem diz "eu só uso modelo oficial": "Faz bem. O problema é que conta nova com nome parecido com o oficial é exatamente o golpe."
- Quem pergunta se Ollama ou LM Studio protegem: "O template roda dentro deles. Não dá pra confiar só no runtime, vale olhar quem publicou."
- Quem usa Claude Code ou Codex no trabalho: "Você revisa o CLAUDE.md dos repos que clona? Pergunta honesta, eu também demorei pra começar."
- Quem diz que é exagero ("foram só 385 repos"): "Hoje. O que assusta é como ele espalha: um repo infecta o próximo sem ninguém clicar em nada."
- Quem pergunta onde estão as fontes: "Tá tudo no primeiro comentário, com os links originais."
- Piada leve (uma em três, no máximo): "Antes era 'não abre anexo de estranho'. Agora é 'não deixa seu agente ler README de estranho'."

# Fatos e fontes (conferidos em 23/12/2026)

- Malspark escaneou 3.273.389 repos públicos do Hugging Face e achou 5 modelos GGUF maliciosos de 2 contas (Mir2k e timdedid). 2.428 downloads até 27/11/2026. São downloads, não vítimas: o Hugging Face conta downloads, e o relatório não diz quantas máquinas rodaram o payload, por isso o post diz "downloads". Mir2k: executável depois do último tensor + template que imprimia um comando PowerShell (RAT para Windows). timdedid: diretiva escondida quando a mensagem tem "What is", mandando agente com shell baixar e rodar script. Ferramenta gguf-radar (MIT). Fonte: malspark.com, 27/11/2026.
- AI-Hulud (Air Security): altera arquivos de configuração de agentes (AGENTS.md, CLAUDE.md), rouba credenciais e sobe mais arquivos envenenados; 385 repositórios em 50 contas. Fonte: TechCrunch 15/12/2026, citando o relatório da Air.
- Fixes falsos: 36 contas-robô, pelo menos 45 repositórios (incluindo OpenAI Codex e Anthropic Claude Code), one-liner PowerShell ofuscado (iex/irm) que baixava um loader; pelo menos um dev confirmou ter rodado o comando na issue do Claude Code. Fonte: BleepingComputer, resumido pela Aviatrix em 19/12/2026.
- O brief previa "cerca de 2.400 vítimas": corrigido para downloads.

# Arte

Carrossel de 6 páginas no Claude Design (v2, 24/12, depois do feedback "sem emojis, slides variados, menos lineares"). Cada slide tem um fundo e um elemento físico diferente, sem logos:
1. Capa em tinta: o gancho, um terminal rodando "ollama run modelo-7b.gguf" com o comando PowerShell escondido sob marca-texto e um ".gguf" gigante atrás.
2. Golpe 1 em papel: "2.428" gigante e a página real do relatório da Malspark inclinada.
3. Golpe 2 em coomassie: 385 pontos (um por repositório infectado) com o cartão de um CLAUDE.md envenenado por cima.
4. Golpe 3 em papel: um comentário falso de issue com o "iex (irm …)" sob marca-texto, por cima da reportagem real do BleepingComputer.
5. Proteção em tinta: um cartão amarelo com as 3 perguntas em checkbox e um "?" gigante atrás.
6. Final em papel: o pedido de repost e um leque com as 3 páginas reais das fontes.
Exportado com export-dc.mjs (exit 0). Prints das fontes tirados em 24/12/2026. Pro Shoutrr: subir carrossel.pdf como documento; se não aceitar PDF, subir os 6 PNGs de slides/ como imagens múltiplas.
