---
type: post
channel: linkedin
stage: idea
language: pt
date: 2026-12-22
slot: "00:00"
hook: "Um MCP foi baixado 43 milhões de vezes em 1 mês"
image: "media/mcps-claude-mcps-claude.png"
metrics:
  impressions:
  reactions:
  comments:
  reposts:
tags: [linkedin]
---
![[media/mcps-claude-mcps-claude.png]]

# Post

Um MCP foi baixado 43 milhões de vezes em 1 mês.

Esses são os MCPs mais úteis pra quem usa o Claude.

O dos 43 milhões é o Playwright, que deixa o Claude abrir o navegador e testar o seu site. MCP é um conector entre a IA e os programas que você já usa.

Sem MCP, você é o estagiário do Claude. Copia o erro, cola no chat, copia a resposta, cola no editor e testa na mão.

Com MCP, você pede uma vez. O Claude lê o erro no Sentry, corrige o código, testa o site pelo Playwright e abre o PR no GitHub.

1 pedido, 3 programas, zero copia e cola.

E o padrão é aberto. Alguém cria o conector uma vez e ele pode rodar no Claude, no ChatGPT e no Cursor.

Esses são 18 dos mais populares.

1. Playwright testa seu site num navegador. 43 milhões de downloads por mês.

2. Context7 puxa a documentação atual da biblioteca que você usa. 444 mil instalações no Claude Code.

3. Chrome DevTools descobre por que sua página tá lenta. 11 milhões de downloads por mês.

4. Sentry lê os erros do seu app em produção. 1 milhão de downloads por mês.

5. Atlassian mexe no Jira e no Confluence por você. 106 mil instalações.

6. Notion lê e escreve nas suas páginas. 1,3 milhão de downloads por mês.

7. Linear cria e organiza tickets. 53 mil instalações.

8. Supabase consulta seu banco de dados. 127 mil instalações.

9. Codebase Memory faz um grafo do seu código. 10 vezes menos tokens em 31 repositórios, com a qualidade da resposta caindo de 92% pra 83%.

10. Blender modela em 3D a partir de texto. 37 mil estrelas no GitHub.

11. Serena busca e refatora código. 89 mil instalações.

12. GitHub cuida de issues e PRs. 347 mil instalações.

13. Figma passa seu design pra código. 193 mil instalações.

14. Slack busca e resume as conversas do time. 118 mil instalações.

15. Gmail acha e resume seus emails.

16. Google Drive busca e lê seus arquivos.

17. Canva cria e edita seus designs.

18. Google Calendar vê sua agenda e marca reuniões.

Só não instala os 18. Cada MCP pode ocupar contexto antes de você usar. No Reddit, alguém conectou 6 no Claude Code e gastou 30 mil tokens antes do primeiro prompt.

30 mil tokens pra dizer oi.

Escolhe 3 dessa lista e desinstala o que você não usou esse mês. Os links estão no primeiro comentário.

♻️ Salva pra não perder e reposta pra ajudar alguém que usa o Claude.

## First comment

Playwright  
https://github.com/microsoft/playwright-mcp

Context7  
https://github.com/upstash/context7

Chrome DevTools  
https://github.com/ChromeDevTools/chrome-devtools-mcp

Sentry  
https://mcp.sentry.dev

Atlassian  
https://github.com/atlassian/atlassian-mcp-server

Notion  
https://github.com/makenotion/notion-mcp-server

Linear  
https://linear.app/docs/mcp

Supabase  
https://github.com/supabase/mcp

Codebase Memory  
https://github.com/DeusData/codebase-memory-mcp

Blender  
https://github.com/ahujasid/mcp-for-blender

Serena  
https://github.com/oraios/serena

GitHub  
https://github.com/github/github-mcp-server

Figma  
https://github.com/figma/mcp-server-guide

Slack  
https://docs.slack.dev/ai/slack-mcp-server/

Gmail  
https://claude.com/marketplace/connectors/gmail

Google Drive  
https://claude.com/marketplace/connectors/google-drive

Canva  
https://www.canva.dev/docs/apps/mcp/

Google Calendar  
https://claude.com/marketplace/connectors/google-calendar

## Re-rendering the image

In `source/`, run:
`google-chrome --headless --hide-scrollbars --window-size=1080,1350 --virtual-time-budget=10000 --screenshot=../mcps-claude.png "file://$PWD/mcps-claude.html"`

# Notas de produção

## 18 MCPs pra usar no Claude

Image: `mcps-claude.png` (1080x1350).
Canvas: https://claude.ai/artifact/5JgUN97Stgsrqo4xLB881t (private).
