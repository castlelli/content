# LinkedIn de Vinicius Castelli

Tudo que vai pro LinkedIn mora aqui: texto, comentários, arte e fontes. O repositório é público porque o Shoutrr baixa as artes daqui.

## Pastas

- `posts/AAAA/MM/DD/HHMM-slug/`: o que foi publicado ou está agendado. Cada pasta tem `post.md` (texto, comentário fixado, comentário de fonte) e `image.png` (a arte final, 1080x1350). Cada dia tem um `README.md` com a grade do dia e o status.
- `agenda/AAAA/MM/DD/HHMM-slug/`: rascunhos dos próximos dias (plano da semana, releituras). Quando o post é aprovado, a pasta vai pra `posts/`.
- `descartados/AAAA/MM/DD/`: posts que foram trocados antes de sair. Ficam pra reaproveitar.
- `pesquisa/`: pesquisas de temas (last30days, Reddit, Polymarket, HN).

## Regras

- Só a arte final fica na pasta, sempre como `image.png`. Versões antigas saem.
- O link que o Shoutrr usa é `https://raw.githubusercontent.com/castlelli/content/main/linkedin/posts/AAAA/MM/DD/HHMM-slug/image.png`.
- Nada privado entra aqui.

## Comentários automáticos

O GitHub Actions (`.github/workflows/comments.yml`) roda `scripts/autocomments.py` a cada 10 minutos, sem IA. Ele pergunta ao Shoutrr o que foi publicado nas últimas 6 horas, acha o `post.md` do horário (na `main` ou na branch mais recente) e posta pelo `scripts/li.py` o que falta: o comentário fixado, o de fontes e os bônus marcados `(+N min)` quando chega a hora. O `comments-ledger.tsv` evita repetir. Fixar o comentário continua sendo à mão no app.

Pra ligar: segredos `SHOUTRR_API_KEY` e `LINKEDIN_TOKEN` e a variável `COMMENTS_ENABLED=true` em Settings > Secrets and variables > Actions. Pra pausar, troca a variável pra `false`. Teste sem postar: Actions > comentarios-linkedin > Run workflow com "dry" marcado.

O `post.md` precisa ter `# Post` com o texto (a primeira linha é usada pra confirmar que é o post certo), `# Pinned comment`, `# Source comment` e, se quiser, seções como `# Bonus comment (+20 min)`.
