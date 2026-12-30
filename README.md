# Engine público de conteúdo

Sala de máquinas pública do LinkedIn de Vinicius Castelli: automações, ferramentas e conteúdo publicado.

## Mapa

- `engine/`: scripts e configuração da automação.
- `linkedin/`: notas e materiais organizados por mês e dia.
- `brand-public/`: materiais públicos da marca.
- `archive/`: estrutura antiga preservada pelo Git.

## Pausar

Em Settings → Secrets and variables → Actions → Variables, defina `ENGINE_ENABLED` e `COMMENTS_ENABLED` como `false`.
Os agendamentos de produção e comentários param; execuções manuais continuam disponíveis quando previstas pelo workflow.

## Secrets

Configure `GEMINI_API_KEY`, `GROQ_API_KEY`, `CEREBRAS_API_KEY`, `MISTRAL_API_KEY`, `OPENROUTER_API_KEY`, `SHOUTRR_API_KEY`, `LINKEDIN_TOKEN` e `NOGO_TERMS`.
As variáveis de Actions incluem `ENGINE_ENABLED`, `COMMENTS_ENABLED` e `SHOUTRR_ACCOUNT`.
