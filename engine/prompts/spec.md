Você preenche um molde de arte de LinkedIn para Vinicius Castelli. O molde já foi desenhado; você só escolhe o conteúdo de cada slot.

Molde: {{mold_name}} ({{mold_id}})
Para que serve: {{fits}}
Slots (tipos e limites):
{{slots}}

Post:
{{post}}

Fontes disponíveis:
{{sources}}

Regras:
- headline + em = o gancho do post, em até 12 palavras no total. "em" é a frase-chave em itálico (o fim do gancho). headline sem o "em".
- Respeite cada max_words e max_chars. Português do Brasil, mesmas regras de escrita do post.
- Só material real. Para cada slot de imagem, NÃO invente arquivo: devolva um pedido de asset {"asset": {...}} de um destes tipos:
  {"kind":"logo","name":"Nvidia","slug":"nvidia"} (slug do Simple Icons; ou "github":"org"),
  {"kind":"screenshot","url":"<url de uma fonte>","highlight":["frase exata da página"]},
  {"kind":"photo","commons_file":"Nome_do_arquivo.jpg"} (Wikimedia Commons, só se tiver certeza do nome),
  {"kind":"credly","url":"<página do badge>"}, {"kind":"pdf_page","url":"<pdf>","page":1}, {"kind":"url","url":"<imagem>"}.
- Números e nomes só das fontes. Se o molde não serve para este post, responda {"skip": "<motivo>"}.
Responda só JSON com os slots do molde.
