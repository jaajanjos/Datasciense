# Estudo: nossa página converte? (18/12/2026)

## Resposta curta
**Ainda não dá para saber.** O tráfego é pequeno demais: cerca de 27 visitas em 7 dias (leitura de 14/12). O nosso critério (estudo dos 10 motivos) pede pelo menos 100 visitas antes de dar uma cor. Os 15 cliques ao Mercado Livre do período incluem testes e cliques repetidos da mesma visita; não servem como taxa.
O que dá para dizer: a estrutura tem pontos que, segundo as referências, atrapalham e são fáceis de corrigir.

## Nossa página hoje (medida no celular, 375 x 812)
| Item | Página inicial | Guia 2026 |
|---|---|---|
| Tamanho | 9 telas, 940 palavras | 291 telas, cerca de 18 mil palavras, 213 imagens, 857 links ML |
| Primeiro botão | abaixo da primeira tela (a foto do 1º produto apareceu em branco no primeiro carregamento) | primeiro link ML na tela 1,6; antes há 2 parágrafos de introdução e avisos |
| Busca | não tem | não tem |
| Fotos | todas com carregamento atrasado (lazy), inclusive a primeira | 209 de 213 com lazy |
| Outros | aviso de cookies cobre a parte de baixo | data "Links verificados em 02/12/2026" está velha (verificamos em 18/12) |

Pontos bons: aviso de afiliado, "você compra no Mercado Livre", categorias, tabela "Escolha rápida", sem preço, canal do WhatsApp e alertas.

## O que o mercado mostra (com a força de cada dado)
| Dado | Fonte | Força |
|---|---|---|
| Não usar lazy na imagem da primeira tela: no teste do Google, o carregamento da imagem principal (LCP) ficou 18% mais rápido | [web.dev](https://web.dev/articles/lcp-lazy-loading) | Forte (dado primário) |
| Texto simples (5º a 7º ano) converteu 11,1% contra 5,3% em texto difícil; 83% das visitas são de celular; mediana geral 6,6% | [Unbounce 2024](https://unbounce.com/conversion-benchmark-report/) | Média (primário, mas só clientes deles e outro tipo de página) |
| Tabelas largas funcionam mal no celular | [Baymard](https://baymard.com/research-articles/use-product-tables-for-desktop-product-listings) | Média (pesquisa de usabilidade, público B2B) |
| Cliques ao vendedor em páginas de review: 3% a 8%; venda por clique: cerca de 1% a 3% | [WeCanTrack](https://wecantrack.com/insights/affiliate-conversion-statistics/) e outros | Fraca (compilações que se repetem e se contradizem) |

## Páginas parecidas (vistas em 18/12)
| Página | O que faz |
|---|---|
| [Achado Explicado](https://achadoexplicado.github.io/) | busca no topo, produto antes de texto longo, cerca de 23 itens, mostra preço (nós não podemos, por política nossa) |
| [Achados que Resolvem](https://achadosqueresolvem.github.io/) | convite ao WhatsApp no topo, listas por categoria, 1 produto em destaque |
| [Achados do Dia](https://achados-do-dia-busca.vercel.app/) | busca e cerca de 15 categorias; jogos antes do catálogo atrasam os produtos |

São páginas pequenas, sem dados de resultado publicados. Servem como comparação de formato, não como prova de que convertem mais.

## Mudanças propostas (nada foi alterado no blog)
| # | Mudança | Onde | Esforço | Quando |
|---|---|---|---|---|
| 1 | Tirar o lazy das 2 primeiras fotos | início e guia | pequeno | já |
| 2 | Atualizar a data "Links verificados em" (automática a cada verificação) | guia | pequeno | já |
| 3 | Encurtar a introdução do guia a 2 linhas e levar os avisos para baixo da "Escolha rápida" (o aviso de afiliado continua visível no topo, em 1 linha) | guia | pequeno | já |
| 4 | Vídeos ("Você viu nos nossos vídeos"): cartão menor, para o botão aparecer na primeira tela | início | médio | já |
| 5 | Busca simples por produto | início e guia | médio | janeiro |
| 6 | Guia mais curto: 3 a 5 destaques por categoria e link para a página da categoria (não apagar produtos) | guia | grande | janeiro, com dados de cliques |

**Não recomendo:** mostrar preço, pop-ups, contagem regressiva, encurtador ou redesenhar tudo agora.

## Como medir (antes x depois)
- Registrar 14 dias de visitas e cliques ao ML por origem antes da mudança e 14 depois.
- Decidir só com 100 visitas ou mais; separar visitas de teste.
- Alvo já aprovado: cliques ao ML / visitas 25% ou mais; venda / clique 6%.
- O gargalo medido continua sendo **visitas** (cerca de 3 a 4 por dia). Melhorar a página sem mais visitas não aumenta venda de forma perceptível.

## Limites desta pesquisa
Poucos estudos sérios sobre blog de afiliado do Mercado Livre; um dos sites não abriu (conteúdo por JavaScript); não há dados de resultado dos concorrentes.
