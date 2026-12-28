# Plano de vendas: blog, Instagram e Facebook (28/12/2026)

Afiliado Mercado Livre, só orgânico. Sem anúncio pago, sem Amazon, sem trocar os 108 produtos.
Situação: APROVADO pelo dono em 28/12 ("Pode começar"). O lote do blog só vai ao ar com o "pode" sobre a prévia.

## 1. Conclusão

1. O problema principal é falta de gente de fora: cerca de 2 visitas externas por dia.
2. Há riscos na conta de afiliado que precisam ser corrigidos antes de crescer.
3. Mais Reels do mesmo modelo não resolvem: os atuais têm em geral 1 ou 2 visualizações.

## 2. Números

| Medida | Resultado | Fonte e período |
|---|---|---|
| Visitas no blog, tudo | 147 | Rastreador, 29/11 a 28/12 |
| Visitas externas estimadas | 58, de 54 visitantes | Mesmo período, sem 9 aparelhos muito frequentes, provavelmente nossos |
| Visitas externas que clicaram num produto | 7 de 58 (12%) | Idem; amostra pequena |
| Visitas externas que viram 1 página só | 49 de 58 | Idem |
| Google | 9 cliques, 231 aparições | Search Console, 26/10 a 26/12 |
| Instagram | 668 visualizações, 88% de seguidores; 42 seguidores | Painel do Instagram, 30 dias |
| Reels do Instagram | mediana de 2 visualizações, média de 2,7 s assistidos, 0 curtidas, 0 salvamentos | 77 Reels lidos na Meta em 28/12 |
| Facebook | 482 visualizações, 0 seguidores novos | Meta, 28/11 a 27/12 |
| Reels do Facebook | mediana de 1 visualização; 17 de 50 com zero | 50 Reels lidos na Meta em 28/12 |
| Cliques no painel do Mercado Livre | 316 | Painel de afiliados, 29/11 a 27/12 |
| Vendas válidas | 0 | Painel de afiliados, 29/11 a 27/12 |
| Vendas recusadas por "conta vinculada" | 5 itens em 21/12; 12 de 27 itens desde setembro | Painel e histórico de vendas |

Limites: a separação entre visita nossa e visita externa é estimativa. A leitura dos Reels cobriu 127 publicações, não todas.

## 3. O que precisa melhorar

### A. Proteger a conta de afiliado (primeiro)
Fonte: Termos do programa, https://www.mercadolivre.com.br/ajuda/30228, lidos em 28/12.

| # | Achado | Cláusula | Correção |
|---|---|---|---|
| A1 | O painel do ML mostra 316 cliques e o rastreador do blog, 98 no mesmo período. O verificador (`6_verificar_anuncios.py`) abre os links de afiliado, e as conferências no Chrome também. Não dá para separar quantos dos 316 são nossos. | 1.9 e 2.5.2: clique automático ou artificial pode levar à exclusão | Conferir pelo endereço do produto, nunca pelo `meli.la`. Não rodar o verificador até corrigir |
| A2 | Compras de contas ligadas à do afiliado são recusadas | 3.1.1 (b) | Ninguém da casa ou ligado à conta compra pelos nossos links |
| A3 | As 3 páginas "X ou Y" publicadas hoje comparam produtos | 5.3 proíbe publicidade comparando os produtos dos links com outros | Reescrever como "Como escolher", cada produto sozinho, sem tabela lado a lado. Vale para as 12 páginas do SMART |
| A4 | Botão "Ver produto" não diz que leva ao Mercado Livre; na página dos vídeos o aviso só está no fim | 1.8 | Botão "Ver no Mercado Livre" e aviso no começo |
| A5 | Divulgação só gera pagamento em canal informado ao programa | 1.3 | Conferir se blog, Instagram e Facebook estão no cadastro |
| A6 | É vedado usar conta de familiar ou de terceiro nas atividades do programa | 1.2 (f) | O dono confirma se o titular da conta é quem participa do programa |
| A7 | Coleta automática de dados do site do ML é vedada | 4.4 (c) | Não repetir varredura em massa; usar as ferramentas da Central de Afiliados |

### B. Confiança e caminho até a compra
| # | Achado | Correção |
|---|---|---|
| B1 | Quem clica cai num perfil do ML chamado "r20250720181444", sem foto e com 1 seguidor | Nome "Compre no Link" e a logo |
| B2 | Menu ainda mostra "Presentes de Natal"; /black-friday/ também fala de Natal | Trocar por "Volta às aulas", que é a época |
| B3 | A lista dos vídeos mostra 108 itens sem prioridade | Abrir com 12 produtos em destaque; os 108 continuam |
| B4 | Nenhuma das 6 páginas principais testadas leva às 3 páginas novas | Link no início e na categoria certa |
| B5 | Aviso de cookies cobre a parte de baixo do celular e cita anúncios, que acabaram | Aviso menor, texto atual, mantendo Aceitar e Recusar |
| B6 | Nas categorias, avisos ocupam a primeira tela | Aviso em 1 linha e produto logo abaixo |
| B7 | Títulos "ofertas no Mercado Livre", genéricos | Título com o que a pessoa procura |

### C. Instagram e Facebook
| # | Achado | Correção |
|---|---|---|
| C1 | Muitos Reels iguais no mesmo minuto; faltam 84 no Facebook (24 até 30/12 e 60 de 04 a 08/01) | Passar os 84 para rascunho e soltar 1 por dia útil, começando pelos 12 em destaque |
| C2 | Vídeo de foto de catálogo; a pessoa sai em 2 a 3 segundos | 2 vídeos reais por semana, gravados com o celular: problema, produto em uso, link na bio |
| C3 | Capas pegam a troca de tela, com texto sobreposto | Capa limpa: foto e nome |
| C4 | Sem destaques no perfil; post antigo de boas-vindas fixado | 4 destaques; fixar o novo |
| C5 | Instagram recomenda menos contas com maioria de conteúdo não original | Reforça C2. Não há prova de que a nossa conta foi punida |

Fontes de C5: https://creators.instagram.com/blog/rewarding-original-creators-on-instagram e https://about.fb.com/news/2026/03/rewarding-original-creators-on-facebook/

### D. Google
| # | Achado | Correção |
|---|---|---|
| D1 | As páginas com mais aparições eram as comparações retiradas em 23/12 (caixa de som 69, air fryer 31, cafeteira 11). Hoje redirecionam | Recriar os temas como "Como escolher", com os 108 |
| D2 | 1 página por semana | Manter o ritmo, escolhendo tema que já apareceu no Google |

## 4. Os 12 produtos em destaque

Critério: já estão nos 108, preço até R$ 160, comissão estimada de R$ 10 a R$ 40, nota 4,7 ou mais. Preço só para uso interno.

| Produto | Comissão estimada |
|---|---|
| Whey concentrado | R$ 39,98 |
| Prancha Gama Avocado | R$ 35,80 |
| Kit Principia Essencial | R$ 25,41 |
| Creatina Creapure 3VS 300 g | R$ 24,14 |
| Kit 4 bermudas 2 em 1 | R$ 23,88 |
| Kit 22 soquetes com catraca | R$ 21,00 |
| Andador musical de empurrar | R$ 18,87 |
| Mochila grande para notebook | R$ 16,59 |
| Lixeira automática com sensor | R$ 14,68 |
| Garrafa térmica infantil escolar | R$ 13,82 |
| Mochila escolar 24 L | R$ 11,87 |
| Protetor facial L'Oréal FPS 60 | R$ 9,95 |

Por que essa faixa: metade das vendas já registradas foi de até R$ 51, e suplementos e beleza são a maioria delas. Não sabemos quanto veio do blog.

## 5. Calendário

| Quando | O que | Quem |
|---|---|---|
| Ter 29/12 11h | Corrigir o verificador (A1); passar os 84 Reels para rascunho antes das 13h (C1) | Planejamento |
| Ter 29/12 12h | Prévia única do blog: A3, A4, B2 a B7 | Planejamento |
| Ter 29/12, 10 min | Nome e foto no perfil do ML; conferir canais e titular (B1, A5, A6); fixar o post novo | Dono |
| Qua 30/12 11h | Publicar o lote do blog aprovado e conferir no celular | Execução |
| Qua 30/12 14h | Trocar 2026 por 2027 (já previsto) | Execução |
| Seg 04/01 11h | Primeiro placar; "Volta às aulas" no início; 1 Reel por dia útil | Planejamento e Execução |
| Seg 28/12 | Páginas "Como escolher caixa de som" e "Como escolher mochila escolar": FEITAS, adiantadas | Planejamento |
| Ter 05/01 11h | Canal do YouTube (já previsto) | Dono e Execução |
| Qui 07/01 11h | 2 primeiros vídeos reais (dono grava cerca de 15 min; nós editamos) | Dono e Execução |
| Seg 11/01 11h | Escolher a janela de 24 h ou 7 dias, comparando as duas tabelas de comissão | Dono |
| Seg 28/12 14h20 | Página "Como escolher air fryer": FEITA, adiantada a pedido do dono | Planejamento |
| Sex 29/01 11h | Balanço: o que trouxe visita, o que parar e o que dobrar | Planejamento e dono |

### Rotina fixa a partir de 04/01
| Dia | Tarefa |
|---|---|
| Segunda | Placar e conferência dos anúncios pelo endereço do produto |
| Terça | 1 página "Como escolher" |
| Quarta | Dono grava 2 vídeos curtos |
| Quinta | Publicar o vídeo 1 (Instagram, Facebook, YouTube se o canal existir) e Stories |
| Sexta | Publicar o vídeo 2 e responder comentários |

## 6. Metas (alvos, não previsão)

| Placar | Hoje | 29/01 | 26/02 | 31/03 |
|---|---|---|---|---|
| Visitas externas por mês | cerca de 58 | 150 | 300 | 500 |
| Visitas externas com clique no ML | 12% | 15% | 20% | 20% |
| Seguidores no Instagram | 42 | 80 | 150 | 250 |
| Vendas válidas no mês | 0 | 1 | 1 a 2 | 3 |

Conta: se 2% a 6% dos cliques virarem compra (hipótese), 1 venda pede de 17 a 50 cliques reais. Com 12% de cliques, são de 140 a 420 visitas externas.

Regra de ajuste: se até 29/01 os vídeos reais não passarem de 3 vezes a mediana atual, trocar o tipo de vídeo antes de aumentar a quantidade.

## 7. O que não fazer
- Anúncio pago, comprar seguidores, sorteio ou brinde (o sorteio é vedado na cláusula 4.4 (f)).
- Nova troca geral de produtos.
- Pedir para família comprar ou clicar.
- Publicar dezenas de Reels no mesmo dia.
