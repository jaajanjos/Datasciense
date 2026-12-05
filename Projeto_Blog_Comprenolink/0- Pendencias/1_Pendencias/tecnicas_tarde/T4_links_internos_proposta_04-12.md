# T4 — Links internos: proposta (adiantada em 04/12, enquanto T1 aguarda acesso)

Fonte: leitura direta das páginas ao vivo em 04/12/2026 (comprenolink.net).

## Achado
A página **Guia de Produtos 2026** (/melhores-produtos-mercado-livre-2026/) tem uma tabela
"Escolha rápida" com 9 categorias, mas nenhuma delas tem link para a página da categoria —
só existe 1 link interno no corpo do texto (para a página de comparação de Fones Bluetooth).
Ou seja, quem lê o Guia não tem um caminho de 1 clique até a categoria completa.

## Proposta: 9 links novos (Guia → página de categoria)
Transformar o nome da categoria, na linha da tabela "Escolha rápida", em link para a página
da categoria (sem preço, sem UTM — é navegação interna, não campanha externa):

| Categoria (texto da tabela) | Link novo (destino) |
|---|---|
| 🎧 Áudio & TV | /audio-e-tv/ |
| 💻 Tecnologia & Informática | /tecnologia-e-informatica/ |
| 💪 Esporte & Fitness | /esporte-e-fitness/ |
| 🏠 Casa & Eletrodomésticos | /casa-e-eletrodomesticos/ |
| 🔧 Ferramentas & Utilidades | /ferramentas-e-utilidades/ |
| 🌸 Beleza & Saúde | /beleza-e-saude/ |
| 🛋️ Casa, Cama & Decoração | /casa-cama-e-decoracao/ |
| 🍼 Bebê & Maternidade | /bebe-e-maternidade/ |
| 👕 Moda Infantil & Juvenil | /moda-infantil-e-juvenil/ |

Antes: nome da categoria em texto simples, sem link.
Depois: nome da categoria como link para a página da categoria (âncora = texto que já existe,
não muda a redação, só adiciona o link).

## Segunda ponta (↔), não incluída nesta proposta
As páginas de categoria (ex.: /tecnologia-e-informatica/) linkam para "Presentes de Natal",
mas não linkam de volta para o Guia. Pode ser um passo futuro (não contado nos "até 10" de
hoje); avisar se o dono quer incluir.

## Como aplicar (passo 5, 10/12, só com "de acordo")
1. Backup da página no WordPress (backups do gerenciar_blog) antes de editar.
2. Editar só a tabela "Escolha rápida" (9 âncoras), sem mudar texto nem preço.
3. Publicar; conferir status 200 e rodar verificar_sem_preco.py.
4. Registrar antes/depois no relatório do dia.

Situação: proposta pronta — falta o "de acordo" do dono para aplicar (ou pode valer o de
acordo total antecipado de 03/12/2026, a critério do dono).
