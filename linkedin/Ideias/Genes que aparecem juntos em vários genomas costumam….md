---
type: post
channel: linkedin
stage: idea
language: pt
date: 2026-11-27
slot: "00:00"
hook: "Genes que aparecem juntos em vários genomas costumam trabalhar juntos"
image: "media/2026-11-rotifer-compactacao-rotifer-compact-cover.png"
media: ["media/2026-11-rotifer-compactacao-rotifer-compact-reel.mp4"]
metrics:
  impressions:
  reactions:
  comments:
  reposts:
tags: [linkedin]
---
![[media/2026-11-rotifer-compactacao-rotifer-compact-cover.png]]

# Post

Genes que aparecem juntos em vários genomas costumam trabalhar juntos.

Essa é a ideia da análise de vizinhança gênica. Você escolhe uma proteína de interesse, pega os genes que estão em volta dela em cada genoma e compara. Se o mesmo vizinho aparece do lado dela em centenas de bactérias diferentes, provavelmente os dois fazem parte do mesmo processo.

Vizinho que se repete é pista de função.

O difícil é comparar isso a olho. Uma vizinhança é um desenho de setas num genoma. Mil vizinhanças são mil desenhos.

Compactar resolve isso. O ROTIFER transforma cada vizinhança em uma linha de texto. Cada gene vira uma letra com uma seta que indica a fita. A proteína de interesse ganha um asterisco. Uma barra marca onde a fita troca de sentido.

<-F|E->*Q->C->|<-B<-A

Um genoma, uma linha.

Com todas as vizinhanças nesse formato, dá pra empilhar milhares delas numa tabela, alinhadas pela proteína de interesse. O bloco que se repete aparece sozinho. No vídeo, é o E->*Q->C->.

Hoje o compact() do ROTIFER faz isso com 10.000 vizinhanças em 0,75 segundo. Antes levava 91. Comparei a versão nova com a antiga em 320 casos, e as 320 saídas deram idênticas.

Já está na master. Link nos comentários.

Se você trabalha com vizinhança gênica, roda o compact() na sua maior tabela e me conta quanto tempo levou.

♻️ Salve pra quando precisar e reposte pra quem trabalha com genômica comparativa.

## First comment

https://github.com/leepusp/rotifer/pull/151

## Re-rendering the video

`source/reel.html` is the animation (canvas, `draw(t)` for t in 0..12 s).
In `source/`, run `npm install`, then:

- video: `node render.mjs video out.mp4 12`
- stills: `node render.mjs stills cover 10.5` (writes `cover_10.5.png`)

Uses /usr/bin/google-chrome and the system ffmpeg. Inter / Inter Display must be installed as system fonts.

# Notas de produção

## rotifer compact(): o que é compactar vizinhanças

Vídeo: `rotifer-compact-reel.mp4` (1080x1350, 12 s em loop, sem áudio). Thumbnail: `rotifer-compact-cover.png`.
Source PR: https://github.com/leepusp/rotifer/pull/151
