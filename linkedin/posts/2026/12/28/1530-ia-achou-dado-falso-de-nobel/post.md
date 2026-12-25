---
slot: 2026-12-28 15:30 BRT (18:30Z)
goal: comments
formato: história + perspectiva única (ciência e IA)
status: agendado (aprovado pelo Castelli em 24/12 22:00 BRT)
shoutrr_id: 01a2aab7-d94b-7a41-8806-1cb395c2910e
scheduled_at: 2026-12-28T18:30:00Z
image_url: https://raw.githubusercontent.com/castlelli/content/5f2935988cb36bc1fdb3259fdf53d6dfb5069dfa/linkedin/posts/2026/12/28/1530-ia-achou-dado-falso-de-nobel/image.png
substitui: 1530-pare-de-dizer-que-ia-e-bolha (Castelli não gostou, 24/12; movido para linkedin/descartados/2026/12/28/)
canvas: https://claude.ai/artifact/WYxsVG6A8XUuu3yRd6XNg8
alt: "Manchete: A IA achou dado falso num paper de Nobel. Dois selos: 1 milhão de papers lidos, 500 suspeitos. Embaixo, a primeira página real do artigo da Nature de 2026 sobre gaiolas de proteína, com o nome David Baker grifado, e um cartão com o código np.random.seed(42), o 42 grifado, sobre fundo azul."
---

# Post

A IA achou dado falso num paper de Nobel.

A startup Blacklight Science pôs IA pra ler 1 milhão de artigos científicos de acesso aberto. Achou 500 que podem ter usado número gerado por computador no lugar de dado medido.

O truque é simples. Gerador de número aleatório parte de uma semente, e a mesma semente sempre dá a mesma sequência. Eles geraram dezenas de milhares dessas sequências e procuraram nos artigos. Medida de verdade não coincide com dezenas de números seguidos de um gerador. A semente favorita era 42.

Na lista caiu um artigo da Nature de 2026 do laboratório do David Baker, Nobel de Química de 2024. Ele remediu os dados, corrigiu a figura e escreveu: "como autor sênior, assumo total responsabilidade". Depois rodou IA nos próprios artigos e achou mais três problemas.

O outro lado também existe. Um autor disse que esqueceu um número de teste no lugar do dado real. Outro, da Mount Sinai, entrou na lista por um gráfico ilustrativo num suplemento de 34 páginas e chamou aquilo de "ciência caça-clique irresponsável".

Eu acho que auditoria por IA veio pra ficar, e ainda bem. Mas publicar lista antes de ouvir o autor confunde erro bobo com fraude.

Os links estão no primeiro comentário.

Você aceitaria uma IA auditando todos os seus artigos antes de publicar?

# Pinned comment

Reposte ♻️ pra mais gente ver isso no feed.
Manda pro amigo que sempre pergunta onde você acha essas coisas.
Siga @Vinicius Castelli: todo dia um post de tecnologia, carreira e ciência que vale o seu tempo.

# Comentário de fontes (+0 min)

Como a Blacklight achou os 500 artigos (Smithsonian): https://www.smithsonianmag.com/smart-news/a-startup-founder-used-ai-to-identify-500-scienific-papers-that-may-have-relied-on-made-up-data-including-one-by-a-nobel-laureate-180990063/
O Baker confirma o erro e acha mais três (GeekWire): https://geekwire.com/2026/uw-nobel-laureate-david-baker-identifies-3-additional-papers-with-potentially-concerning-data
Os cientistas que dizem ter sido marcados injustamente (STAT): https://www.statnews.com/2026/12/17/ai-sleuths-academic-fraud-scientists-push-back-blacklight-metascience-observatory/

# Comentário +20 min

Detalhe que me pegou: quem reproduziu parte da lista da Blacklight foi um doutorando usando Claude Code, em umas duas horas. A figura do artigo do Baker bate com a sequência da semente 42 do numpy. Auditar ciência ficou barato demais pra alguém achar que não vai ser auditado.

# Comentário +45 min

Pra quem faz IC ou pós: o erro mais comum nessa lista nem é fraude, é dado de teste que ficou no lugar do real. Antes de mandar figura pro orientador, confere de onde veio cada número. Quem aqui já achou um placeholder esquecido no próprio código?

# Comentário +60 min (CTA)

Manda pro amigo do laboratório que ainda deixa np.random.seed(42) no meio da análise ♻️ Melhor ele achar antes da IA. E siga @Vinicius Castelli que eu conto esses bastidores da ciência sempre que aparecem.

# Banco de respostas (adaptar ao que a pessoa escreveu, nunca colar igual)

- Quem diz que é fraude e pronto: "Pode ser, mas tem caso de placeholder esquecido também. A própria Blacklight diz que é difícil saber a intenção."
- Quem defende a lista pública: "Concordo que tem que ser auditado. Só acho que avisar o autor antes custa pouco e evita injustiça."
- Quem acha que IA não devia julgar ciência: "Ela não julga, ela levanta a mão. Quem decide ainda é gente olhando o dado."
- Quem é da área de proteína ou bioinfo: "Você usa semente fixa nas suas análises? Pra reprodutibilidade faz sentido, o problema é quando vira dado."
- Quem pergunta se fraudador esperto escapa: "Escapa. Trocou a semente, esse método não pega. Pega o descuidado, não o profissional."
- Quem cita revisão por pares: "Revisor lê o artigo, não roda gerador aleatório contra 1 milhão de papers. É outra camada."
- Piada leve (uma em três, no máximo): "42 era a resposta pra vida, o universo e tudo mais. Agora é a resposta pra por que o paper foi corrigido."

# Fatos e fontes (conferidos em 24/12/2026)

- Smithsonian: Blacklight Science, fundada por Derik Kauffman; relatório em 10/12/2026; cerca de 1 milhão de artigos de acesso aberto; 500 que podem ter usado números gerados por computador em vez de dados reais; gerou dezenas de milhares de sequências aleatórias; geradores são determinísticos a partir da semente; muitos artigos usavam a semente 42; Kauffman usou o Claude (segundo o NYT). Outro autor admitiu placeholders esquecidos. Metascience Observatory (Dan Elton) achou ~380 em ~8 milhões, 147 em comum.
- GeekWire (18/12): artigo do Baker na Nature (maio 2026, Wang et al., gaiolas de proteína quasissimétricas); em 14/12 confirmou o erro numa figura, postou a imagem corrigida e os dados; revisão interna com agentes de IA achou mais três anomalias; "As senior author I take full responsibility for these inaccuracies." Sem retratação até agora. Baker dividiu o Nobel de Química de 2024.
- STAT (17/12): Alexander Tsankov (Icahn School of Medicine at Mount Sinai) marcado por um gráfico num suplemento de 34 páginas, ilustrativo, feito com dados simulados; chamou de "irresponsible clickbait science".
- LessWrong (13/12): doutorando da OHSU reproduziu 28 de 38 achados testados com Claude Code em cerca de duas horas; a figura do artigo do Baker bate com a sequência normal do numpy com semente 42.
- "Remediu os dados" = Smithsonian: em 14/12 ele postou dados remedidos manualmente.
- Arte: a "linha que entregou" np.random.seed(42) é ilustrativa da semente encontrada, não um trecho do código do laboratório.

# Arte

`image.png`: fundo coomassie, manchete em papel "A IA achou dado falso num paper de *Nobel*." (Nobel em itálico marca-texto; v2 de 24/12, o Castelli pediu verbo mais explícito que "pegou"), dois selos ("1 milhão de papers lidos", "500 suspeitos") e, como elementos físicos, as duas primeiras páginas reais do artigo da Nature (PDF do Institute for Protein Design, renderizado em 24/12) com o nome David Baker grifado, mais um cartão de papel com np.random.seed(42). Feita no Claude Design (canvas acima), exportada com export-dc.mjs (exit 0). Lint do post (1.286 caracteres) e dos comentários: PASS (o ♻️ do CTA é a exceção aprovada).
