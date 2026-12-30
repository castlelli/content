---
type: post
channel: linkedin
stage: published
language: pt
date: 2026-12-22
slot: "12:00"
published: 2026-12-22T15:00Z
shoutrr_id: 01a29de0-5e40-7435-b14d-b529bcdb7b5e
hook: "A invasão da 1Password começou com uma mensagem de recrutador aqui no LinkedIn"
image: "media/1200-teste-tecnico.png"
metrics:
  impressions:
  reactions:
  comments:
  reposts:
tags: [linkedin]
---
![[media/1200-teste-tecnico.png]]

# Post

A invasão da 1Password começou com uma mensagem de recrutador aqui no LinkedIn.

O recrutador dizia ser de uma fintech grande da Europa e ofereceu uma vaga de backend pra um desenvolvedor da empresa. Em 14 de novembro, o dev baixou o teste técnico e rodou no computador pessoal. O projeto tinha código malicioso escondido.

Desse computador o atacante pulou pra uma máquina Linux do trabalho, pegou o token do GitHub que o dev usava no terminal e três dias depois já copiava código privado. No fim exportou nomes, emails e identificadores de conta de clientes. Segundo a 1Password, os cofres de senha ficaram de fora.

Uma empresa que vende segurança caiu num teste técnico. Quem está procurando estágio é um alvo bem mais fácil.

Se um desconhecido te mandar um repositório pra rodar, abre o package.json, o requirements.txt ou o Makefile antes de instalar qualquer coisa. Um script de postinstall que baixa arquivo da internet já é motivo pra parar ali.

Eu rodo esses testes num container ou numa máquina virtual que não enxerga as minhas chaves. Docker com a pasta do projeto montada e mais nada resolve quase todos os casos, e nunca no computador em que estou logado no GitHub, no email da faculdade ou no banco.

Antes disso tudo, procura a vaga no site da empresa. Fintech de verdade anuncia a vaga na própria página de carreiras, e se ela não está lá, o teste não roda.

Já te mandaram um teste técnico pra rodar antes de qualquer conversa com alguém da empresa? Conta aqui o que tinha no repositório.

O relatório da 1Password está no primeiro comentário.

# First comment

O que a 1Password contou sobre a invasão, resumido pelo Cyber Security News: https://cybersecuritynews.com/1password-breach/

# My comments (Castelli posts these himself)

- **+0 min, first comment:** the links above.
- **+20 min:**

> Antes de rodar qualquer teste, abre o package.json e procura um postinstall. Se o "teste técnico" precisa baixar coisa da internet só pra instalar, parabéns: a vaga é de servidor do atacante.

- **+45 min:**

> O mais irônico é que a empresa vende cofre de senha. O cofre ficou intacto, quem abriu a porta foi o processo seletivo.

- **+60 min, CTA (comments posts):**

> Conhece alguém caçando estágio em tech? Compartilha ♻️ com essa pessoa antes que ela rode o próximo teste técnico. E siga @Vinicius Castelli pra mais coisa assim, de segurança e carreira.

# Reply bank (first 90 min: answer every comment, adapt, never paste twice)

- "Isso é paranoia": Paranoia barata, né? Um container sobe em cinco minutos. A 1Password tá pagando bem mais caro.
- "Eu sempre rodo em VM": VM ou container? Pergunto porque o pessoal aqui parece bem dividido.
- "Como saber se o recrutador é falso?": Dois testes rápidos: a vaga tem que estar no site da empresa, e o email tem que ser do domínio dela. Recrutador de "fintech grande da Europa" mandando Gmail já é meio golpe andado.
- Alguém conta que recebeu um teste suspeito: Caramba. E o que entregou que era golpe? Conta o sinal pra galera ficar esperta.
