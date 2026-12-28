# T01: diagnóstico SEO (feito em 27/12/2026, por volta de 23h55, no lugar de 28/12 13h)

Só leitura. Nada foi publicado nem alterado no blog, no Search Console ou no Mercado Livre.

## 1. Search Console (visto na tela, Chrome lilás)

Propriedade `https://comprenolink.net/` verificada e com dados. A meta "verificar" do plano já está cumprida.

| Indicador (26/10 a 26/12) | Valor |
|---|---|
| Cliques | 9 |
| Impressões | 231 |
| CTR média | 3,9% |
| Posição média | 17,5 |
| Páginas indexadas | 35 |
| Não indexadas | 3 (um 404, um redirecionamento, uma alternativa com canônica) |
| Sitemaps | 2, processados, 20 páginas, lidos em 26/12 |

## 2. Achado principal: páginas com impressões dão erro 404

| Página | Impressões | Resposta em 27/12 |
|---|---|---|
| `/caixa-de-som-jbl-boombox-4-ou-go-5/` | 69 | 404 |
| `/air-fryer-ou-grill-eletrico/` | 31 | 404 |
| `/cafeteira-de-capsulas-ou-chaleira-eletrica/` | 11 | 404 |

Causa: os 11 artigos de comparação viraram rascunho na troca para os 108 anúncios (`STATUS_108_ANUNCIOS_23-12-2026.md`). Só testei essas 3. O blog tem hoje 20 páginas publicadas e nenhuma comparação.

Risco: o Google tende a tirar do índice o que responde 404, e o blog perde essas impressões.

Correção possível (precisa do "pode"): redirecionar cada endereço antigo para a categoria do mesmo assunto, ou refazer a página só com produtos dos 108.

## 3. Três temas propostos

Critério: a busca aparece no autocompletar do Google (pt-BR, 27/12) e os produtos estão entre os 108. O autocompletar não mostra volume de busca.

| # | Tema | Busca que aparece | Produtos do blog |
|---|---|---|---|
| 1 | Furadeira ou parafusadeira: qual escolher | "furadeira ou parafusadeira qual o melhor", "como escolher furadeira e parafusadeira" | Parafusadeira Bosch GSR 1000; furadeiras Bosch GSB 183-LI e 750 W |
| 2 | Power bank Anker ou Baseus: como escolher | "power bank anker ou baseus", "como escolher power bank para celular" | Anker 20.000 mAh 87 W; Baseus 20.000 mAh |
| 3 | Creatina Creapure ou monohidratada comum | "creatina creapure ou monohidratada qual a melhor", "como escolher creatina de qualidade" | Creapure 3VS 300 g; Dark Lab 1 kg |

Cuidados: no tema 3, não fazer promessa de saúde. Os títulos das páginas seguem sem "melhor".

Reserva: "micro-ondas ou air fryer" (há Panasonic, Electrolux e Mondial no blog).

## 4. Link direto ao anúncio

O gerador da Central de Afiliados diz que quem acessa o link encontra o produto recomendado no perfil social. Não vi opção de link direto na tela.

Não verificado: não gerei link de teste nem abri um link `meli.la` para medir os cliques até o produto. Portanto, nenhum link direto foi testado.

## 5. Próximo passo

T02: montar as 3 páginas em rascunho, com Stories e prévia clicável.
