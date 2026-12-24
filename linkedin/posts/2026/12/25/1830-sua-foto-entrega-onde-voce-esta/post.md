---
type: post
stage: scheduled
channel: linkedin
date: 2026-12-25
slot: "18:30"
scheduled_for: 2026-12-25T21:30:00Z
language: pt
goal: reactions
pillar: interesting
format: opinião forte + how-to de proteção (formato vencedor da releitura Claude)
hook: "Tirar o GPS da foto virou teatro."
remake_of: "Ruben Hassid: This is scary: GeoSpy AI tracks your exact location from a social media photo in 2 seconds."
canvas: https://claude.ai/artifact/HxZJmv5NsniuUdoQuY75aB
image: image.png
shoutrr_id: 01a2a9f1-04a9-7d8d-b972-3c574fd73f72
tags: [post, releitura-hassid]
---

# Post

Tirar o GPS da foto virou teatro.

A IA acha você sem ele.

A McAfee testou 21.236 fotos de viagem. Sem GPS, sem metadado, sem nome de arquivo. Só a imagem.

Dois modelos abertos, que qualquer um baixa de graça, acertaram cidade e país em 87% e 91% das fotos.

Eles olham o que você não olha. Placa de rua, faixa no asfalto, fachada de loja, idioma, tipo de árvore, luz.

Num dos testes, tiraram as pessoas e os pontos turísticos de uma foto de pôr do sol. O ChatGPT acertou a cidade mesmo assim.

"Desliga a localização da câmera" é o conselho de segurança mais repetido da internet, e hoje ele só serve pra você se sentir seguro.

Quem paga a conta é a sua tia, que posta o Natal inteiro em tempo real com o perfil aberto. O golpista pega a foto, descobre a cidade e manda uma mensagem urgente citando o lugar. Parece real porque o detalhe é real.

Postar viagem ao vivo com perfil aberto virou o novo "senha 123456".

O que funciona de verdade:

Posta depois de voltar.
Fecha o perfil pra quem você conhece.
Olha o fundo antes. Hotel, placa, cartão de embarque.
Mensagem urgente que cita onde você está, confirma pelo app oficial.

Me fala se eu estou exagerando ou se você ainda posta em tempo real.

# Pinned comment

Reposte ♻️ pra mais gente ver isso no feed.
Manda pro amigo que sempre pergunta onde você acha essas coisas.
Siga @Vinicius Castelli: todo dia um post de tecnologia, carreira e ciência que vale o seu tempo.

# Source comment (+0 min)

O estudo da McAfee, com os exemplos e as dicas completas:
https://www.mcafee.com/blogs/mcafee-news/ai-travel-photo-location-scams-geolocation-research/
A ideia original é de um post do Ruben Hassid.

# +20 min

Mais uma dica da própria McAfee que ficou de fora: usa um e-mail separado, ou um apelido de e-mail, pras reservas da viagem. Se aparecer mensagem "do hotel" no seu e-mail de sempre, já é sinal de alerta.

# +60 min (CTA)

Se alguém da sua família posta tudo da viagem em tempo real, manda esse post pra essa pessoa antes do próximo feriado ♻️ E siga @Vinicius Castelli que amanhã tem mais.

# Reply bank

- Tirar a geolocalização ajuda, mas o teste foi feito justamente sem ela.
- A dica de postar depois de voltar é chata, mas é a que mais funciona.
- O fundo da foto entrega mais do que a gente imagina. Placa, calçada, fachada, tudo vira pista.
- Se alguém da sua família posta tudo em tempo real, um repost pode chegar nela antes do golpe.

# Two tests

- Spreads to non-followers: formato e gancho de um dos posts mais virais do Ruben Hassid, reescrito do zero pro público brasileiro, no dia em que todo mundo posta foto de Natal.
- Polêmica: opinião em primeira pessoa contra o conselho mais repetido ("desliga a localização"), comparação com "senha 123456" e pergunta aberta.
- Utility: quatro cuidados que dá pra aplicar hoje.

# Visual

Canvas: https://claude.ai/artifact/HxZJmv5NsniuUdoQuY75aB (board "18:30 · Sua foto entrega onde você está"). Headline "Tirar o GPS da foto *virou teatro.*" (v2, 24/12, pedido de mais polêmica) Hero desenhado (grade de repetição, Wendt): dez fotos de pôr do sol, nove com pino de localização em coomassie, uma sem. "9 em 10" em marca-texto (arredondado dos 91% do melhor modelo). Rodapé só com a assinatura.
Por que desenhado e não foto real: Wikimedia e Openverse estavam limitando acesso (429) e o site da McAfee bloqueia download direto (403), então não deu pra usar os prints do estudo.

# Facts and sources

Conferido em 2026-12-23 em https://www.mcafee.com/blogs/mcafee-news/ai-travel-photo-location-scams-geolocation-research/ (McAfee, Brooke Seipel, 1/7/2026):
- 21.236 fotos de viagem públicas, sem metadado, EXIF nem nome de arquivo.
- Gemma3 27B 87% e Qwen3 VL 30B 91% de acerto em cidade e país, rodando localmente nos computadores da McAfee, não em serviço público como o ChatGPT.
- Exemplo do pôr do sol: tiraram pontos turísticos e pessoas, o ChatGPT acertou Hastings-on-Hudson (NY).
- Golpe: foto pública + IA de visão grátis + mensagem urgente citando a cidade durante a viagem.
- Dicas: postar depois de voltar, perfil fechado, desconfiar de urgência que cita o lugar, contatar pelo site ou telefone oficial, e-mail separado de viagem.
- Cortado do rascunho por não se confirmar na fonte: "quando erravam a cidade, quase sempre acertavam o país", "computador comum" e o P.S. sobre o GeoSpy.

# Checks

- Lint: post v2 PASS (1203 chars, 0 severe, 0 mild)
- Image looked at (exported PNG via export-dc.mjs, exit 0): sim, 2026-12-23
