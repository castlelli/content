---
type: post
channel: linkedin
stage: idea
language: pt
date: 2026-11-27
slot: "00:00"
hook: "Rotifer now compacts 10,000 gene neighbourhoods in 0.75 seconds. It used to take 91"
image: "media/2026-11-rotifer-compact-gene-compact-cover.png"
media: ["media/2026-11-rotifer-compact-gene-compact-reel.mp4"]
metrics:
  impressions:
  reactions:
  comments:
  reposts:
tags: [linkedin]
---
![[media/2026-11-rotifer-compact-gene-compact-cover.png]]

# Post

Rotifer now compacts 10,000 gene neighbourhoods in 0.75 seconds. It used to take 91.

Compacting turns the genes around a query protein into one line of text. Each gene gets its letter and an arrow for its strand, the query gets a star, and a bar marks where the strand flips. Once every genome is a string, you can line up thousands of them in a table and see which neighbours stay next to your protein. Genes that keep showing up together usually work together.

One line per genome makes conserved neighbourhoods easy to spot.

The old code built each neighbourhood on its own. It oriented one, wrote it out, then moved to the next. The new code runs each step once over the whole table and never sorts a row. At 1,000 neighbourhoods it went from 9 seconds to 0.08.

Each step now runs once for the whole table. That's where the 121x comes from.

Speed is worthless if the answer changes. So I kept a frozen copy of the old code and ran both on 40 random tables with 8 option combinations each. All 320 comparisons gave identical output, down to the column types. The output differs in only 4 documented cases, each with its own test. One of them is a crash under pandas 3 that's gone now.

320 out of 320 identical.

The video shows the same 8 genomes in both versions. On the left, the old code works one genome at a time. On the right, rotifer today works one step at a time across all of them.

It's merged into master. Link in the first comment.

If you work with gene neighbourhoods, pull it and run compact() on your biggest table.

## First comment

https://github.com/leepusp/rotifer/pull/151

## Re-rendering the video

`source/gene-compact-reel.html` is the animation; open it in a browser to scrub through it.
To render the MP4: in `source/`, run `npm install`, then
`node render.mjs "$PWD/gene-compact-reel.html" out.mp4 cover.png`
(uses /usr/bin/google-chrome and the ffmpeg binary from ffmpeg-static).

# Notas de produção

## rotifer compact(): 91 s to 0.75 s

Video: `gene-compact-reel.mp4` (1080x1350, 17 s, no audio). Thumbnail: `gene-compact-cover.png`.
Source PR: https://github.com/leepusp/rotifer/pull/151 (merged 2026-11-26).
