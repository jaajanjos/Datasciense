# Proposta: produtos fracos do blog (PREPARO, nada foi alterado)

Feita em 15/12/2026 pela Execução (A), a pedido da C, para a rodada de qua 16/12 11h15. Só leitura: nenhum arquivo do blog foi mexido, nada apagado, sem preço.
Fontes: acessos_20261215_1015.csv (cliques por produto desde 29/11, sem testes e sem conferência), status_anuncios_2026-12-15_10h21.csv (213 anúncios), compras_atribuidas_20261215_1021.csv (vendas), LEITURA_ORGANICO_14_12_2026_20h35.csv, regras do passo 12 em plano_tecnicas_tarde.md.

## O que os dados dizem
- 213 anúncios, todos "Ativo" na verificação de 15/12 10h21 (nenhum fora do ar, sem estoque ou inativo).
- Cliques ao ML desde 29/11 (sem testes): 36 no total; só 15 produtos diferentes tiveram clique (o resto dos cliques são "Escolha rápida" 13 e "Comparativo rápido" 4, que não são produto).
- Portanto ~198 produtos têm 0 clique em 2,5 semanas. Pela regra do passo 12, isso é AMOSTRA PEQUENA (0,5 clique/dia no blog todo), não prova de ineficácia. "0 clique" só vale junto com critério 1, 2 ou 3, ou com 6+ semanas de dados (só a partir de ~10/01/2027).

## Proposta (critério 2: produto repetido, com número)
| Item do guia | Produto | Motivo (número) | Ação sugerida |
|---|---|---|---|
| 205 | Smart Tv Tcl 43" Qled Full Hd S5k (link longo "social/...") | Mesmo anúncio ML MLB5690651572 e mesmo catálogo MLB49197748 do item 213; 2 itens para 1 produto; 0 clique desde 29/11 | Tirar da página (reversível, com backup); manter o 213 |
| 213 | Smart TV TCL 43" QLED Full HD Google TV (link curto meli.la/2KcjRSk) | Repetido com o 205 | MANTER |

Antes de aplicar: confirmar em categorias.json em qual categoria (Áudio & TV) estão os dois e que ela fica com 6+ produtos depois.

## Critérios 1 e 3 (fora do ar / política)
- Critério 1 (7+ dias fora do ar sem substituto): nenhum candidato hoje (213 de 213 Ativo).
- Critério 3 (preço ou termo proibido sem como corrigir): nenhum candidato conhecido; rodar verificar_sem_preco.py antes de publicar (última rodada sem alerta em 15/12).

## Produtos que NÃO podem sair
- Os 15 produtos que tiveram clique desde 29/11 (Creatina Gummy YouMint, Halteres 5 kg, Lavadora Vonder LAV 1300, Kit Higiene Bebê 13 Peças, Combo Logitech MK270, Fone QCY HT08, Mouse Gamer Sem Fio, Kit 5 Potes Aero Home, Mop Giratório, Pen Drive SanDisk Ultra Shift 128 GB, Suporte de TV Fixo, Creatina Dux Creapure, Whey Bodybuilders 2 kg, SSD Kingston NV3 500 GB).
- Item 113 (Joint Fix 4 em 1 com Colágeno Tipo 2, 120 cáps.): o painel ML mostra venda do mesmo produto (comprada por outro canal, não pelo guia), então fica, pela regra "nunca tirar produto que já teve venda".
- Item 69 (Jogo de Lençol Percal): parecido com um lençol vendido; conferir à mão antes de qualquer decisão.
- Destaques M4 (piloto Áudio e TV) e qualquer categoria que ficaria com menos de 6.

## Decisão pedida à C
1. Aprovar tirar só o item 205 agora? (único com critério 2 provado.)
2. Os outros ~197 com 0 clique: não tirar agora; reavaliar a partir de 10/01/2027 (6+ semanas de dados), junto com a leitura do teste de abril. Se a C ou o dono quiserem reduzir já, preciso de uma regra extra (ex.: só os de categoria com muitos itens parecidos).

## FEITO em 15/12/2026 ~16h51 (ordem 3 da C, decisões 1 e 2 aprovadas)
- Item 205 (Smart TV TCL 43" link longo) TIRADO do guia; nada apagado de vez. Backups: Blog_WordPress\backups\pagina_2026-12-15_16h5105.html e pagina_2026-12-15_16h5108.html (guia antes) e os de cada categoria/início/menu em backups (16h5134 a 16h5143).
- Como os itens 206 a 213 foram renumerados (agora 205 a 212, guia com 212 itens), rodei publicar_categorias.py --publicar para refazer as 9 categorias, Natal, Escolha rápida, Início e menu. O antigo 213 agora é o item 212.
- Conferido: guia e /audio-e-tv/ HTTP 200; Áudio e TV com 34 cartões (mínimo 6); item 212 (ex-213) com link meli.la/2KcjRSk e foto da TV certos; só 1 TCL 43" no guia; verificar_sem_preco.py: OK, sem preço.
- ATENÇÃO (já era assim, não mexi): o texto alternativo (alt) da foto do item 212 diz "Computador Completo Fast Intel Core i5..." (sobra de troca antiga); a foto é a da TV. Sugiro corrigir o alt com a aprovação da C.
- Os outros ~197 com 0 clique ficam; reavaliar a partir de 10/01/2027.
