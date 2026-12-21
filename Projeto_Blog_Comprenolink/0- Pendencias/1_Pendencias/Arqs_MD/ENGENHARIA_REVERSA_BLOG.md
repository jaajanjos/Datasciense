# ENGENHARIA_REVERSA_BLOG.md

Gerado em 21/12/2026 (validado pelo dono: "Aprovado"). Fontes: arquivos em `D:\Projeto_Blog_Comprenolink`, site público (somente leitura) e API pública do WordPress. Nenhum arquivo do projeto foi alterado na análise; o `wp_credenciais.json` real não foi aberto.

## 0. Divergências entre o briefing e a realidade

| Briefing disse | O que encontrei |
|---|---|
| Caixa dupla ML + Amazon | **Não existe hoje.** Só há botão Mercado Livre. "Amazon" no site é nome de produto (Echo Dot, Fire TV). O 2º botão está só previsto em comentário no código (`publicar_categorias.py`, linha 163, "jan/2027"). |
| `CLAUDE.md` e `FILA_TAREFAS.md` | `[NÃO LOCALIZADO]` dentro do projeto. Equivalentes: Plano Geral e `Arqs_MD\COMBINADOS_PERMANENTES.md`. |
| Playwright | Não é usado. A automação é Python + API REST do WordPress. Para ver o Mercado Livre, o robô chama `claude.exe` com a extensão Chrome. |
| Git/GitHub | **Não há repositório Git** no projeto. Versionamento por cópias em `old_bkp` e `backups`, mais o `sync_onedrive.bat`. |
| Python 3.14, VS Code, Windows 11 | Windows 11 confere. Python 3.14 e VS Code `[NÃO VERIFICADO]`. |
| 9 categorias, ~213 produtos | 9 categorias confirmadas (`categorias.json`). Contagem exata de produtos não refeita agora (o último registrado no plano foi o item 212). |

## 1. Árvore e arquitetura

Raiz: `D:\Projeto_Blog_Comprenolink`.

| Pasta / arquivo | Papel |
|---|---|
| `Gestao_Anuncios_Blog\1_PROGRAMAS\Blog_WordPress` | **Núcleo técnico.** `gerenciar_blog.py` (lê, edita, adiciona e remove produtos via API), `publicar_categorias.py`, `gerar_categorias.py`, `atualizar_categorias_auto.py`, `backup_automatico.py`, `painel_blog.py` (painel web local em 127.0.0.1:8842), `verificar_sem_preco.py` |
| `Gestao_Anuncios_Blog\2_DADOS\Blog_WordPress` | **Dados.** `categorias.json` (árvore e campanhas), `paginas_categorias.json` (IDs das páginas), `wp_credenciais.json` (segredo), `backups\` (2.181 arquivos), logs, `dimensoes_imagens.json` |
| `Gestao_Anuncios_Blog\3_DOCUMENTACAO` | LEIA-ME, manuais em PDF, snippets PHP de referência |
| `Gestao_Anuncios_Blog\4_PACOTE_OUTRO_PC` | Cópia dos programas para outro computador (já é uma forma de clonar) |
| `Relatorios_Diarios_Anuncios\` | Rastreio e painel de anúncios. `programas_fontes_python` tem o relatório de acessos e os `.exe`. `atualiza_automatica_py_anuncios` tem o menu de substituição automática de anúncios fora do ar |
| `Programas_Diversos_Py` | Geradores: Plano Geral, leituras do orgânico, mapa de cliques, relatórios |
| `Divulgacao_Blog` | Pacotes diários de divulgação, catálogo do WhatsApp, logo |
| `0- Pendencias` | Plano Geral (PDF/MD/CSV), estudos, histórico de concluídos |
| `main_menu.py` + `0_Arquivos_Bat` | Menu principal (opções 1–7) que dispara todo o resto |
| `old_bkp` (várias pastas) | Regra da casa: nada é apagado, tudo vai para `old_bkp` |

## 2. Fluxo de dados: da curadoria ao card publicado

1. **Fonte:** produto escolhido no Mercado Livre. Link de afiliado `meli.la/xxxx` gerado no Gerador de links da Central de Afiliados do ML (manual, ou assistido pelo robô na substituição de anúncios).
2. **Cadastro:** `painel_blog.py` (web local) busca nome, foto e descrição no ML. Por linha de comando: `gerenciar_blog.py adicionar|editar|remover|substituir`.
3. **Montagem:** `montar_secao()` gera o HTML de cada item: título `<h2 id="item-N">` com link `rel="sponsored nofollow noopener"`, descrição, cartão (foto, título, botão "Compre agora", sem preço) e listas "Benefícios" e "Ideal para".
4. **Consistência:** `normalizar()` e `verificar()` atualizam "Os N Melhores", "reunimos N" e "Atualizado em" e checam numeração, ids duplicados e âncoras quebradas. Se falhar, nada é publicado.
5. **Publicação:** `POST /wp-json/wp/v2/pages/5` com "Senha de aplicativo" do WordPress. Antes, backup em `backups\`. Depois, "aquece" o cache visitando a página como computador e celular.
6. **Páginas derivadas:** `publicar_categorias.py` lê o guia (página 5) e o `categorias.json` e gera páginas de categoria, Black Friday/Natal, tabela "Escolha rápida", lista da Início e menu. A tarefa agendada `atualizar_categorias_auto.py` roda a cada 3 horas e só publica se algo mudou (hash).
7. **Troca de anúncio fora do ar:** menu `6` → `1_verificar` → `2_pendencias` → `3_substituir_com_claude` → `4_aplicar_no_blog` → `5_painel`. Resultado em `historico_substituicoes.csv`.
8. **Medição:** snippet PHP "Rastreador" (Code Snippets) grava visitas e cliques no próprio WordPress; `3_relatorio_acessos_anuncios.py` baixa os dados e gera painel e PDF. Também há Meta Pixel (evento `SaidaML`, só após aceite de cookies) e Google Site Kit.

## 3. Design e conversão (UI/CRO)

| Elemento | Fixo | Dinâmico |
|---|---|---|
| Tema | Futurio (WordPress 7.1.5, AIOSEO, Site Kit) | CSS adicional com classes `cnl-*` |
| Home | Blocos "Você viu nos nossos vídeos", "Escolha por categoria", "Por que confiar", canal do WhatsApp, alertas de Natal | Lista de categorias, botões com UTM (`utm_source=site&utm_medium=home&utm_content=cat_*`) e faixa de campanha, regerados por `publicar_categorias.py` |
| Menu | Início, Guia, Categorias, Sobre, Contato, Privacidade | As 9 categorias (Tecnologia, Áudio e TV, Casa e Eletro, Casa/Cama/Decoração, Bebê, Moda Infantil, Ferramentas, Esporte, Beleza) mais Natal/Black Friday por data |
| Páginas de categoria | Subcategorias e cartões curtos (`cnl-hub-card`) | Só existe se a categoria tiver 3 ou mais produtos (`minimo_para_publicar`) |
| Guia (página 5) | Tabela "Escolha rápida", FAQ, rodapé, seção por item | Os itens (`#item-N`) |
| Cartão de produto | Foto, título, botão "Compre agora". Snippet "Sem preço nos cartões" tira o preço (política do blog) | Foto, título e link por item |
| Caixa de afiliado | **Só Mercado Livre.** Espaço para 2º botão (`cta-group`) já existe no HTML | Amazon: `[NÃO IMPLEMENTADO]` |
| Artigos | Páginas (não posts): 0 posts e 11 artigos de comparação (ex.: `air-fryer-ou-grill-eletrico`, `creatina-goma-ou-po`) | Texto de cada artigo |

Páginas públicas: 29 no total (9 de categoria, mais Natal, Black Friday, Sobre, Contato, Privacidade, Início e Guia).

## 4. Deploy e infraestrutura

| Item | Situação |
|---|---|
| Hospedagem | Hostinger (cabeçalhos `platform: hostinger`, `Server: hcdn`), PHP 8.3.38, LiteSpeed Cache |
| Publicação | Sem FTP nem deploy de arquivos. Tudo é conteúdo WordPress via API REST (páginas e menu). Plugin `hostinger-affiliate-plugin` presente |
| Snippets no WordPress | Plugin Code Snippets: login do painel, sem preço, rastreador (id 5), Meta Pixel |
| Backup do conteúdo | `backup_automatico.py`, tarefa do Windows "Backup automatico blog comprenolink" (a cada 30 min, mantém as 200 cópias mais novas por página). Mais backup antes de cada publicação |
| Backup do projeto | `sync_onedrive.bat`: `robocopy /MIR` para `E:\OneDrive\Projeto_Blog_Comprenolink_Consulta` e `D:\Github_Area\Projeto_Blog_Comprenolink`. Não vi `.git` nesses destinos |
| Backup das conversas | `E:\BKP_INTEGRA_CLAUDE` (registrado no plano) |
| Tarefas agendadas | "Atualizar categorias blog comprenolink" (3 h) e "Backup automatico blog comprenolink" (30 min), ambas Ready |
| Versionamento | Sem Git. Só cópias datadas em `old_bkp` e `backups` |
| DNS, hPanel, certificado, e-mail do domínio | `[NÃO LOCALIZADO - VERIFICAR MANUALMENTE]` |
| Segredos | `wp_credenciais.json` (senha de aplicativo) e chave do rastreador, só neste PC. O `.gitignore` do projeto é o genérico do Visual Studio |

## 5. Checklist de clonagem para novo nicho/domínio

1. Registrar o domínio e contratar a Hostinger com WordPress. DNS manual `[VERIFICAR]`.
2. Instalar o tema Futurio e os plugins: AIOSEO, Site Kit, Fluent Forms, LiteSpeed, Code Snippets e Hostinger Affiliate.
3. Criar as páginas-base: Início, Guia, Sobre, Contato e Política de Privacidade. Anotar os IDs.
4. Criar a "Senha de aplicativo" no WordPress e preencher `wp_credenciais.json`: `site`, `pagina_id` (do guia), `usuario` e `senha_aplicativo`.
5. Parametrizar o código, que hoje tem domínio e IDs fixos (`SITE`, `GUIA`, `PAGINA_INICIO=14`, `MENU=4` em `publicar_categorias.py`). Passar para um arquivo de configuração.
6. Reescrever o `categorias.json`: 9 categorias, subcategorias, palavras de classificação, introduções, `meta_descricao` e tags de campanha.
7. Instalar os snippets: "sem preço", login do painel, rastreador (trocar `RASTREIO_CHAVE` e o `config_rastreio.json`) e Meta Pixel (novo ID).
8. Copiar o CSS `cnl-*` para o CSS adicional. O prefixo `cnl` e o texto de venda (selos, avisos de afiliado) são da marca antiga.
9. Cadastrar os produtos pelo painel (`painel_blog.py`) com links de afiliado novos (nome curto, selo, descrição e benefícios).
10. Rodar `publicar_categorias.py` sem `--publicar`, conferir o plano, e depois com `--publicar`.
11. Ativar as tarefas agendadas: `6_ATIVAR_ATUALIZACAO_AUTOMATICA.bat` e o backup automático.
12. Ajustar política de privacidade, aviso de afiliado e aviso de cookies do Pixel.
13. Ajustar `config_atualiza.json` e `roteiro_substituicao_claude.md` para o novo nicho.
14. Para a caixa dupla, **construir** o 2º botão Amazon em `montar_secao` e `publicar_categorias.py`, só depois da conta de associado aprovada (é novo, não clonagem).
15. Ligar Search Console e Analytics, enviar o sitemap e fazer o teste de publicação e backup.

**Pontos de atenção:** domínio e IDs de página fixos no código, ausência de Git, e DNS/hPanel sem documentação local.
