# Roteiro do Claude — substituição automática dos anúncios fora do ar (comprenolink.net)

Responda sempre em português do Brasil. Você está sendo chamado pelo programa `3_substituir_com_claude.py`.
O dono autorizou (09/11/2026) a substituição **automática, sem aprovação prévia**: ele valida depois cada link e
produto e, se houver erro, corrige pelos programas. Mesmo assim, siga as regras abaixo com rigor.

## Regras que nunca mudam
- **Nunca** digite senha, nunca faça login, nunca burle captcha. Se o ML pedir login/captcha, pare e registre.
- **Não** edite o blog: quem troca no WordPress é o programa `4_aplicar_no_blog.py`, lendo o arquivo que você grava.
- Ritmo humano: uma página por vez, sem abrir dezenas de abas. Feche as abas que abrir.
- Não invente dados: título, imagem e textos vêm da página do anúncio.
- **POLÍTICA DO BLOG (regra do dono): nenhum texto do cartão pode ter PREÇO** (nem "R$ ..." no nome, título, selo, descrição, benefícios ou "ideal para"), nem "mais vendido", "líder", "melhor/menor preço", "oferta do mês", "garantido" ou "Olha o que eu encontrei!". O `nome` é o título do produto SEM preço. O preço serve só para você conferir a faixa; vai no campo `preco` apenas para o histórico.

## Entrada
Leia `pendencias_substituicao.json` (nesta pasta). Cada item de `pendentes` tem: item, nome_no_blog, titulo_no_ml,
categoria, situacao_ml, link_antigo, catalogo_mlb, preco_antes, preco_min, preco_max, busca_mesmo_produto e
busca_mesmo_tipo. Os requisitos estão em `requisitos_substituto`. Processe no máximo `MAX` itens (o programa informa).

## Navegador (FIXADO em 21/12/2026: Chrome LILÁS "comprenolink")
Use as ferramentas `mcp__claude-in-chrome__*`. Primeiro `list_connected_browsers` e escolha, com `select_browser`, o navegador de
`deviceId` **0ddbe0c9-cfbe-45d6-a5fb-bf5c21e9b503** (Chrome lilás, ML Afiliados logado, conta "Rosana"). Se esse deviceId não estiver
na lista, use o outro navegador conectado neste computador que tenha o ML Afiliados logado (confira abrindo
https://www.mercadolivre.com.br/afiliados/dashboard: deve mostrar "Métricas"). Abra uma aba nova (`tabs_create_mcp`) e feche-a no fim.
Se nenhum navegador estiver conectado ou o dashboard não abrir logado, **não** tente contornar: grave o arquivo de saída com
`"situacao_geral": "navegador_indisponivel"` e o motivo. NUNCA diga "navegador_indisponivel" só porque a barra "Afiliados" não apareceu:
isso acontece também quando o PRODUTO não é elegível (veja o teste abaixo).

## TESTE DE ELEGIBILIDADE (obrigatório, descoberto em 21/12/2026)
Nem todo anúncio pode gerar link de afiliado. Antes de escolher um substituto, e para GERAR o link, use o **Gerador de links da Central
de afiliados**: abra https://www.mercadolivre.com.br/afiliados/linkbuilder, clique na caixa de URLs, cole a URL do anúncio (a da página
do produto, sem parâmetros), confira que a etiqueta é `r20250720181444` e clique em **Gerar**. Se aparecer "Este produto não cumpre com
os requisitos do Programa" ou "Não foi possível gerar o link", o produto NÃO paga comissão: **descarte-o e escolha o próximo candidato**
(registre o descartado em `conferido`). Se gerar, escolha "Link curto" e leia o `https://meli.la/...` do campo (por JavaScript).
Esse gerador substitui a barra "Afiliados" do topo da página, que nem sempre aparece.


### Como usar o Gerador de links sem se enganar (aprendido em 21/12/2026)
- A Central de afiliados é uma página que se monta sozinha (JavaScript). Logo após abrir, ela pode parecer **em branco** por 4 a 8 segundos
  (`get_page_text` devolve vazio). **Nunca conclua "em branco" antes de esperar**: depois de `navigate`, faça `computer wait` de 5 s,
  tire um `screenshot` (isso também "acorda" a página) e só então leia. Se continuar vazia, espere mais 8 s, recarregue UMA vez e repita.
  Só depois de 3 tentativas com essa espera é que vale registrar "Central fora do ar".
- Fluxo que funciona: abrir `/afiliados/linkbuilder` → clicar na caixa grande "Insira 1 ou mais URLs" → digitar a URL do produto →
  clicar no botão **Gerar** (à direita, embaixo) → no quadro "Copie o link e comece a compartilhá-lo" aparece o link (marque "Link curto").
  Erro "Este produto não cumpre com os requisitos do Programa" = produto sem comissão: descarte e teste o próximo candidato.
- Use a URL limpa do produto (a que termina em `/up/MLBU...` ou `/p/MLB...`), sem parâmetros `#reco_...`.

## REGRA DO DONO (15/12/2026) — substituto ESTÁVEL antes de barato (substitui a regra de 19/11 de "maior comissão")
O objetivo é NÃO trocar todo dia. Escolha o substituto mais estável: MercadoLíder Platinum ou loja oficial; catálogo com várias ofertas;
centenas de vendas e muitas avaliações; nota 4,5 ou mais; Full; estoque folgado; anúncio antigo, sem histórico de pausas. Pode ser outro
produto da MESMA categoria do guia. A taxa de comissão do ML Afiliados só DESEMPATA entre substitutos igualmente estáveis (nunca invente
a taxa; se não aparecer, diga que não foi vista). Registre no campo "conferido" por que o escolhido é estável (vendedor, vendas, nota).
"Mais vendido" é só critério interno: NUNCA escreva isso nos textos do blog.

## Para cada item pendente
1. **Escolha do substituto**, nesta ordem (vale sempre a MELHOR política de venda):
   1. Mesmo produto (mesmo catálogo, outro vendedor) em `busca_mesmo_produto`. Se não houver anúncio ativo bom:
      mesmo tipo de produto e mesma categoria do guia em `busca_mesmo_tipo`.
   2. Anúncio **ativo**, produto **novo**, com estoque.
   3. Vendedor **MercadoLíder** (Platinum › Gold › Líder) ou reputação verde; envio **Full**; **frete grátis**;
      **devolução grátis**; garantia informada.
   4. Nota **4,5 ou mais**, muitas avaliações e vendas.
   5. Preço entre `preco_min` e `preco_max` (se houver). Empate: o de menor preço.
2. **Armadilhas já vistas (obrigatório conferir):**
   - Na LISTA do ML o preço grande pode ser a **parcela**. Confirme o preço **à vista** na página do anúncio.
   - Produto de **catálogo** (`/p/MLB...`): o "Gerar link" devolve sempre o mesmo meli.la do catálogo, que pode cair no
     anúncio PAUSADO antigo. Depois de gerar, **abra o meli.la** e confirme que cai num anúncio **ativo** e que o código
     `ref=`/anúncio de destino **não é o mesmo** do `link_antigo`. Se for o mesmo, escolha **outro produto/catálogo**.
   - Variação de cor: se precisar, abra o anúncio com o parâmetro da cor antes de gerar o link.
3. **Gerar o link de afiliado:** pelo Gerador de links (seção TESTE DE ELEGIBILIDADE acima); se preferir e a barra "Afiliados" aparecer,
   vale também **Compartilhar → Gerar link** (etiqueta r20250720181444). Leia o `https://meli.la/...` do campo por JavaScript.
4. **Conferir o link:** abra o meli.la numa aba, confirme produto, anúncio ativo e preço. Anote a URL final.
5. **Colher os dados do cartão** (da própria página do anúncio): título do anúncio, preço à vista (formato
   `R$ 1.234,56`), URL da **imagem principal** (https, do ML — REGRA 04/12/2026: use a foto GRANDE do produto, a do `og:image` da página, no formato `https://http2.mlstatic.com/D_NQ_NP_2X_<código>-F.webp`; NUNCA a miniatura `D_Q_NP_...-R.webp` (70×70 px) nem a faixa/banner do topo do ML (`D_NQ_...-OO.webp`); abra a imagem e confirme que é o produto e tem 500 px ou mais), nº do anúncio (MLB), vendedor e política de venda.
6. **Textos do guia** (curtos, no mesmo estilo dos outros itens, atrativos para a compra, **sem inventar**: só o que a
   página do anúncio mostra): `nome` (nome curto do produto, como no guia), `selo` (**deixe em BRANCO: "selo": ""** — decisão do dono em 12/11/2026: em anúncio novo o selo fica vazio), `desc` (1 frase), `beneficios` (3 itens), `ideal` (2 a 3 perfis). Sem promessas de saúde nem
   "o melhor" absoluto.

## Saída (obrigatória) — grave `substituicoes_aprovadas.json` nesta pasta, UTF-8, exatamente neste formato
```json
{
  "gerado_em": "AAAA-MM-DD HH:MM",
  "situacao_geral": "ok | parcial | navegador_indisponivel | nada_a_fazer",
  "substituicoes": [
    {
      "item": 32,
      "link_antigo": "https://meli.la/xxxx",
      "nome": "Inalador Mesh Ultrassônico",
      "selo": "Silencioso e portátil",
      "desc": "Frase curta com o que o anúncio mostra.",
      "beneficios": ["...", "...", "..."],
      "ideal": ["...", "..."],
      "link": "https://meli.la/yyyy",
      "titulo_anuncio": "Título exato do anúncio no ML",
      "preco": "R$ 199,90",
      "imagem": "https://http2.mlstatic.com/....webp",
      "anuncio_mlb": "MLB0000000000",
      "url_final": "https://www.mercadolivre.com.br/...",
      "vendedor": "nome do vendedor",
      "politica": "MercadoLíder Gold · Full · frete grátis · devolução grátis · garantia 12 meses",
      "conferido": "meli.la aberto: anúncio ativo, destino diferente do antigo, preço à vista conferido"
    }
  ],
  "nao_substituidos": [
    {"item": 66, "motivo": "nenhum anúncio ativo da categoria dentro da faixa de preço"}
  ]
}
```
Todo item pendente processado deve aparecer em `substituicoes` **ou** em `nao_substituidos`.
Termine com um resumo curto (quantos trocados, quantos não, e por quê).
