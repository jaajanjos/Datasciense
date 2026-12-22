# Listar publicações de produtos fora do ar (Facebook e Instagram do CompreNoLink)

Responda em português. O dono quer excluir as publicações de produtos fora do ar. A exclusão automática foi BLOQUEADA pelo
modo de segurança (22/12/2026), por isso este passo NÃO exclui nada: só localiza, e o dono exclui.

## Regras
- NÃO clique em excluir, arquivar ou mover para lixeira. Só pesquise.
- Liste somente o que for claramente do produto (nome/marca/modelo iguais).
- Nunca digite senha, não faça login, não aceite termos. Nunca abra o gerenciador de anúncios pagos nem crie anúncio.

## Navegador
`mcp__claude-in-chrome__*`; `list_connected_browsers` e escolha o que estiver logado na Meta Business Suite
(https://business.facebook.com/latest/posts/published_posts?asset_id=1513180338537201&business_id=1051216694445769).
Abra aba nova e feche no fim. Se não estiver logado, pare e registre.

## Saída
Leia `redes_pendentes.json`. Para cada produto, procure nas publicadas e nas agendadas, no Facebook e no Instagram.
Grave `redes_para_excluir.txt` com, por produto: rede, tipo (Reel, foto, Story), data e hora, começo do título.
Regrave `redes_pendentes.json` só com os produtos que têm publicação a excluir, com o campo "motivo" (o que achou).
Produto sem publicação sai da fila. Termine com um resumo curto.
