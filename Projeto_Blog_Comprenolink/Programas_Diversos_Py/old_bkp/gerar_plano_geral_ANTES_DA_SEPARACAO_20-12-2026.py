import sys, datetime, os, glob, shutil
PASTA=r'D:/Projeto_Blog_Comprenolink/0- Pendencias/1_Pendencias'
# USO: python -X utf8 gerar_plano_geral.py  (edite DONE, R e MINE abaixo; so ha 1 versao na pasta, as antigas vao para old_bkp)
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
out=os.path.join(PASTA,'PLANO_GERAL_BLOG_%s.pdf'%datetime.datetime.now().strftime('%d_%m_%Y_%Hh%M'))
ss=getSampleStyleSheet()
H=ParagraphStyle('H',parent=ss['Title'],fontSize=17,textColor=colors.HexColor('#1F3A5F'))
H2=ParagraphStyle('H2',parent=ss['Heading2'],fontSize=12,textColor=colors.HexColor('#1F3A5F'),spaceBefore=8)
B=ParagraphStyle('B',parent=ss['BodyText'],fontSize=8.6,leading=11)
C=ParagraphStyle('C',parent=B,fontSize=8,leading=10)
doc=SimpleDocTemplate(out,pagesize=landscape(A4),leftMargin=28,rightMargin=28,topMargin=26,bottomMargin=26)
S=[]
S.append(Paragraph('PLANO GERAL DO BLOG COMPRENOLINK - visão de todas as conversas',H))
S.append(Paragraph('Atualizado em %s (conversa BLOG - Planejamento e mentoria técnica). <b>Para que serve:</b> você ver, num lugar só, o que vai ser feito, em que dia, a que hora e por quem.'%datetime.datetime.now().strftime('%d/%m/%Y %H:%M'),B))
S.append(Paragraph('Combinados do dono: em 10/12 aprovou todas as melhorias, o mais rápido possível, em dois períodos por dia útil: <b>11h15</b> e <b>16h15</b> (depois que o limite de uso do Claude renova). Anúncio pago nunca mais; blog sem preço e sem "mais vendido/melhor/líder"; cópia de segurança antes de mexer.',B))
S.append(Paragraph('Quem é quem: <b>Planejamento</b> (C) planeja e registra | <b>Execução</b> (A) executa tudo, inclusive o que era de Instagram e Gráficos (apagadas em 13/12; na tabela abaixo, as letras B e D são do histórico) | <b>Tarefa automática</b> roda sozinha com o aplicativo aberto | <b>Automático (Meta)</b> publica mesmo com o computador desligado.',B))
S.append(Paragraph('Pastas (dono, 13/12): o Plano Geral é o único PDF de planejamento, na pasta 0- Pendencias\\1_Pendencias (só o último; anteriores em old_bkp). Arquivos .md em <b>Arqs_MD</b> e arquivos .csv em <b>Arqs_CSV</b>.',B))
S.append(Paragraph('Situação em 13/12: 213 anúncios ativos; Reels agendados até 10/01; ManyChat pausado; teste do orgânico aprovado de 04/01 a 31/03/2027, prorrogável; sem anúncio pago. Senha, termos, conta nova, apagar e gasto são só seus.',B))
res=[['Área','Feito hoje (16/12)','Resultado'],
['Anúncios do guia','Item 208 trocado e verificação completa','212 de 212 ativos; nenhum para substituir'],
['Reels','73 legendas nos agendados e 10 nos já publicados; Reel do smartwatch agendado para 01/01 20h','Os 2 de hoje saíram (13h30 e 20h). Ficou 1 Reel do Facebook sem legenda (12/12, produto que saiu do guia)'],
['Google','Sitemap e páginas fora do índice conferidos; indexação do artigo JBL pedida','29 páginas no ar; o artigo JBL já está no Google'],
['Pinterest','E-mail confirmado, teste de 1 Pin e 10 artes ajustadas','Link do blog segue BLOQUEADO; nenhum Pin publicado. Testar em 18/12; decidir em 22/12'],
['Arquivos','Caminho da pasta de divulgação e cópia para o OneDrive','Ajustados'],
['Backup','Backup das conversas rodado pelo dono (21h48)','OK: 144 conversas, 2489 arquivos, salvas e conferidas'],
['Falta','Resposta do Pinterest','Pendente']]
S.append(Paragraph('RESUMO DOS RESULTADOS - quarta 16/12/2026',H2))
trs=Table([[Paragraph(c,C) for c in l] for l in res],colWidths=[100,310,302],repeatRows=1)
trs.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#E3EAF2')),('GRID',(0,0),(-1,-1),0.4,colors.HexColor('#9AA5B1')),('VALIGN',(0,0),(-1,-1),'TOP')]))
S.append(trs)
S.append(Paragraph('SUAS ATIVIDADES (José) - sozinho ou junto com outras conversas',H2))
MINE=[
('Qui 10/12','Aprovar todas as melhorias e os horários','Junto com o Planejamento','Concluído'),
('Sex 11/12','Conta comercial grátis do Pinterest criada (comprenolink26)','Junto com o Planejamento','Concluído'),
('Ter 15/12 11h00','Abrir no celular o link de teste do blog','Sozinho','Concluído'),
('Seg 21/12 11h15','Criar o canal do YouTube e aceitar os termos','Junto com a Execução','Pendente'),
('Ter 22/12 16h15','PINTEREST (nao esquecer): se o link continuar bloqueado, decidir juntos se insiste com o suporte ou deixa o Pinterest de lado','Dono + Planejamento','DECIDIR'),
('Ter 22/12 20h00','Decidir sobre os destaques','Junto com o Planejamento','Pendente'),
('Qui 01/04/2027 11h15','Analisar o teste e decidir: abrir a Amazon, prorrogar ou não','Junto com o Planejamento','Pendente'),
]
mr=[['Dia','Sua atividade','Com quem','Situação']]+[[Paragraph('<b>%s</b>'%a,C),Paragraph(b,C),Paragraph(c,C),Paragraph('<b>%s</b>'%d,C)] for a,b,c,d in MINE]
tm=Table(mr,colWidths=[80,330,150,70])
ms=[('BACKGROUND',(0,0),(-1,0),colors.HexColor('#1F3A5F')),('TEXTCOLOR',(0,0),(-1,0),colors.white),('GRID',(0,0),(-1,-1),0.4,colors.HexColor('#9AA5B1')),('VALIGN',(0,0),(-1,-1),'TOP')]
for i,m in enumerate(MINE,1): ms.append(('BACKGROUND',(0,i),(-1,i),colors.HexColor('#C8E6C9') if m[3]=='Concluído' else colors.HexColor('#FFF3B0')))
tm.setStyle(TableStyle(ms)); S.append(tm)
S.append(Paragraph('Calendário por dia  (<font backColor="#C8E6C9">&nbsp;verde = concluído&nbsp;</font>  <font backColor="#FFF3B0">&nbsp;amarelo = pendente&nbsp;</font>)',H2))
rows=[['Dia','O que acontece','Quem','Você','Situação']]
GREEN=colors.HexColor('#C8E6C9'); YEL=colors.HexColor('#FFF3B0')
styles=[]
import re as _re
def _quando(x):
    # ordena as concluídas por dia e hora; todas ficam no plano, em verde (dono, 14/12)
    d=_re.search(r'(\d\d)/(\d\d)',x[0]); h=_re.search(r'(\d{1,2})h(\d\d)?',x[0])
    return (int(d.group(2))<9, int(d.group(2)), int(d.group(1)), int(h.group(1)) if h else 0, int(h.group(2) or 0) if h else 0)

DONE=[
('Sex 27/11','Anúncio pausado e conferido como Desativado | 12 Reels do lote 1 agendados | link da bio com etiqueta de rastreio trocado | 5 Reels sincronizados para a Página do Facebook','C, B, A','Trocou o link da bio e escolheu os 5 Reels do Facebook - com B e A'),
('Sáb 28/11','Fechamento do custo dos anúncios pagos: R$ 105,04, 369 visitas, 14 saídas ao ML, 0 venda; PDF gerado','D (T)','-'),
('Dom 29/11','Linha de confiança publicada no blog | Reels de 13h30 e 20h publicados com legenda | 4 posts "Comente BLACK" apagados e foto da JBL cancelada | legendas gravadas nos Reels agendados | 8 Reels antigos "Comente NATAL" eliminados | 48 Reels agendados até 24/12 | lote de 25-26/12 gerado','T, B, C','Autorizou as exclusões e legendas - com B'),
('Seg 30/11','Reels das 13h30 e 20h publicados com legenda | 4 Reels de 25-26/12 agendados (cobertura sem buraco de 29/11 a 26/12) | Black Friday trocada por Natal no blog e conferida (status 200, sem Black Friday) | leitura 1 do rastreador: 63 visitas e 8 cliques em 7 dias sem anúncio (queda de 17), PDF entregue | relatório geral e 1ª revisão da meta','B, T, D, C','Ler o relatório geral - com C'),
('Ter 01/12','Reels das 13h30 (Headset Gamer) e 20h (Monitor AOC) publicados com legenda | M1+M3+M7 publicadas nas 9 categorias: botão único "Ver no Mercado Livre", imagens com tamanho definido; conferido: status 200, sem preço na tela, 27 e 30 botões em Tecnologia e Áudio e TV','T, B, C','Passar as comissões do painel ML (até qua 02/12) - com C'),
('Qua 02/12','Reels das 13h30 (Carregador Turbo 30W) e 20h (Mop Giratório) publicados com legenda | M2 "Links verificados em 02/12/2026" nas 9 categorias e no guia, conferido por A | 3 ajustes aprovados: botões do guia "Ver no Mercado Livre", 8 imagens do guia com tamanho, texto do topo de Natal e Black Friday corrigido por C; status 200, sem preço, verificar_sem_preco OK | Reel antigo do JBL (saiu 19h30 de fila antiga) teve a legenda corrigida para o padrão, sem apagar; fila antiga conferida e vazia','T, A, B, C','Aprovou os 3 ajustes, a publicação por C e a edição do JBL - com B'),
('Qui 03/12','Reel 13h30 (Mouse Logitech Pebble 2 M350s) publicado 13h31 com legenda OK | Reel 20h (Copo Térmico Gigante Inox 1,2L com Canudo) publicado 20h01 com legenda OK | M4 (piloto Destaques em Áudio e TV) publicado com o "de acordo" do dono, conferido (status 200, sem preço, clique de teste OK) | leitura parcial do rastreador (D, pedida direto pela C às 21h20, pois o aviso automático das 20h35 ficou presa): marco zero com só 5 dias de orgânico - últimos 7 dias 40 visitas e 4 cliques ao ML (eram 9 nos 7 dias anteriores); desde 29/11, 17 visitas e 2 cliques (0,4/dia, vs. 2,0/dia na linha de base) | Biziva: teste parado, assunto cancelado pelo dono em 03/12, tarefas desligadas | ManyChat grátis agendado para sex 04/12 11h; 4 técnicas grátis do blog (Search Console, links internos, Pinterest, comparação) aprovadas, dia útil 16h15 a partir de 04/12','T, B, D, C','Deu "execute" para publicar o M4; mandou rodar o backup (concluído: 101 conversas, 475,9 MB)'),
('Sex 04/12','11h ManyChat grátis: automação nova "Auto-DM de links dos comentários" LIGADA no Reel da JBL Boombox 4 (BLOG, LINK, QUERO), legenda do Reel com "Comente BLOG"; a antiga foi parada, não apagada; teste na seg 07/12 | Imagens dos anúncios: 49 fotos pequenas ou erradas trocadas por fotos grandes no guia e anúncio 199 (Árvore de Natal pausada) substituído por outro com link novo, validado | 16h15 T1 Search Console (28 dias): 1 clique, 36 aparições, CTR 2,8%, posição 15,9; o guia apareceu 26 vezes e teve 0 clique | 20h rascunho "quem somos" pronto (aguarda o dono até 07/12) | M4: o bloco Destaques de Áudio e TV tinha sumido às 12h14 (a atualização automática das categorias reconstruiu a página); C recolocou às 21h31 e ajustou o programa para não sumir mais (status 200, sem preço) | B: Reels de 13h30 (Cozedor de Ovos) e 20h (Kit 5 Potes) publicados com legenda OK; nenhum Comente antigo nos 12 publicados e 40 agendados','C, B','Abriu o Chrome lilás, renovou a permissão do Instagram e adiou o teste do ManyChat para seg 07/12'),
('Seg 07/12','Bloco "quem somos" nas 9 categorias | títulos novos do guia e da página Sobre | bloco "Você viu nos nossos vídeos" no início | Reels agendados trocados pelo modelo novo','C, B','Aprovou o texto e as trocas'),
('Ter 08/12','9 links internos acrescentados no guia','C','Deu "pode executar"'),
('Qua 09/12','Links internos recolocados e gerador corrigido para não apagá-los | conferência no ML Afiliados (02/11 a 08/12): 94 cliques, 1 comprador, 3 pedidos, R$ 27,58 estimados','C','-'),
('Qui 10/12','Anúncios fora do ar trocados (213 ativos) | "Comente BLACK" retirado de 25 publicações | painel com Quadro do Dia e só o último relatório de cada tipo | links do guia conferidos: todos marcados como afiliado','C','Pediu e aprovou'),
('Qui 10/12 16h15','Página inicial e 2 páginas com título e descrição corrigidos | 9 botões "Ver preço" trocados e R$ retirado de 3 imagens | artigo 1 (creatina) PUBLICADO: comprenolink.net/creatina-goma-ou-po/','C','Aprovou o artigo'),
('Qui 10/12 20h30','Links internos do guia conferidos: 9 de 9 abrindo','C','-'),
('Sex 11/12 11h15','Artigos 2 (copo térmico) e 3 (potes de cozinha) PUBLICADOS | os 10 Pins já estão prontos','C','Aprovou os artigos'),
('Sex 11/12 11h36','3 Reels publicados na Página do Facebook: Espelho, Cobertor e Cobre-Leito','C','Mandou executar'),
('Sex 11/12','10 Pins PUBLICADOS no Pinterest (adiantado de 14/12), álbum Casa e Cozinha','C','Criou a conta e mandou publicar'),
('Sex 11/12','Pinterest incluído no painel (1ª página): visitas por dia e resultado de cada Pin','C','Pediu'),
('Sex 11/12 16h15','5 de 9 títulos de categoria encurtados (61-63 para até 50 caracteres, sufixo mais curto) | artigo 4 (Caixa de Som JBL Boombox 4 x Go 5) salvo como RASCUNHO (id 1011), aguardando "de acordo" para publicar','C','Aprovar o artigo 4'),
('Sex 11/12 16h53','Mapa de cliques por produto desde 29/11: 18 cliques ao ML em 14 produtos; mais clicados: Escolha rápida (3), Comparativo da creatina (2), Halteres 5 kg (2); creatina/esporte é o grupo mais clicado','D','Nenhuma'),
('Sex 11/12 17h','Artigo 4 (caixa de som JBL Boombox 4 ou Go 5) PUBLICADO: comprenolink.net/caixa-de-som-jbl-boombox-4-ou-go-5/ (4 links 200, sem preço)','A','Nenhuma'),
('Sex 11/12 17h10','Reels das 20h agendados: sex 11/12 (Árvore de Natal 180 cm) e seg 14/12 (Pisca LED 100 lâmpadas), modelo azul, sem preço | fila: 31 Reels, todos os dias de 11 a 26/12 com 13h30 e 20h | kit social em rascunho (roteiro de Reels + 12 Pins novos), sem publicar','B','Rever o kit qua 16/12'),
('Dom 13/12 12h58','Item 166 do guia (fora do ar) trocado por Kit 8 Peças Juvenil Menina | 213 de 213 anúncios ativos | redes: item não aparecia no Instagram, Facebook nem Pinterest','Execução','-'),
('Dom 13/12 15h07','Projeto passa a ter só 2 conversas: C planeja, A executa. A assumiu as passagens de Instagram (B) e Gráficos (D); as duas podem ser apagadas pelo dono','Execução','-'),
('Dom 13/12 15h13','Conversas de Instagram e Gráficos apagadas pelo dono após a passagem; cópia permanente em BACKUPS\\FREEZE','Planejamento','-'),
('Dom 13/12 15h20','Reel Forma de Bolo publicado no Instagram e Facebook | rascunhos dos artigos 5 a 10 prontos | produtos da comparação escolhidos | 30 Reels de 27/12 a 10/01 em geração','Execução','-'),
('Dom 13/12 15h35','Levantamento e plano de venda orgânica antes da Amazon entregue e enviado à Execução','Planejamento','-'),
('Dom 13/12 15h39','Dono aprovou o plano de venda orgânica, os itens extras e o teste de 3 meses (04/01 a 31/03/2027), prorrogável','Planejamento','-'),
('Dom 13/12 14h57','Reel das 20h publicado antecipado no Instagram e Facebook (pedido do dono)','Execução','-'),
('Dom 13/12 16h09','Pastas criadas em 0- Pendencias\\1_Pendencias: Arqs_MD (todos os .md) e Arqs_CSV (todos os .csv); tarefas automáticas atualizadas','Planejamento','-'),
('Dom 13/12 16h09','30 Reels de 27/12 a 10/01 (13h30 e 20h) agendados no Instagram e na Página, conferidos na aba Agendado, sem repetição (informado pela Execução)','Execução','-'),
('Seg 14/12 10h17','Apagado na Página do Facebook o Reel repetido do cobertor (vídeo antigo com Poá); o das Cerejas continua','Planejamento','-'),
('Seg 14/12 10h26','Artigo 5 (Smart TV 32) publicado com perguntas frequentes: comprenolink.net/smart-tv-32-lg-ou-philco/','Planejamento','-'),
('Seg 14/12 10h26','Links do Mercado Livre conferidos (verificação das 10h14): 213 de 213 ativos','Planejamento','-'),
('Seg 14/12 10h26','Vendas do ML lidas: 1/nov a 13/dez = 3 vendas (11/11, em revisão, R$ 27,58); 7 a 13/dez = 30 cliques e nenhuma venda. Atualizadas 10 das 22; o painel parou de carregar antes das outras 12','Planejamento','-'),
('Seg 14/12 10h26','Pins lidos: 10 Pins com 2 visualizações cada, sem salvos e sem cliques','Planejamento','-'),
('Seg 14/12 10h26','Este computador marcado como teste no rastreador do blog','Planejamento','-'),
('Seg 14/12 10h25','Trocados no guia os anúncios 37, 45 e 212; 213 de 213 ativos; Instagram e Facebook não mudaram (informado pela Execução)','Execução','-'),
('Seg 14/12 11h30','Artigos 6 (fritadeira) e 7 (ventilador) publicados | descrições do Google dos artigos 2 a 7 corrigidas | velocidade no celular: início 95, guia 94 (informado pela Execução; artigos conferidos no ar)','Execução','-'),
('Seg 14/12 13h30','Reel publicado no Instagram (Webcam Logitech C270) e na Página do Facebook (conferido no Meta)','Automático (Meta)','-'),
('Seg 14/12 16h17','CONCLUÍDO COM SUCESSO: indexação no Google pedida para os 7 artigos (7 de 7 aceitos). 4 já estavam no Google (creatina, copo térmico, potes, JBL) e 3 entraram na fila agora (Smart TV, air fryer, ventilador)','Planejamento','Entrou com a conta do blog'),
('Seg 14/12 20h35','Leitura 3 do rastreador: em 7 dias, 27 visitas e 15 cliques para o ML (6 nos 7 dias anteriores); desde 29/11, 22 cliques (cerca de 1,4 por dia, base 2,0); Pinterest 20 visualizações e 0 cliques. Atenção: 9 dos 15 cliques vieram de computador (6 de celular), parte pode ser teste (informado pela Execução)','Execução','-'),
('Seg 14/12 20h38','Decisão do dono: manter o ritmo atual dos Reels até a leitura final de 18/12','Você','-'),
('Seg 14/12 20h00','Reel publicado no Instagram (Pisca LED Natal) e na Página do Facebook (conferido no Meta)','Automático (Meta)','-'),
('Seg 14/12 20h15','Bloco "Você viu nos nossos vídeos" atualizado com os 6 produtos mais recentes, sem preço','Tarefa automática','-'),
('Seg 14/12 21h07','Avaliação antes x depois: saída orgânica para o ML de 8,5% para 17,8% (185 visitas e 33 cliques em 02 a 14/12; sem 2 sessões que parecem teste, 93 e 17). Áudio e TV sem visita real. Sugestão: não mudar o formato antes de 22/12. Relatório geral da semana gerado','Tarefa automática','Ler'),
('Ter 15/12 (manhã)','Reel da Forma Tramontina (item 202) apagado do Instagram, com o seu "sim". A cópia do Facebook não saiu: a conta não tem permissão de Página','Planejamento (C)','Sim, apagar'),
('Ter 15/12 10h15','Troca dos anúncios fora do ar: item 157 (Kit Flor Bambini) e item 202 (Forma Tramontina, outro vendedor); trocados no guia, home, Casa e Moda Infantil; sem preço, home 200. Reel da Forma ficou válido (Facebook mantido; o do Instagram já tinha sido apagado). Falta o relatório confirmar o 202','Execução','-'),
('Ter 15/12 10h35','Item 202 trocado por anúncio estável: Jogo de Assadeiras Tramontina Antiaderente 2 Peças (vendido por Mercado Livre Casa, MercadoLíder Platinum, Full, nota 4,9 com 1274 avaliações, catálogo com 10 ofertas). Home conferida por mim: link novo no ar, sem preço, 200. Regra de estabilidade vale daqui para a frente','Execução','-'),
('Ter 15/12 (manhã)','Link de teste aberto no celular pelo dono (os acessos dele deixam de contar nas leituras)','Você','Abri'),
('Ter 15/12 10h30 (antecipado)','Artigos 8 (liquidificador), 9 (cafeteira) e 10 (utilidades de cozinha) publicados pela Execução, antecipados a pedido do dono. Conferido por mim: 3 páginas no ar (200), sem preço. Indexação pedida por mim no Search Console: 3 de 3 "Indexação solicitada" (total 10 artigos)','Execução + Planejamento (C)','Pode executar'),
('Ter 15/12 (antecipado)','Página de comparação publicada: Halteres 5 kg x Barra Fixa de Porta (halteres-ou-barra-fixa-de-porta). Conferida por mim: 200, sem preço nem palavras proibidas. Indexação pedida por mim: solicitada','Rotina Melhorias + Planejamento (C)','-'),
('Ter 15/12 16h38','Item 45: Reel novo da máquina B-Max feito (azul e amarelo, legenda sem preço e sem hashtag). Facebook (Comprenolink): publicado 16h38, legenda conferida e corrigida. Instagram (blogcomprenolink): agendado hoje 17h30. Nenhum Reel agendado da Inova encontrado. Nada antigo apagado','Planejamento (C)','-'),
('Ter 15/12 16h45','Pin da B-Max NÃO publicado: o Pinterest bloqueia o link do blog (aviso de política), com ou sem parâmetros UTM. Pin pronto, só falta o link ser liberado. Não contornei o bloqueio','Planejamento (C)','Ver nota'),
('Ter 15/12 16h57','Produtos fracos: proposta feita pela Execução e aprovada por mim. Só o item 205 (Smart TV TCL repetida com o 213) saiu do guia, com cópia. Conferido por mim: guia com 212 itens, sem preço, 200. Os outros ficam e são reavaliados a partir de 10/01/2027. Atenção: itens acima de 205 mudaram de número (-1)','Execução + Planejamento (C)','-'),
('Ter 15/12 17h36','Reel da B-Max publicado no Instagram às 17h30, legenda conferida (Visor LCD, sem hashtag, termina em comprenolink.net)','Execução','-'),
('Ter 15/12 17h45 (antecipado)','PDF das 3 faixas de meta e kit para as redes (12 Pins) preparados em 4_Relatorio_Ativ_Claude_no_Blog. Nada publicado; falta o de acordo do dono','Execução','Revisar os 2 PDFs'),
('Ter 15/12 17h50','Dono aprovou as 3 faixas de meta (mínimo 2, meta 3, ousada 4 cliques ao ML por dia; teste de 04/01 a 31/03) e o kit para as redes (12 Pins). Pins só saem quando o Pinterest liberar o link do blog','Dono + Execução','-'),
('Ter 15/12 20h00','Reel das 20h00 (Kit 4 Fronhas de Cetim) publicado no Instagram e no Facebook','Automático (Meta)','-'),
('Ter 15/12 (noite)','Contestação do bloqueio do link enviada ao suporte do Pinterest (formulário: O Pinterest bloqueou o site). Confirmação na tela: pedido enviado; resposta vem por e-mail da conta do blog','Planejamento (C)','-'),
('Qua 16/12 (manhã)','Item 208: anúncio pausado trocado (Smartwatch Eletromind S10 Ultra Plus, loja Platinum). Guia conferido: 200, sem preço. Com o sim do dono: excluídos os 2 Reels antigos de 01/01 (Instagram e Facebook) e agendado o novo para 01/01 20h nas duas redes, com legenda conferida na lista','Execução + Planejamento (C)','-'),
('16/12','Legendas colocadas em 73 Reels agendados que estavam sem texto (16/12 a 10/01); datas e horários mantidos','Planejamento','Nada'),
('16/12','Legendas colocadas em 10 Reels do Facebook já publicados (11 a 15/12) que estavam sem texto. Ficou de fora o de 12/12 13h30 (máquina Inova, produto que saiu do guia)','Planejamento','Nada'),
('Qua 16/12 18h50','E-mail do Pinterest confirmado pelo dono. Teste de 1 Pin (webcam): o link do blog SEGUE BLOQUEADO (aviso de spam); nada publicado. 10 artes sem a faixa Black Friday prontas. 2 rascunhos ficaram no Pinterest: nao publicar o que tem a faixa','Planejamento (C)','Confirmou o e-mail'),
('Qua 16/12 19h (adiantado de 17/12)','Sitemap conferido: 29 paginas no ar e lidas pelo Google em 15/12. Fora do Google (dados de 10/12): 4 enderecos; o artigo da caixa de som JBL ja esta no Google (conferido hoje) e teve a indexacao pedida; o 404 e um arquivo antigo /2026/09/, sem importancia','Planejamento (C)','Pediu'),
('Qua 16/12 18h52','Verificacao completa dos anuncios: 212 de 212 ativos, nenhum para substituir. Os avisos dos itens 208/209 eram de dados antigos (antes da troca) e sumiram','Planejamento (C)','Pediu'),
('Qua 16/12','Pasta oficial de divulgacao em D:\\Projeto_Blog_Comprenolink\\Divulgacao_Blog: guias e copia para o OneDrive ajustados','Planejamento (C)','Informou o caminho'),
('Qua 16/12 21h46','Reels do dia conferidos: 13h30 (Barra Fixa de Porta) e 20h (Tampa para Micro-ondas) publicados no Facebook e no Instagram, com legenda','Planejamento (C)','-'),
('Qua 16/12 21h48','Backup integral das conversas: 144 conversas, 2489 arquivos, 488 MB, conferido (E:\\BKP_INTEGRA_CLAUDE)','Dono','Rodou e mandou o print'),
('Qui 17/12 10h05','Item 192 (Perfume Yara Lattafa 100 ml, pausado) trocado no guia pelo mesmo perfume em outro catalogo: nota 4,8 com 31 mil avaliacoes, +50 mil vendidos, vendedor MercadoLider, frete gratis (entrega prevista 5 a 6/jan). Guia e categorias no ar, sem preco, link novo conferido. Instagram, Facebook e Pinterest: nenhuma publicacao usava esse perfume, nada a trocar','Planejamento (C)','Pediu'),
('Qui 17/12 10h20','Estudo dos 10 motivos de um blog nao vender: criado (semaforo, criterios e calendario 30/12 a 11/01). Dono aprovou os limites do semaforo','Planejamento (C)','Aprovou'),
('Qui 17/12 12h05','2 publicacoes com link do blog na Pagina do Facebook (achados em 9 categorias; casa/cozinha/tecnologia/bebe): publicadas so no Facebook, sem anuncio e sem impulsionar, sem preco/hashtag, com aviso de afiliado. Link da bio do Instagram conferido (comprenolink.net, origem Instagram). Dono autorizou os textos','Planejamento (C)','Aprovou'),
('Qui 17/12 13h30','Reel da Chave Catraca Vonder: publicado no Instagram e no Facebook com legenda completa (conferido no Meta as 13h50). As 2 publicacoes das 11h53 na Pagina do Facebook tambem aparecem em Publicadas','Planejamento (C)','-'),
('Qui 17/12 14h10','Pagina de comparacao T2 (halteres ou barra fixa de porta) conferida: status 200, sem preco e sem termos proibidos, 2 botoes do Mercado Livre abrindo, 15 links internos OK, tabela e FAQ presentes. CORRECAO 18/12: a primeira conferencia de Planejamento (C) olhou a pagina errada (creatina); a conferencia valida e a da Execucao (A)','Execução','-'),
('Qui 17/12 19h27','Reel das 20h (Caixa de Ferramentas Arqplast 4 compartimentos) ADIANTADO a pedido do dono (compromisso): publicado no Facebook 19h26 e no Instagram 19h27, conferido em Publicadas. O agendamento das 20h foi consumido, nao ha duplicidade','Planejamento (C)','Pediu'),
('Sex 18/12 09h50','Item 38 (Cobertor Casal Habitat cereja, pausado) trocado no guia por manta casal Habitat branca com cerejas (mesma estampa e cor): nota 4,9, MercadoLider, frete e devolucao gratis. Guia e categorias no ar, sem preco. Instagram, Facebook e Pinterest: nada a trocar (as publicacoes mostram o mesmo visual e levam ao blog)','Planejamento (C)','Pediu'),
('Sex 18/12 10h00','PINTEREST: teste de 1 Pin (webcam) feito antes das 11h15: link comprenolink.net AINDA BLOQUEADO como spam. Nada publicado. E-mail compre.no.link26 conferido: sem resposta da contestacao. Aguardar a contestacao; decidir com o dono na ter 22/12','Planejamento (C)','Pediu'),
('Sex 18/12 10h07','Relatorio dos anuncios refeito apos a troca do item 38: 212 anuncios verificados, 0 fora do ar','Planejamento (C)','-'),
('Sex 18/12','Estudo de conversao da pagina (pesquisa na internet e medicao no celular): arquivo Arqs_MD\\ESTUDO_CONVERSAO_LANDING_PAGE_18-12-2026.md. Trafego ainda pequeno para medir conversao; 6 mudancas propostas, nenhuma aplicada: aguardam aprovacao do dono','Planejamento (C)','Pediu'),
('Sex 18/12 16h45','Conversao, mudancas 1 a 3 APLICADAS (dono aprovou): 2 primeiras fotos da pagina inicial sem carregamento atrasado; introducao do guia em 2 linhas com aviso de afiliado no topo e Escolha rapida logo abaixo (avisos completos sob a tabela); data Links verificados agora 18/12 e atualizada sozinha a cada verificacao. Conferido no celular. Medir 14 dias: antes x depois ate 01/01','Planejamento (C)','Aprovou'),
('Sex 18/12 16h50','Em producao e conferido no celular: botao Ver preco inteiro na Escolha rapida; cartao de videos menor na pagina inicial, botao do Mercado Livre visivel na primeira tela (mudanca 4). Busca e guia mais curto ficam para janeiro','Planejamento (C)','Pediu'),
('Sex 18/12 17h10','Pagina inicial: Escolha por categoria no modelo C (faixas escuras com foto), escolhido pelo dono. Em producao, 9 categorias, conferido no celular; atualiza sozinha com o guia. Sem preco','Planejamento (C)','Escolheu'),
('Sex 18/12 17h25','Modelo C aplicado em todo o blog: pagina inicial, Escolha rapida do guia (cartoes com foto) e Veja tambem das 9 paginas de categoria. No ar e conferido no celular; menu do topo continua em texto','Planejamento (C)','Pediu'),
('Sex 18/12 17h35','Cartoes da Escolha rapida: toque em qualquer parte leva a categoria; so o botao Ver preco vai ao Mercado Livre. Testado nos 9 cartoes','Planejamento (C)','Pediu'),
('Sex 18/12 17h45','Titulos de categoria das paginas de Natal e Black Friday viraram faixas clicaveis (modelo C). Todo bloco de categoria do blog leva a categoria ao toque; botoes de produto seguem para o Mercado Livre','Planejamento (C)','Pediu'),
('Sex 18/12 18h05','Blog conferido no computador (Chrome): visual novo certo. Achado 1 defeito: foto do Fone JBL Tune 730BT em Audio e TV mostra uma faixa amarela no lugar do fone; troca aguarda o ok do dono','Planejamento (C)','Responder'),
('Sex 18/12 18h30','Auditoria completa: foto do Fone JBL trocada; 29 paginas, links internos e fotos conferidos. Aguardam ok do dono: (1) tabelas de comparacao cortadas no celular em 10 paginas; (2) anuncio pausado em Achados selecionados (Kit 5 Conjuntos Menino)','Planejamento (C)','Responder'),
('Sex 18/12 18h50','Corrigidos com ok do dono: tabelas de comparacao viram blocos no celular (11 paginas) e anuncio pausado de Achados selecionados trocado pelo do item 161. Conferido no celular. Pagina de comparacao nova deve ganhar o mesmo ajuste','Planejamento (C)','Aprovou'),
('Sex 18/12 18h40','Guia: chamada "Procurando fone sem fio?" virou faixa escura com foto, toda clicável (conferida no computador e no celular)','C','—'),
('Sex 18/12 18h43','Comparativos: foto do produto na coluna Modelo (24 fotos em 11 páginas), conferidas no celular e no computador. Página de comparação nova precisa da foto','C','—'),
('Sex 18/12 18h49','Anúncio inteiro clicável em todo o blog: tocar em qualquer parte leva ao Mercado Livre (exceto "Ver detalhes"); 545 anúncios testados no celular e no computador','C','—'),
('Sex 18/12 18h56','Leitura 4 (adiantada das 20h35): em 7 dias, 38 visitas e 8 cliques ao ML (18 nos 7 dias anteriores); desde 29/11, 91 visitas e 28 cliques (cerca de 1,4 por dia, base 2,0); Pinterest 0 visitas. Visitas de hoje podem incluir testes meus','C','—'),
('Sex 18/12 19h01','Teste com cliques reais no Chrome (computador): 6 anúncios abriram o produto no Mercado Livre e "Ver detalhes" ficou no blog; alinhamento do "Ver detalhes" corrigido; evidência em TESTE_CLIQUE_ANUNCIOS_18-12-2026.pdf. Falta o toque no celular do dono','C','—'),
('Sex 18/12 19h14', 'Backup das conversas concluído e conferido: 155 conversas, 658,2 MB, no disco E (a pasta do blog não entra nesse programa)', 'Dono', 'Rodou'),
('Sáb 19/12', 'Lista das 5 vendas aprovadas no Mercado Livre (07/10 a 26/10, comissão total R$ 27,30, extrato de 14/12)', 'C', 'Pediu'),
('Sáb 19/12', 'Origem das visitas de 18/12 analisada: 27 visitas e 22 cliques, cerca de 13 visitas são testes ou provavelmente testes; um celular Android veio pelo Google com 14 cliques (pode ser conferência do próprio dono). O dia não vale como resultado', 'C', 'Pediu'),
]
R=[
('14/12 a 10/01, 13h30 e 20h00','EM ANDAMENTO: Reels saem sozinhos (agendados até 10/01). Hoje, 14/12, os 2 já saíram','Automático (Meta)','-'),

('Qua 16/12 16h15','10 Pins novos no Pinterest. PARADO: o Pinterest bloqueia o link do blog (conferido 15/12 20h50). Só sai depois que o bloqueio for retirado. Contestação enviada 15/12; aguardando resposta por e-mail','Execução','Avisar quando chegar o e-mail do Pinterest'),
('Sex 18/12 11h15','Antes x depois (Google, visitas, cliques, títulos novos)','Execução','-'),
('Sex 18/12 16h15','Resumo de 5 linhas | conferir a fila de Reels','Execução','Ler o resumo'),
('Seg 21/12 11h15', 'Confirmar: (1) o celular Android que veio pelo Google em 18/12 é o do dono? (2) toque em um anúncio no celular abre o Mercado Livre?', 'C', 'Responder'),
('Seg 21/12 11h15','Vendas do ML e fechamento da primeira fase | YouTube Shorts (mesmos Reels)','Execução','Criar o canal e aceitar os termos'),
('Seg 21/12 16h15','Preparar a Amazon (frase, Política, Sobre), sem abrir conta','Execução','-'),
('Ter 22/12 11h15','2 artigos novos (temas pelo mapa de cliques) | Stories com link','Execução','-'),
('Ter 22/12 16h15','10 Pins novos','Execução','-'),
('Ter 22/12 20h00','Decisão sobre os destaques e próximos passos','Execução','DECIDIR'),
('Qua 23/12 11h15','Botão visível e "Escolha rápida" nos artigos | Bing: sitemap e aviso de artigo novo','Execução','-'),
('Qua 23/12 16h15','Links entre artigos, categorias e guia | marcação para o Google (perguntas e lista de produtos)','Execução','-'),
('Seg 28/12 11h15','2 artigos novos','Execução','-'),
('Seg 28/12 20h30','Resumo final do anúncio pago (só leitura)','Tarefa automática','Ler'),
('Ter 29/12 16h15','10 Pins novos','Execução','-'),
('Qua 30/12 11h15','Publicação com link no Facebook | resumo do mês e meta de janeiro','Execução','Ler'),
('A combinar (sem pressa)', 'Corrigir o Quadro do Dia (conta visitas de teste e mostra Google como "Direto ou site") e conferir as 10 vendas pendentes do quadro (extrato de 14/12 tem 3 em revisão)', 'C', 'Dar o ok'),
('04/01 a 31/03/2027, toda segunda 11h15','TESTE do orgânico (prorrogável): vendas do ML e Google','Execução','-'),
('04/01 a 31/03/2027, terça e quinta 11h15','TESTE: 1 artigo novo por dia desses','Execução','-'),
('04/01 a 31/03/2027, quarta 16h15','TESTE: 10 Pins novos','Execução','-'),
('04/01 a 31/03/2027, sexta 16h15','TESTE: resumo da semana e ajuste','Execução','Ler'),
('01/02, 01/03 e 01/04/2027 11h15','Parcial do mês do teste (01/04 = análise final)','Planejamento','Em abril: decidir sobre a Amazon'),
('Qua 30/12 16h15','ESTUDO DOS 10 MOTIVOS (pedido do dono 17/12): preparar o quadro de diagnostico e guardar os numeros de dezembro como ponto de partida','Execução','-'),
('Seg 04/01 16h15','ESTUDO 1: motivos 1, 3, 9 e 10 e arvore A-D (onde esta o gargalo: visitas, cliques, vendas, comissao) (visitas por dia, posicao no Google, paginas indexadas, velocidade no celular, rotina de medicao)','Execução','-'),
('Ter 05/01 16h15','ESTUDO 2: motivos 2, 4, 5, 8 e 11 (comissao media por venda) (buscas do Google, nota de cada artigo, cliques por produto, foco por categoria)','Execução','-'),
('Qua 06/01 16h15','ESTUDO 3: motivos 6 e 7 (anuncios fortes entre os mais clicados, botao e links no celular)','Execução','-'),
('Qui 07/01 16h15','ESTUDO: quadro final com semaforo (verde/amarelo/vermelho) e os 3 ajustes prioritarios','Planejamento','APROVAR os ajustes'),
('Seg 11/01 11h15','ESTUDO: executar os 3 ajustes aprovados, anotando o antes | 25/01 e 01/02: reler e comparar (depois)','Execução','-'),
('Seg 06/09/2027 11h15','VEREDITO dos 9 meses de organico (relato do dono, 17/12: rever a estrategia se nao houver resultado): decidir com os dados do estudo','Planejamento','DECIDIR'),
('Ter 30/11/2027 11h15','12 MESES de organico: reavaliar se o modelo continua (relato do dono, 17/12)','Planejamento','DECIDIR'),
('Seg 11/01 20h00','Plano para melhorar as artes','Execução','Aprovar'),
]
for st,lst in (('Pendente',R),('Concluído',sorted(DONE,key=_quando))):
    for r in lst:
        rows.append([Paragraph('<b>%s</b>'%r[0],C),Paragraph(r[1],C),Paragraph(r[2],C),Paragraph(('<b>► VOCÊ: %s</b>'%r[3]) if r[3]!='-' else '-',C),Paragraph('<b>%s</b>'%('Em andamento' if r[1].startswith('EM ANDAMENTO') else st),C)])
        styles.append(('BACKGROUND',(0,len(rows)-1),(-1,len(rows)-1),GREEN if st=='Concluído' else YEL))
t=Table(rows,colWidths=[70,400,70,110,62],repeatRows=1)
t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#1F3A5F')),('TEXTCOLOR',(0,0),(-1,0),colors.white),('FONTSIZE',(0,0),(-1,0),8.6),('GRID',(0,0),(-1,-1),0.4,colors.HexColor('#9AA5B1')),('VALIGN',(0,0),(-1,-1),'TOP'),]+styles))
S.append(t)
S.append(PageBreak())
S.append(Paragraph('MANUTENÇÃO QUE SE REPETE',H2))
manut=[['Quando','O que é','Para que serve','Quem'],
['A cada 30 minutos','Cópia de segurança do blog','Recuperar o site se algo der errado','Automático (computador)'],
['A cada 3 horas','Atualizar as páginas de categorias','Categorias iguais ao guia','Automático (computador)'],
['Todo dia 13h30 e 20h00','Reels agendados publicam sozinhos','Manter o perfil ativo','Automático (Meta)'],
['Dia útil 11h15','Ler os números dos Pins e conferir os Reels do dia','Achar erro cedo','Execução'],
['Quando rodar o menu','Conferir os anúncios no Mercado Livre, trocar os fora do ar e gerar o painel','Não perder clique em link morto','Você ou Execução'],
['Toda segunda 21h00','Relatório geral','Saber o que foi feito e o que falta','Tarefa automática'],
['Ao terminar cada atividade','Atualizar este Plano Geral','Ter data, hora e responsável sempre em dia','Planejamento']]
tmn=Table([[Paragraph(c,C) for c in r] for r in manut],colWidths=[100,330,200,90],repeatRows=1)
tmn.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#E3EAF2')),('GRID',(0,0),(-1,-1),0.4,colors.HexColor('#9AA5B1')),('VALIGN',(0,0),(-1,-1),'TOP')]))
S.append(tmn)
S.append(Paragraph('Ciclo da meta (30/11/2026 a 06/09/2027) e horizonte até 30/11/2028',H2))
ciclo=[['Fase','Período','O que é'],
['F0','30/11 a 21/12','Dados reais e as melhorias M1 a M7; decisão de ritmo (22/12)'],
['F1','04/01 a 26/02','Teste do orgânico (04/01 a 31/03); Amazon só depois da análise; mapa do que clica por produto; artigo piloto e kit social'],
['F2','01/03 a 30/04','Reformulação enxuta: menos itens, mais selecionados, página mais limpa, uma categoria por vez, antes e depois'],
['F3','03/05 a 30/07','Artigos comparativos e kit social, um a cada 2 semanas'],
['F4','02/08 a 06/09','Veredito do ciclo (pontos de ajuste: 26/02, 30/04, 30/07, 06/09)']]
t2=Table([[Paragraph(c,C) for c in r] for r in ciclo],colWidths=[40,90,560])
t2.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#E3EAF2')),('GRID',(0,0),(-1,-1),0.4,colors.HexColor('#9AA5B1')),('VALIGN',(0,0),(-1,-1),'TOP')]))
S.append(t2)
S.append(Paragraph('Meta: R$ 3.510 por mês (18.000 visitas x 25% de cliques x 6% de conversão = cerca de 270 vendas x R$ 13). É um alvo, não uma promessa: ajustamos com dados reais, sem culpa.',B))
S.append(Paragraph('Amazon: só depois do teste (checklist)',H2))
S.append(Paragraph('Frase exata "Como associado da Amazon, eu ganho com compras qualificadas." em linha própria; canais cadastrados no painel Amazon; 3 vendas qualificadas em 180 dias (relógio começa no cadastro: criar a conta só com o blog pronto e o seu "sim"); nenhuma compra própria ou de familiares; sem preço digitado; sem imagem baixada da Amazon; só links amzn.to/SiteStripe; nada em WhatsApp/Direct/SMS/e-mail; rel="nofollow sponsored noopener" em todos os links; pagamento cerca de 60 dias depois, mínimo R$ 30.',B))
S.append(Paragraph('O que depende de você',H2))
S.append(Paragraph('1) Deixar o computador ligado com o aplicativo aberto às 11h15 e 16h15. 2) Abrir o link de teste nos seus aparelhos e não comprar pelos próprios links. 3) Decidir o ritmo em 14/12, os destaques em 22/12 e a Amazon em abril/2027.',B))
# ---------- LEVANTAMENTO DE VENDA ORGANICA (juntado ao Plano Geral em 13/12/2026, pedido do dono: um arquivo unico)
def _tab(linhas, larg):
    tb=Table([[Paragraph(str(c),C) for c in l] for l in linhas],colWidths=larg,repeatRows=1)
    tb.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#E3EAF2')),('GRID',(0,0),(-1,-1),0.4,colors.HexColor('#9AA5B1')),('VALIGN',(0,0),(-1,-1),'TOP')]))
    return tb
S.append(PageBreak())
S.append(Paragraph('VENDA ORGÂNICA: onde estamos (dado medido em 13/12/2026)',H2))
S.append(_tab([['O que','Número','Fonte','O que significa'],
['Visitas orgânicas 29/11 a 13/12','49 (cerca de 3 por dia), 34 sem origem identificada','rastreador do blog, 13/12 15h17','É o gargalo: falta gente chegando. Parte do "sem origem" pode ser teste nosso'],
['Cliques para o Mercado Livre','32, em 13 visitas','rastreador','Quem chega clica; amostra pequena'],
['Origem das visitas','Instagram 12, Facebook 2','rastreador','Redes trazem pouco; o Reel não tem link clicável'],
['Google','1 clique e 36 aparições em 28 dias (05/11 a 02/12)','Search Console, lido 04/12','O Google quase não mostra o blog'],
['Vendas no relatório do ML','22 registros; 15 em revisão (comissão R$ 199,58); 7 recusadas por conta vinculada','exportação de 16/11','Compra com conta ligada à nossa não paga. Relatório desatualizado']],[140,190,140,270]))
S.append(Paragraph('O que falta para vender mais (em ordem de importância)',H2))
S.append(_tab([['#','Necessidade','Ação','Como saber se deu certo'],
['1','Medir certo','Exportar vendas do ML toda segunda; marcar nossos aparelhos como teste; não comprar pelos próprios links','Relatório da semana com visitas, cliques e vendas reais'],
['2','Google mostrar o blog','Pedir indexação de cada artigo novo, conferir sitemap e páginas fora do índice; título com o nome que a pessoa procura','Aparições e cliques no Search Console sobem'],
['3','Conteúdo que responde dúvida','Publicar artigos 5 a 10 e depois 2 por semana, ligando artigo, categoria e guia','Visitas vindas do Google por artigo'],
['4','Pinterest (link clicável)','10 Pins novos por semana apontando para artigo ou guia (só grátis)','Cliques no Pin e visitas "pinterest" no painel'],
['5','Redes com link clicável','Cada artigo vira publicação com link no Facebook; link da bio do Instagram; Stories com link; YouTube Shorts','Visitas por origem'],
['6','Blog converter melhor','Velocidade no celular, botão visível, "Escolha rápida" nos artigos, tirar produto fraco','Cliques para o ML divididos por visitas'],
['7','Confiança e Google','Fotos e texto próprios, aviso de afiliado, sem preço nem promessa; marcação de perguntas e de lista de produtos; Bing','Sem recusa; mais aparições'],
['8','Preparar a Amazon (sem abrir)','Frase oficial de associado, parágrafo na Política e Sobre, retirar sobras de Black Friday, conferir no contrato as regras (3 vendas em 180 dias: não verificado)','Lista pronta para o dia da abertura']],[20,140,370,210]))
S.append(Paragraph('ESTUDO (janeiro/2027): os 10 motivos de um blog não vender, validados com os nossos dados',H2))
S.append(Paragraph('O quadro do dono é genérico (sem fonte nem número): serve como roteiro de hipóteses. Só vale para nós o que o nosso dado mostrar. Semáforo: verde = sem problema, amarelo = atenção, vermelho = corrigir. Limites são referências propostas (usam as metas aprovadas: 20 visitas por dia, 25% de cliques ao ML, 6% de conversão). Menos de 100 visitas no período = "dado insuficiente". Estudo completo: Arqs_MD\\ESTUDO_10_MOTIVOS_BLOG_NAO_VENDE_17-12-2026.md.',B))
S.append(_tab([['#','Motivo','Vale para nós?','Critério (verde | amarelo | vermelho)','Onde medir','Ajuste se vermelho'],
['1','Poucas visitas','SIM, o principal (49 visitas em 15 dias, em 13/12)','Visitas orgânicas por dia, média de 14 dias: 20 ou mais | 10 a 19 | menos de 10','Painel/rastreador','Mais artigos, Pins, publicação com link no Facebook'],
['2','Palavras-chave erradas','Em parte (Google: 36 aparições e 1 clique em 28 dias)','20 principais buscas classificadas à mão: 50% ou mais de intenção de compra | 25 a 49% | menos de 25%','Search Console','Títulos com o nome que a pessoa procura ("X ou Y", modelo)'],
['3','Concorrência elevada','Provável','Posição média das buscas dos artigos: até 10 | 11 a 30 | acima de 30','Search Console','Buscas mais específicas'],
['4','Conteúdo superficial','A verificar','Nota 0 a 5 por checklist (critério de escolha, comparativo, para quem serve e não serve, FAQ, texto e fotos próprios, aviso de afiliado): 4 a 5 | 3 | 0 a 2','Checklist por artigo','Reescrever com critérios'],
['5','Produtos inadequados','A verificar (212 produtos, sem mapa de cliques)','Itens do guia com clique em 28 dias: 50% ou mais | 25 a 49% | menos de 25%','Rastreador + vendas do ML (segunda)','Tirar/trocar produto sem clique'],
['6','Preços pouco competitivos','NÃO como escrito: o blog não mostra preço. Reescrito: anúncio forte e preço estável','Dos 20 itens mais clicados: todos fortes (MercadoLíder/Full/frete grátis/nota 4,5+) e preço sem subir mais de 20% | 1 a 3 fracos | 4 ou mais','Relatório de anúncios','Trocar pelo substituto forte'],
['7','Links mal posicionados','A verificar','Cliques ao ML ÷ visitas: 25% ou mais | 10 a 24% | menos de 10%; botão visível sem rolar no celular','Rastreador + conferência no celular','Botão visível, "Escolha rápida", link no meio do texto'],
['8','Blog genérico','RISCO REAL (guia mistura muitas categorias)','Aparições do Google por categoria: foco em até 3 categorias | meio-termo | espalhado em mais de 6 sem destaque','Search Console por categoria','Aprofundar 1 a 3 categorias (uma por vez)'],
['9','Problemas técnicos','Em parte (23 indexadas e 4 fora em 10/12; sitemap 29 páginas, todas no ar)','Páginas do sitemap indexadas: 90% ou mais e velocidade "boa" no celular | 70 a 89% | menos de 70% ou "ruim"','Search Console + PageSpeed','Pedir indexação, corrigir velocidade, tirar páginas com erro'],
['10','Falta de mensuração','Em parte (falta ligar venda ao que gerou)','4 números semanais (visitas orgânicas, cliques ao ML, vendas do ML, aparições no Google) registrados em 4 de 4 semanas | 2 a 3 | 0 a 1','Plano Geral/relatório semanal','Rotina fixa: segunda exportar vendas, sexta resumo']],[16,80,120,250,100,146]))
S.append(Paragraph('Calendário (também nas atividades pendentes): 30/12 preparar quadro e guardar números de dezembro | 04/01, 05/01 e 06/01 diagnósticos 1, 2 e 3 (16h15) | 07/01 quadro final com semáforo e 3 ajustes, o dono aprova | 11/01 executar os ajustes (antes) | 25/01 e 01/02 reler e comparar (depois). Uma mudança de cada vez, com backup e sem preço.',B))
S.append(Paragraph('Relato complementar do dono (17/12): risco de meses sem tráfego, conferido',H2))
S.append(_tab([['Ponto','Conferência','O que fazemos'],
['Contas do relato (100 visitas x 5% x 2% = 0,1 venda por mês; 5.000 visitas = 5)','Corretas. As taxas são ilustrativas (o próprio texto diz) e os prazos são cenários, sem evidência estatística','Usar como alerta, não como previsão'],
['Nossa meta usa 25% de cliques e 6% de venda','Cinco e três vezes as taxas do relato. Com 18.000 visitas por mês: plano = 270 vendas (R$ 3.510); relato = 18 vendas (R$ 234). Para os R$ 3.510 com as taxas do relato seriam cerca de 270 mil visitas por mês','A meta é um alvo, não promessa. Janeiro a março mostra em qual cenário estamos. Hoje, com cerca de 95 visitas por mês: cerca de 1,4 venda (plano) ou 0,1 (relato)'],
['Quatro situações A a D','Viável: viram a árvore de decisão do estudo, uma por vez, na ordem A, B, C, D. Hoje o gargalo medido é a A (cerca de 3 visitas por dia)','A: menos de 10 visitas por dia | B: cliques abaixo de 10% das visitas (com 100 visitas ou mais) | C: 100 cliques sem venda registrada | D: comissão média abaixo de R$ 13 (motivo 11, novo)'],
['Prazos: 1-3, 3-6, 6-9, 9-12 meses','Cabem no calendário: teste 04/01 a 31/03, análise 01/04, ajustes 26/02, 30/04 e 30/07','NOVO: veredito dos 9 meses em 06/09/2027 e reavaliação de 12 meses em 30/11/2027'],
['Não criar 100 artigos antes de provar; um nicho; 20 bons valem mais que 200 genéricos','De acordo como cuidado; "valem mais" é hipótese, não garantia','Ritmo de 2 artigos por semana só aumenta depois do diagnóstico de 07/01; nicho decidido pelo dado (motivo 8)'],
['Só Google ou também redes?','Também redes: Reels no Instagram e Facebook, link na bio; Pinterest parado pelo bloqueio do link','Segue o plano']],[200,300,210]))
S.append(Paragraph('Teste e decisão sobre a Amazon',H2))
S.append(Paragraph('Aprovado pelo dono em 13/12: terminar tudo o que for possível no orgânico, testar de 04/01 a 31/03/2027 (pode ser prorrogado) e só então decidir. Metas propostas para abrir: (1) 20 visitas orgânicas por dia em média em 14 dias; (2) pelo menos 1 venda por semana no ML por 4 semanas; (3) preparação da linha 8 pronta. Parcial no começo de cada mês. A comissão é paga cerca de 60 dias depois: decidir pelas vendas registradas. Não há dado para prometer resultado.',B))
doc.build(S)
os.makedirs(os.path.join(PASTA,'old_bkp'),exist_ok=True)
for f in glob.glob(os.path.join(PASTA,'PLANO_GERAL_BLOG_*.pdf')):
    if os.path.abspath(f)!=os.path.abspath(out):
        try: os.replace(f,os.path.join(PASTA,'old_bkp',os.path.basename(f)))
        except PermissionError: print('Aberto em outro programa, sai na proxima vez:',os.path.basename(f))
print('PDF:',out)
