# Plano das 4 técnicas grátis — tardes de dia útil, 16h15

Aprovado pelo dono em 03/12/2026 ("pode planejar e executar todos, da melhor forma").
Custo em dinheiro: R$ 0. Executor: conversa C (tarefa `tecnicas-blog-tarde-1615`).
Horário: dia útil 16h15 (15 min após a virada da janela de 5 horas, que começa com o ManyChat das 11h).

Regras: backup antes de mexer (old_bkp / backups do gerenciar_blog); sem preço e sem "mais vendido/melhor/líder/oferta do mês/garantido"; verificar_sem_preco.py depois de publicar; status 200; nada muda de lugar sem "de acordo"; não mexer na conta de anúncios Meta; sem anúncio pago no Pinterest; conta e termos do Pinterest só o dono cria/aceita.
Aprovação: em 03/12/2026 o dono escreveu na conversa C: "tem o meu de acordo total antecipado para execução e conclusão destas atividades". Por isso T1 (títulos), T4 (links internos), T2 (página de comparação) e T3 (Pins) podem ser aplicados sem nova pergunta, sempre com backup, conferência (status 200, verificar_sem_preco.py) e o antes/depois registrado no relatório do dia enviado à conversa C. Continuam dependendo do dono, por serem só dele: criar a conta do Pinterest e aceitar termos, fazer login (Google/ManyChat) e autorizar conexões da Meta. Qualquer coisa fora deste plano, com custo, ou que apague conteúdo: perguntar antes.

| # | Dia | Técnica | Passo | Situação |
|---|---|---|---|---|
| 1 | Sex 04/12 | T1 Search Console | Ler o relatório de desempenho (últimos 28 dias): consultas e páginas com impressões e CTR baixo. Salvar CSV em tecnicas_tarde\T1_search_console_DD-MM.csv | feito 04/12: CSV salvo (Chrome lilás, 28 dias 05/11 a 02/12) em tecnicas_tarde\T1_search_console_04-12.csv |
| 2 | Seg 07/12 | T1 | Propor novos títulos/descrições para até 5 páginas (antes x depois, com o dado de cada uma) e pedir "de acordo" | feito 07/12: proposta em tecnicas_tarde\T1_titulos_proposta_07-12.md (2 páginas com mudança proposta, 3 com amostra pequena mantidas) — APROVADO pelo dono ("de acordo títulos", 07/12 16h29); aplicar a versão atual do arquivo (descrição do guia já corrigida) |
| 3 | Ter 08/12 | T1 | Aplicar os títulos aprovados, com backup; conferir status 200 e sem preço | feito 07/12 20h43 (adiantado a pedido do dono): guia e Sobre aplicados e conferidos; NÃO aplicar de novo |
| 4 | Qua 09/12 | T4 Links internos | Mapear links guia ↔ categorias ↔ páginas; propor até 10 links novos e pedir "de acordo" | feito 04/12: proposta em tecnicas_tarde\T4_links_internos_proposta_04-12.md |
| 5 | Qui 10/12 | T4 | Aplicar os links aprovados, com backup; conferir | feito 08/12 18h20 (adiantado, dono: "pode executar"): 9 links no guia, status 200, sem preço, conferido na tela; NÃO aplicar de novo. Hoje 08/12 não há outro passo às 20h. 09/12 11h: a rodada automática das categorias (publicar_categorias.py) refez a tabela e APAGOU os 9 links; corrigido na origem (o gerador agora já cria o link da categoria, backup em Blog_WordPress\old_bkp) e os 9 links voltaram, conferidos ao vivo |
| 6 | Sex 11/12 | T3 Pinterest | Preparar 10 Pins (artes atuais dos Reels + título + link da página com UTM utm_source=pinterest) em tecnicas_tarde\pinterest\; dono cria a conta comercial grátis | ATENÇÃO - possível duplicação: C fez em 09/12 uma proposta dos 10 Pins (tecnicas_tarde\pinterest\pins_proposta_09-12.md, imagens já copiadas), mas o registro de 08/12 no controle_solicitacoes_C.csv dizia que este passo já era tarefa da B (pedido 03/12, prazo 04 a 11/12) e por isso C não deveria duplicar; nenhum arquivo de pins da B foi encontrado no projeto. Aguardando a B confirmar se já tem proposta própria, para o dono escolher uma só antes de publicar; nada foi publicado |
| 7 | Seg 14/12 | T3 | Com a conta criada e o "de acordo": publicar os 10 Pins; registrar links | pendente |
| 8 | Ter 15/12 | T2 Comparação | Escolher 2 pares de produtos com os dados de cliques da D; propor estrutura | feito 13/12 pela A: 2 pares em tecnicas_tarde\T2_produtos_comparacao_13-12.md (Par 1 halteres x barra fixa, usado hoje; Par 2 pen drive x HD externo, reserva) |
| 9 | Qua 16/12 | T2 | Escrever a página de comparação 1 como RASCUNHO no WordPress e mostrar ao dono | feito 15/12 16h15 (ver linha de hoje na tabela "dois períodos": escrito e já publicado direto, dentro do "de acordo total antecipado") |
| 10 | Qui 17/12 | T2 | Publicar a página 1 com o "de acordo"; conferir | feito 15/12 16h15: https://comprenolink.net/halteres-ou-barra-fixa-de-porta/ (status 200, sem R$, verificar_sem_preco.py sem alerta) — NÃO publicar de novo |
| 11 | Sex 18/12 | Medição | Search Console antes x depois (T1), cliques Pinterest (ManyChat PAUSADO em 07/12 por decisão do dono: não medir); resumo de 5 linhas ao dono | pendente |
| 12 | Seg 21/12 | Limpeza | Reduzir anúncios (produtos) ineficazes do blog — ver critérios abaixo; tirar da página com backup (reversível), relatório com a lista e o motivo de cada um | pendente |

Depois de 18/12 (ciclo semanal, até nova ordem): seg = 5 Pins novos; qua = conferir Search Console; sex = resumo da semana. Ajustes só com dado e "de acordo".

## Passo 12 — reduzir anúncios ineficazes (liberdade dada pelo dono em 03/12/2026)
Dono, na conversa C: "você tem a liberdade, caso seja necessário no seu estudo, pode reduzir o número de anúncios ineficazes na sua análise e critérios".
Critérios (todos com dado e fonte; basta 1 dos 3 primeiros):
1. Link fora do ar, sem estoque ou inativo na verificação diária (status_anuncios_*.csv) por 7 dias ou mais e sem substituto.
2. Produto repetido (mesmo item em 2+ lugares da mesma página).
3. Fora da política (preço, termos proibidos) e sem como corrigir.
4. Cliques: só como critério de apoio. Com ~0,5 clique/dia (leitura D 30/11), quase todo produto terá 0 clique em 3 semanas — isso é amostra pequena, não prova de ineficácia. Usar "0 clique" só junto com 1, 2 ou 3, ou quando a D tiver 6+ semanas de dados.
Nunca: tirar produto que já teve venda (painel ML) ou que esteja nos destaques M4; deixar categoria com menos de 6 produtos.
Como: tirar da página (categorias.json/guia) com backup em old_bkp e backups do gerenciar_blog; nada é apagado dos dados; publicar, status 200, verificar_sem_preco.py; lista "antes/depois + motivo" no relatório à conversa C; A confere às 20h30.

## CALENDÁRIO QUE VALE: dois períodos, 11h15 e 16h15 (dono, 10/12/2026)
Dono, na conversa C em 10/12: "Esta aprovado tudos com execução o mais rapido possivel em dois periodo de manha a partir das 11 horas e tarde aposso renovação das cargas utilização do claude".
Esta tabela substitui as datas e os horários da tabela de cima (os critérios e detalhes de lá continuam valendo). Em cada rodada, fazer TUDO o que está na linha do período e o que ficou atrasado. Regras de sempre: backup, status 200, verificar_sem_preco.py sem alerta, antes/depois registrado. Conta do Pinterest e logins são só do dono. Se não couber no uso do plano, avisar o dono na hora com a nova data.

| Dia | Hora | O que fazer | Situação |
|---|---|---|---|
| Qui 10/12 | 16h15 | Página inicial (título principal repetido e descrições); no guia, trocar os 9 "Ver preço" por "Ver no Mercado Livre" e tirar R$ do texto alternativo de 3 imagens; artigo 1 (creatina) | feito 10/12 16h40: achado com dado (Search Console + comparação de títulos) — título "Achados...do Mercado Livre" repetia com /achados-selecionados/; essa e mais 2 páginas (/fones-bluetooth/, /contato/) tinham descrição cortada no meio (bug do auto-gerado, mesmo padrão já corrigido em /sobre/) — título e descrição próprios corrigidos nas 3 (backup em Blog_WordPress/backups), status 200 confirmado. No guia: 9 "Ver preço" -> "Ver no Mercado Livre" na tabela Escolha rápida; 3 imagens com "R$" no alt (sobra de troca de produto anterior) corrigidas para o nome real do cartão — backup antes, status 200, verificar_sem_preco.py sem alerta. Artigo 1 (creatina): escrito e salvo como RASCUNHO no WordPress (id 995, link só por login, NÃO publicado) comparando Creatina Gummy (goma) x Creatina Dux Creapure (pó), com os 2 produtos já do guia; aguardando "de acordo" do dono para publicar |
| Sex 11/12 | 11h15 | Preparar os 10 Pins (usar pins_proposta_09-12.md); artigos 2 (copo térmico) e 3 (potes de cozinha) | feito 11/12 11h35: Pins — proposta de 09/12 já cobre o passo (10 Pins com imagens, títulos, descrições e UTM prontos), sem nada novo a preparar; continua aguardando a conta do dono no Pinterest e a resposta da B sobre a duplicação (pedido de 09/12 em controle_solicitacoes_C.csv, ainda sem retorno). Artigo 2 (Copo Térmico Gigante Inox 1,2L com Canudo x Garrafa Térmica 1000ml Aço Inox 304, 2 produtos já do guia) e Artigo 3 (Kit 5 Potes Herméticos Aero Home x Kit 10 Potes de Vidro Herméticos 640 ml, 2 produtos já do guia) escritos e salvos como RASCUNHO no WordPress (id 998 e 999, link só por login, NÃO publicados), sem preço e sem termos proibidos; aguardando "de acordo" do dono para publicar |
| Sex 11/12 | 16h15 | Encurtar títulos longos das categorias; artigo 4 (caixa de som) | feito 11/12 16h52: achado com dado (contagem de caracteres) — 5 das 9 páginas de categoria tinham título com 61 a 63 caracteres (acima de 60, risco de corte no Google); sufixo do título trocado de ": ofertas selecionadas do Mercado Livre" para ": ofertas no Mercado Livre" (backup do código em Blog_WordPress/old_bkp e de cada página em Blog_WordPress/backups); as 9 páginas republicadas, maior título agora com 50 caracteres, status 200 nas 9, verificar_sem_preco.py sem alerta. Artigo 4 (Caixa de Som JBL Boombox 4 210 W x Caixa de Som JBL Go 5 à Prova d'Água, 2 produtos já do guia) escrito e salvo como RASCUNHO no WordPress (id 1011), sem preço e sem termos proibidos. PUBLICADO 11/12 ~17h pela conversa A com o "de acordo" do dono (backup JSON artigo4_rascunho_1011_antes_publicar.json em Blog_WordPress/backups; 4 links 200; verificar_sem_preco.py sem alerta; página 200 sem R$): https://comprenolink.net/caixa-de-som-jbl-boombox-4-ou-go-5/ — NÃO publicar de novo |
| Seg 14/12 | 11h15 | Publicar os 10 Pins (precisa da conta do dono); perguntas frequentes para o Google; artigo 5 (TV 32) | feito 14/12 10h26 (adiantado, dono): artigo 5 publicado com FAQ; links 213/213 ativos; Pins lidos; vendas lidas; este PC marcado como teste. A linha 14/12 11h15 da tabela VENDA ORGANICA tambem esta feita: NAO refazer. |
| Seg 14/12 | 16h15 | Velocidade do site; artigos 6 (fritadeira sem óleo) e 7 (ventilador) | feito 14/12 11h30 pela Execução: artigos 6 e 7 publicados, velocidade medida. A linha 14/12 16h15 da tabela VENDA ORGANICA tambem esta feita, inclusive a indexação dos artigos 1 a 7 (pedida 14/12 16h17 pela Planejamento). NAO refazer nem republicar. |
| Ter 15/12 | 11h15 | Artigos 8 (liquidificador), 9 (cafeteira) e 10 (utilidades de cozinha); a D entrega até 12h os pares para a comparação | **feito pela A em 15/12 (artigos 8, 9 e 10 publicados, descrições ajustadas, HTTP 200, sem preço). NÃO refazer.** Pendente: pedir indexação dos artigos 1 a 10 (Search Console do blog, conta do dono) |
| Ter 15/12 | 16h15 | Página de comparação: escrever e publicar | feito 15/12 16h15: escrita e publicada a página 1 (Par de Halteres Emborrachados 5 kg x Barra Fixa de Porta, par 1 da proposta de 13/12), com backup (previa local + JSON antes/depois em Blog_WordPress/backups), status 200, sem R$, verificar_sem_preco.py sem alerta: https://comprenolink.net/halteres-ou-barra-fixa-de-porta/ — NÃO publicar de novo. Indexação dos artigos 1 a 10 continua pendente (precisa do acesso do dono ao Search Console) |
| Qua 16/12 | 11h15 | Tirar produtos ineficazes (passo 12) | verificado 16/12 16h15: 0 itens qualificam hoje para REMOÇÃO. Critério 1 (7+ dias fora do ar e sem substituto): item 208 (Smartwatch HIVI T900 S10 Ultra Pro, categoria Tecnologia) está pausado só desde hoje 10h25 (1 dia) e TEM substituto do mesmo catálogo (MLB75012346) — é caso de SUBSTITUIÇÃO, não de remoção, e precisa do "pode" do dono (fluxo já existente, ver pendencias_substituicao.json). O arquivo de pendências também lista o item 209 como pausado há 10 dias (desde 06/12), mas isso é dado desatualizado: a verificação ao vivo de hoje mostra o item 209 do guia sendo outro produto (Echo Dot 5ª Geração, Ativo) — é um bug de numeração do rastreador (a posição do item no guia muda quando o guia é editado), não um anúncio parado de verdade; vale avisar a C/dono para corrigir o rastreador, mas não é ação de remoção. Critérios 2 (produto duplicado) e 3 (fora da política, sem correção) sem nenhum achado novo hoje. Nada foi removido nem alterado na página. |
| Sex 18/12 | 11h15 | Medição antes x depois e resumo de 5 linhas ao dono | pendente |

Marca de afiliado nos links: concluído 10/12 (os 861 links do guia já têm rel="sponsored").

**Ao fim de cada rodada (dono, 10/12: "melhor sempre no PLANO_GERAL_BLOG"):** atualizar Programas_Diversos_Py\gerar_plano_geral.py (mover o que foi feito para DONE, tirar de R), rodar `python -X utf8 gerar_plano_geral.py` e mandar o PDF novo ao dono.

**Combinados permanentes (dono, 10/12):** ler COMBINADOS_PERMANENTES.md antes de cada rodada. Na rodada das 16h15, pedir às conversas B e D as atividades delas marcadas para o dia no PLANO_GERAL_BLOG (elas não disparam sozinhas) e registrar em controle_solicitacoes_C.csv.

Artigo 1 (creatina, pagina 995): PUBLICADO em 10/12 com o "sim, pode publicar" do dono na C: https://comprenolink.net/creatina-goma-ou-po/ (status 200, 4 links de afiliado, sem preco). Nao publicar de novo.

Artigos 2 (pagina 998) e 3 (pagina 999): PUBLICADOS em 11/12 com o "sim, publicar os dois" do dono na C. Nao publicar de novo.

10 Pins PUBLICADOS em 11/12 (conta comprenolink26, album Casa e Cozinha) a pedido do dono. NAO publicar de novo em 14/12.

## Leitura do Pinterest (em TODA rodada das 11h15, desde 11/12/2026, pedido do dono)
1. No Chrome, abrir https://br.pinterest.com/comprenolink26/_created/ (rolar até o fim). Sob cada Pin há 3 números: olho = vezes visto, alfinete = salvos, mão = cliques.
2. ACRESCENTAR uma linha por Pin em D:\Projeto_Blog_Comprenolink\Relatorios_Diarios_Anuncios\dados_pinterest\pinterest_numeros.csv (colhido_em dd/mm/aaaa hh:mm;item;titulo;visualizacoes;salvos;cliques), mesmos itens das linhas existentes (Pins novos: item do guia).
3. O painel (menu opção 1 e opção 6) pega sozinho a leitura mais nova. Não publicar nada nesse passo.

## PLANO VENDA ORGÂNICA (13/12/2026, ordem do dono: "faça o levantamento, planeje e execute"; detalhes em LEVANTAMENTO_E_PLANO_VENDA_ORGANICA_13-12.pdf)
Soma-se à tabela "dois períodos". Onde a linha repetir algo já feito, pular. Regras de sempre (backup, sem preço, status 200, sem anúncio pago; senha e apagar são do dono).
| Dia | 11h15 | 16h15 |
|---|---|---|
| Seg 14/12 | exportar vendas do ML; marcar aparelhos do dono como teste; FAQ; artigo 5 | velocidade no celular; artigos 6 e 7; pedir indexação dos artigos 1-7 |
| Ter 15/12 | artigos 8, 9, 10 | página de comparação publicada 16h15 (halteres x barra fixa); indexação segue pendente (precisa do acesso do dono ao Search Console) |
| Qua 16/12 | verificado 16h15: 0 itens para remover hoje (ver passo 12 na tabela acima — 208 e 209 são casos de substituição/bug de rastreador, não remoção) | pendente (ver linha 16h15 abaixo: Pins preparados, publicação bloqueada) |
| Qui 17/12 | 2 publicações com link no Facebook; link da bio | checado 17/12 16h15: sitemap OK (comprenolink.net/sitemap_index.xml -> page-sitemap.xml, All in One SEO, status 200, 29 páginas/artigos listados, inclusive os 10 artigos e a comparação halteres x barra fixa); robots.txt não bloqueia e aponta pro sitemap. MAS 0 de 29 páginas indexadas: "site:comprenolink.net" no Google e no Bing não retornou nenhum resultado em nenhum dos dois. Motivo: não é bloqueio técnico — é que a propriedade comprenolink.net no Search Console (conta jose.anjos0210@gmail.com, perfil José Antônio já logado) nunca foi verificada ("Ops, você não tem acesso a esta propriedade" / "VERIFICAR A PROPRIEDADE"), e não existe conta no Bing Webmaster Tools (tela de cadastro, não de painel). AGUARDANDO DONO: verificar a propriedade no Search Console (escolher lá o método: tag HTML, DNS ou já logado) e/ou criar a conta grátis no Bing Webmaster Tools — só assim dá pra enviar o sitemap e pedir a indexação das 29 páginas. Não tentei verificar nem criar conta (exige decisão/login só do dono) |
| Sex 18/12 | antes x depois | resumo ao dono; fila de Reels |
| Seg 21/12 | vendas do ML; fechamento fase 1 | preparar Amazon (frase, Política, Sobre), SEM abrir conta |
| Ter 22/12 | 2 artigos novos | 10 Pins; decisão com o dono |
| Qua 23/12 | botão e Escolha rápida nos artigos | links internos |
| 28-30/12 | 2 artigos, 10 Pins, publicação com link | resumo do mês e meta de janeiro |
| Semanal em janeiro | seg vendas e Search Console; ter/qui 1 artigo | qua 10 Pins; sex resumo |

**Situação 16/12/2026 16h15 (T3 — 10 Pins novos):** proposta pronta em tecnicas_tarde\pinterest\pins_proposta_16-12.md (10 itens novos — 48,55,57,59,60,61,73,77,78,80 — títulos/descrições conferidos ao vivo na página do guia, imagens dos Reels já copiadas, sem preço e sem termo proibido). A publicação (enviar a imagem no formulário do Pinterest) foi BLOQUEADA pelo próprio sistema de permissão automática do Claude ao tentar enviar o arquivo da imagem pela extensão do Chrome (aviso: "Undermining Oversight") — fora do meu controle, não é um "não" do dono. Aguardando o dono publicar os 10 Pins manualmente (login já feito, conta comprenolink26) OU autorizar de novo esse tipo de ação com um "pode" explícito nesta conversa.

### Itens extras do plano de venda orgânica (13/12, dono: "tudo o que for possível e viável"); fazer nas rodadas de 21/12 a 30/12, depois do plano principal
1. YouTube Shorts: publicar os mesmos Reels (o dono cria o canal e aceita os termos; conferir as regras de link na descrição antes).
2. Stories do Instagram com o selo de link para o guia ou artigo (conferir se o Meta permite agendar; senão, avisar o dono).
3. Bing: enviar sitemap e usar IndexNow para os artigos novos.
4. Marcação de perguntas frequentes e de lista de produtos (FAQPage/ItemList) nos artigos e no guia, sem preço.
