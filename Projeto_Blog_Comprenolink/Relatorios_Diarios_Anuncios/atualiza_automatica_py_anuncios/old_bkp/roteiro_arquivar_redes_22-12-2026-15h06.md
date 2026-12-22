# Excluir publicações de produtos fora do ar (Facebook e Instagram do CompreNoLink)

Responda em português. O dono mandou (22/12/2026): todo produto pausado ou inativo sai do blog, do Facebook e do Instagram.
Em 22/12/2026 o dono escreveu no chat que quer EXCLUIR, não arquivar, e que não vai voltar atrás (exclusão não tem volta).

## Regras
- EXCLUIR a publicação (foto, vídeo, Reel, Story) do produto da lista, no Facebook e no Instagram.
- Publicação AGENDADA do produto: excluir o agendamento.
- Só exclua o que for claramente do produto da lista (nome/marca/modelo iguais). Na dúvida, ou publicação com vários produtos: NÃO exclua, registre o motivo.
- Nunca digite senha, não faça login, não aceite termos. Nunca abra o gerenciador de anúncios pagos nem crie anúncio.

## Navegador
`mcp__claude-in-chrome__*`; `list_connected_browsers` e escolha o que estiver logado na Meta Business Suite
(https://business.facebook.com/latest/posts/published_posts?asset_id=1513180338537201&business_id=1051216694445769).
Abra aba nova e feche no fim. Se não estiver logado, pare e registre.

## Saída
Leia `redes_pendentes.json` (lista com nome, titulo_no_ml, link). Para cada produto, procure nas publicadas e nas agendadas,
no Facebook e no Instagram. No fim, regrave o arquivo somente com os produtos que NÃO ficaram resolvidos, cada um com o campo
"motivo". Produto sem nenhuma publicação conta como resolvido. Se todos resolvidos, grave [].
Termine com um resumo: produto, o que achou no Facebook, o que achou no Instagram, o que excluiu.
