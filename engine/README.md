# Motor de conteúdo

Ferramentas grátis fazem o trabalho pesado um dia antes. O Claude só faz a edição final.

## O dia

| Hora (Brasília) | Workflow | O que faz | IA |
| --- | --- | --- | --- |
| 04:00 | `engine-gather` | Métricas dos posts de +2 e +7 dias nas notas, tendências (last30days, HN, RSS), ideias ranqueadas em `linkedin/_engine/ideas/` | Grátis (só pontua ideias) |
| 04:30 (de novo às 06:30 se faltar) | `engine-produce` | Por horário: 30 ganchos, rascunho até passar nos gates, 5 artes em moldes diferentes, crítico visual, 2 finalistas, nota `drafted` e o pacote em `linkedin/_engine/packets/` | Grátis |
| 05:30 | rotina diária do Claude | Lê só o pacote, escreve a versão final, escolhe a arte, aprova | Claude |
| Depois do sim dele | `linkedin-schedule` | Sobe a arte e agenda no Shoutrr | Nenhuma |
| Em cada horário | `linkedin-comments` | Comentário fixado e de fontes pela API do LinkedIn | Nenhuma |
| Domingo 07:00 | `engine-review` | Tabelas da semana por molde, horário, objetivo, gancho e formato, e quanto o Claude editou | Nenhuma |

Nada aqui publica sozinho. `produce` só escreve rascunhos.

## Peças

| Arquivo | Papel |
| --- | --- |
| `molds/` | 14 moldes refeitos das artes aprovadas (cada um com `mold.html`, `mold.json` e `sample.json`). Cores e fontes só da marca (`_base.css`, `brand-public/`). |
| `render.mjs` | Preenche um molde, renderiza 1080×1350 e 350 px (celular) e mede os gates de código: fontes carregadas, nada cortado ou fora da página, texto escondido sob outro elemento, contraste WCAG, texto mínimo, manchete (palavras, linhas, uma frase em itálico, sem colisão), assinatura, fundo nunca tinta. `--selftest` roda todos os moldes. |
| `gates.py` | Gates do texto: lint do Castelli, dobra (LI-03), sem pedido de repost no corpo (LI-09), sem placeholder, tamanho, termos privados, cada número confirmado na página da fonte. |
| `llm.py` | Roteador dos modelos grátis (Gemini, GitHub Models, Groq, Cerebras), com fallback e trava de privacidade. Papéis em `config.json`. |
| `critic.py` | Crítico visual (nota 1 a 10, `prompts/critic.md`) e torneio de pares. Referências da semana em `reference-board/`. |
| `assets.py`, `shot.mjs` | Logos reais (Simple Icons, GitHub), screenshots com marca-texto, fotos do Wikimedia, badges do Credly, páginas de PDF. |
| `gather.py`, `shoutrr.py`, `review.py` | Coleta, métricas e revisão semanal. |
| `produce.py`, `packet.py`, `finalize.py` | Produção, pacote de revisão e registro de quanto o Claude editou. |
| `schedule.py`, `autocomments.py`, `ensure_comments.py`, `fallback_slot.sh`, `li.py` | A automação sem IA de agendar e comentar. |

## Rodar à mão

```
npm install && npx playwright install chromium && pip install -r requirements.txt
node engine/render.mjs --selftest                         # todos os moldes
python engine/produce.py --date 2027-01-05 --mock         # o motor inteiro sem chaves
GITHUB_TOKEN=$(gh auth token) python engine/produce.py --date 2027-01-05 --slots 12:30
```

## Novo molde

O Claude desenha no Claude Design, no nível das artes aprovadas, e converte para `molds/<id>/` com slots `{{...}}`. O molde entra na rotação só se passar no `--selftest` e no teste cego contra o melhor molde atual.

## Pausar

Variável `ENGINE_ENABLED` = `false` (Settings > Secrets and variables > Actions > Variables). `COMMENTS_ENABLED` faz o mesmo para os comentários.

## Privacidade

Este repositório é público. Os modelos grátis só recebem material público (posts, fontes públicas, regras de marca). Notas pessoais ficam no vault privado e nunca vêm para cá. A lista privada de no-go fica no segredo `NOGO_TERMS`.
