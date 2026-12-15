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
S.append(Paragraph('Atualizado em 11/12/2026 (conversa BLOG - Planejamento e mentoria técnica). <b>Para que serve:</b> você ver, num lugar só, o que vai ser feito, em que dia e a que hora.',B))
S.append(Paragraph('Combinados do dono: em 10/12 aprovou todas as melhorias, o mais rápido possível, em dois períodos por dia útil: <b>11h15</b> e <b>16h15</b> (depois que o limite de uso do Claude renova). Anúncio pago nunca mais; blog sem preço e sem "mais vendido/melhor/líder"; cópia de segurança antes de mexer.',B))
S.append(Paragraph('Quem é quem: <b>A</b> = BLOG - Execução de atividades | <b>B</b> = BLOG- Ajustes Instagram (dona dos Reels) | <b>C</b> = Planejamento e mentoria técnica (esta) | <b>D</b> = 1- PY gerador gráfico/leituras | <b>T</b> = tarefa agendada (o aplicativo precisa estar aberto).',B))
S.append(Paragraph('Situação em 10/12: 213 anúncios do guia ativos; Reels agendados até 26/12; ManyChat pausado em 07/12. O aplicativo precisa estar aberto nos horários.',B))
S.append(Paragraph('SUAS ATIVIDADES (José) - sozinho ou junto com outras conversas',H2))
MINE=[
('Qui 10/12','Aprovar todas as melhorias e os horários','Junto com C','Concluído'),
('Sex 11/12','Conta comercial grátis do Pinterest criada (compre.no.link26)','Junto com C','Concluído'),
('Seg 14/12','Decidir o ritmo: continuar, reduzir ou ampliar','Junto com C e D','Pendente'),
('Ter 22/12','Decidir sobre os destaques e sobre a Amazon (conta só com o seu "sim")','Junto com C','Pendente'),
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
('Dom 13/12 12h58','Item 166 do guia (fora do ar) trocado por Kit 8 Peças Juvenil Menina | 213 de 213 anúncios ativos | redes: item não aparecia no Instagram, Facebook nem Pinterest','A','Nenhuma'),
('Dom 13/12','Projeto passa a ter só 2 conversas: C planeja, A executa. A assumiu as passagens de Instagram (B) e Gráficos (D); as duas podem ser apagadas pelo dono','A','Rodar o backup antes de apagar'),
('Dom 13/12','Conversas de Instagram e Gráficos apagadas pelo dono após a passagem; cópia permanente em BACKUPS\\FREEZE','C','Nenhuma'),
('Dom 13/12 15h20','Reel Forma de Bolo publicado no Instagram e Facebook | rascunhos dos artigos 5 a 10 prontos | produtos da comparação escolhidos | 30 Reels de 27/12 a 10/01 em geração','A','Dar o sim para agendar os 30 Reels'),
('Dom 13/12','Levantamento e plano de venda orgânica antes da Amazon entregue e enviado à Execução','C','-'),
]
R=[
('14/12 a 30/12 (11h15 e 16h15)','Plano de venda orgânica: medir vendas certo, indexação no Google, artigos, 10 Pins por semana, publicações com link, velocidade e preparo da Amazon sem abrir conta (detalhe no LEVANTAMENTO 13/12)','A','-'),
('Seg 14/12 11h15','Perguntas frequentes para o Google | artigo 5 (TV 32 polegadas)','A','-'),
('Seg 14/12 16h15','Velocidade do site | artigos 6 (fritadeira sem óleo) e 7 (ventilador)','A','-'),
('Seg 14/12 (de manhã e 20h)','Conferir os links no Mercado Livre e situação da semana (manhã) | números do Instagram (20h)','A','-'),
('Seg 14/12 20h05 a 21h','20h05 atualizar o bloco "Você viu nos nossos vídeos" | 20h35 leitura de visitas e cliques | 21h avaliação antes e depois e relatório da semana','A','Decidir o ritmo'),
('Ter 15/12 11h15','Artigos 8 (liquidificador), 9 (cafeteira) e 10 (utilidades de cozinha) | até 12h separar os produtos para comparar','A','-'),
('Ter 15/12 16h15','Página de comparação: escrever e publicar','A','-'),
('Qua 16/12 11h15','Tirar os produtos ineficazes do blog','A','-'),
('Qua 16/12 20h00','Você revisa o kit para as redes (roteiro de Reels e texto do Pin)','A','Revisar'),
('Qua 16/12 20h00','Proposta das 3 faixas de meta (mínimo, meta, ousada) em PDF','A','-'),
('Qui 17/12 20h30','Conferir a página de comparação','A','-'),
('Sex 18/12 11h15','Medir o resultado (antes x depois) e resumo de 5 linhas','A','Ler o resumo'),
('Sex 18/12 até 16h','Cliques antes x depois das páginas com título novo','A','-'),
('Sex 18/12 20h35','Leitura de visitas e cliques, já com o Pinterest','A','-'),
('Sex 18/12 20h00','Conferir os Reels até 26/12 e propor os próximos, de 27/12 em diante','A','Aprovar'),
('Seg 21/12 21h00','Fechamento da primeira fase e relatório da semana','A','Ler'),
('Ter 22/12 20h00','Decisão sobre os destaques e a Amazon','A','DECIDIR'),
('Seg 28/12 20h30','Resumo final do anúncio pago (só leitura)','A','-'),
('04/01 a 31/03/2027 (proposta)','Período de teste do orgânico; no começo de abril analisar e decidir se abre a Amazon ou não','A','Aprovar o prazo e decidir em abril'),
('Seg 11/01 20h00','Plano para melhorar as artes','A','Aprovar'),
]
for st,lst in (('Pendente',R),('Concluído',[x for x in DONE if datetime.datetime.now().strftime('%d/%m') in x[0]])):
    for r in lst:
        rows.append([Paragraph('<b>%s</b>'%r[0],C),Paragraph(r[1],C),Paragraph(r[2],C),Paragraph(('<b>► VOCÊ: %s</b>'%r[3]) if r[3]!='-' else '-',C),Paragraph('<b>%s</b>'%st,C)])
        styles.append(('BACKGROUND',(0,len(rows)-1),(-1,len(rows)-1),GREEN if st=='Concluído' else YEL))
t=Table(rows,colWidths=[70,400,70,110,62],repeatRows=1)
t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#1F3A5F')),('TEXTCOLOR',(0,0),(-1,0),colors.white),('FONTSIZE',(0,0),(-1,0),8.6),('GRID',(0,0),(-1,-1),0.4,colors.HexColor('#9AA5B1')),('VALIGN',(0,0),(-1,-1),'TOP'),]+styles))
S.append(t)
S.append(PageBreak())
S.append(Paragraph('MANUTENÇÃO QUE SE REPETE',H2))
manut=[['Quando','O que é','Para que serve','Quem'],
['A cada 30 minutos','Cópia de segurança do blog','Recuperar o site se algo der errado','Automático (computador)'],
['A cada 3 horas','Atualizar as páginas de categorias','Categorias iguais ao guia','Automático (computador)'],
['Todo dia','Reels agendados publicam sozinhos (até 26/12)','Manter o perfil ativo','Automático (Meta)'],
['Dia útil 20h30','Conferir legenda e horário dos Reels (a C pede à B)','Achar publicação com erro','B'],
['Quando rodar o menu','Conferir os anúncios no Mercado Livre, trocar os fora do ar e gerar o painel','Não perder clique em link morto','Você ou C'],
['Dia útil 11h','Levar os Reels para a Página do Facebook (você escolhe o vídeo; retoma sex 11/12, com os 3 de 26/11 que faltaram)','Mais alcance com o mesmo vídeo','A e você'],
['Toda sexta','Leitura do Search Console e do Analytics (precisa do Chrome lilás aberto)','Ver visitas vindas do Google','Você e C'],
['A cada 15 dias','Conferir títulos e descrições para o Google e a regra de não mostrar preço','Evitar erro no site','C'],
['Toda segunda 21h','Relatório geral das conversas','Saber o que foi feito e o que falta','Automático e C'],
['Depois de 18/12','Segunda: 5 Pins novos; quarta: conferir o Google; sexta: resumo da semana','Continuar as visitas grátis','C']]
tmn=Table([[Paragraph(c,C) for c in r] for r in manut],colWidths=[100,330,200,90],repeatRows=1)
tmn.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#E3EAF2')),('GRID',(0,0),(-1,-1),0.4,colors.HexColor('#9AA5B1')),('VALIGN',(0,0),(-1,-1),'TOP')]))
S.append(tmn)
S.append(Paragraph('Ciclo da meta (30/11/2026 a 06/09/2027) e horizonte até 30/11/2028',H2))
ciclo=[['Fase','Período','O que é'],
['F0','30/11 a 21/12','Dados reais e as melhorias M1 a M7; decisão de ritmo e da Amazon (22/12)'],
['F1','04/01 a 26/02','Preparo da Amazon (conta só com seu "sim"); mapa do que clica por produto; artigo piloto e kit social'],
['F2','01/03 a 30/04','Reformulação enxuta: menos itens, mais selecionados, página mais limpa, uma categoria por vez, antes e depois'],
['F3','03/05 a 30/07','Artigos comparativos e kit social, um a cada 2 semanas'],
['F4','02/08 a 06/09','Veredito do ciclo (pontos de ajuste: 26/02, 30/04, 30/07, 06/09)']]
t2=Table([[Paragraph(c,C) for c in r] for r in ciclo],colWidths=[40,90,560])
t2.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#E3EAF2')),('GRID',(0,0),(-1,-1),0.4,colors.HexColor('#9AA5B1')),('VALIGN',(0,0),(-1,-1),'TOP')]))
S.append(t2)
S.append(Paragraph('Meta: R$ 3.510 por mês (18.000 visitas x 25% de cliques x 6% de conversão = cerca de 270 vendas x R$ 13). É um alvo, não uma promessa: ajustamos com dados reais, sem culpa.',B))
S.append(Paragraph('Amazon em janeiro/2027 (checklist)',H2))
S.append(Paragraph('Frase exata "Como associado da Amazon, eu ganho com compras qualificadas." em linha própria; canais cadastrados no painel Amazon; 3 vendas qualificadas em 180 dias (relógio começa no cadastro: criar a conta só com o blog pronto e o seu "sim"); nenhuma compra própria ou de familiares; sem preço digitado; sem imagem baixada da Amazon; só links amzn.to/SiteStripe; nada em WhatsApp/Direct/SMS/e-mail; rel="nofollow sponsored noopener" em todos os links; pagamento cerca de 60 dias depois, mínimo R$ 30.',B))
S.append(Paragraph('O que depende de você',H2))
S.append(Paragraph('1) Criar a conta do Pinterest até sex 11/12. 2) Deixar o computador ligado com o aplicativo aberto às 11h15 e 16h15. 3) Decidir o ritmo em 14/12 e a Amazon em 22/12.',B))
doc.build(S)
os.makedirs(os.path.join(PASTA,'old_bkp'),exist_ok=True)
for f in glob.glob(os.path.join(PASTA,'PLANO_GERAL_BLOG_*.pdf')):
    if os.path.abspath(f)!=os.path.abspath(out):
        try: os.replace(f,os.path.join(PASTA,'old_bkp',os.path.basename(f)))
        except PermissionError: print('Aberto em outro programa, sai na proxima vez:',os.path.basename(f))
print('PDF:',out)
