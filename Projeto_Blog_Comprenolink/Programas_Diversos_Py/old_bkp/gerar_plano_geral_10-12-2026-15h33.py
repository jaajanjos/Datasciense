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
S.append(Paragraph('Atualizado em 04/12/2026 21h55 (conversa BLOG - Planejamento e mentoria técnica). <b>Para que serve:</b> você ver, num lugar só, o que cada conversa faz em cada dia, sem dia ocioso, até o fechamento de dezembro e a Amazon em janeiro/2027.',B))
S.append(Paragraph('Combinados do dono (29/11): nenhum dia útil sem atividade; uma atividade por noite (seg-sex após 20h); de dia, em dia útil: 11h ManyChat grátis e 16h15 as 4 técnicas grátis do blog (aprovado em 03/12 com seu de acordo total antecipado); sábado e domingo sem atividade nossa (os Reels já agendados publicam sozinhos); só rascunho até o seu "de acordo"; anúncio pago NUNCA mais; política do blog (sem preço, sem "mais vendido/melhor/líder"); nada muda de lugar sem seu "de acordo".',B))
S.append(Paragraph('Quem é quem: <b>A</b> = BLOG - Execução de atividades | <b>B</b> = BLOG- Ajustes Instagram (dona dos Reels) | <b>C</b> = Planejamento e mentoria técnica (esta) | <b>D</b> = 1- PY gerador gráfico/leituras | <b>T</b> = tarefa agendada (o aplicativo precisa estar aberto).',B))
S.append(Paragraph('Situação hoje: 52 Reels agendados no Meta até 24/12 (2 por dia, 13h30 e 20h); os 4 de 25 e 26/12 também ficaram agendados em 30/11 (56 no total, sem buraco até 26/12). Anúncio pago encerrado em 28/11 (total R$ 105,04, 0 venda). Novo em 03/12: Biziva cancelada; ManyChat grátis (dia útil 11h) e 4 técnicas grátis do blog (dia útil 16h15: títulos pelo Search Console, links internos, Pinterest, página de comparação), custo R$ 0, plano em 1_Pendencias/plano_tecnicas_tarde.md.',B))
S.append(Paragraph('SUAS ATIVIDADES (José) - sozinho ou junto com outras conversas',H2))
MINE=[
('Sex 27/11','Trocar o link da bio do Instagram e escolher os 5 Reels para o Facebook','Junto com B e A','Concluído'),
('Dom 29/11','Autorizar as exclusões dos posts "Comente BLACK/NATAL" e as legendas dos Reels','Junto com B','Concluído'),
('Qui 03/12','Ver a prévia do M4 (destaques Áudio e TV) e dar o "de acordo"','Junto com a tarefa M4 e A','Concluído'),
('Sex 04/12 11h','ManyChat: ter o Chrome lilás à mão, reconectar o Instagram se pedir e pedir a alguém de confiança comentar BLOG num Reel (fixar o Reel da JBL e o teste com um amigo passaram para seg 07/12 11h, a seu pedido)','Junto com C','Concluído'),
('Sex 04/12','Dar o "sim" na conversa B para a frase "Comente BLOG que eu te mando o link" nas legendas (não precisou: no ManyChat grátis o robô vale só para 1 Reel, o da JBL, que já tem o Comente BLOG)','Junto com B','Concluído'),
('Sex 04/12 16h15','Search Console: logar a conta Google no Chrome José Antônio OU exportar o CSV de Desempenho (28 dias) (resolvido: você abriu o Chrome lilás e C leu às 21h30)','Junto com C','Concluído'),
('Seg 07/12 11h','ManyChat: fixar no perfil o Reel da JBL Boombox 4 pelo celular e pedir a um amigo comentar BLOG nele (lembrete às 11h)','Junto com C','Pendente'),
('Até Sex 11/12','Criar a conta comercial grátis do Pinterest (só você aceita os termos)','Junto com C','Pendente'),
('Seg 07/12','Aprovar o texto "quem somos"','Junto com C','Pendente'),
('Seg 14/12','Decidir o ritmo: continuar, reduzir ou ampliar','Junto com C e D','Pendente'),
('Ter 15 a Qui 17/12','Revisar o artigo comparativo e o kit social','Junto com A e B','Pendente'),
('Quando quiser','Decidir os 4 Reels das 20h vazios (07, 09, 11 e 14/12) - sim na conversa B','Junto com B','Pendente'),
('Quando quiser','Decidir a correção da "Escolha rápida" do guia (9 links "Ver preço") e do R$ no texto alternativo de 4 imagens','Junto com C','Pendente'),
('Ter 22/12','Decidir a Amazon (conta só com o seu "sim")','Junto com C','Pendente'),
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
]
R=[
('Seg 07/12','11h lembrete: fixar o Reel da JBL e teste Comente BLOG com um amigo; C confere no ManyChat (com você) | 16h15 T1: propor novos títulos para até 5 páginas (C) | 20h M6 bloco de confiança nas categorias (adiantado de 11/12) | 20h35 leitura 2 do rastreador','T, D','Aprovar o texto "quem somos" - com C'),
('Ter 08/12','11h ManyChat (T) | 16h15 T1: aplicar os títulos, com backup (C) | 20h D mapa do que cada produto clica (PDF) | 20h30 A confere o M6 e os títulos novos','D, A, C','-'),
('Qua 09/12','11h ManyChat (T) | 16h15 T4: mapear e propor links internos (C) | 20h C compara links meli.la e /social/ com o painel ML e lê vendas e comissão reais','C (T)','-'),
('Qui 10/12','11h ManyChat (T) | 16h15 T4: aplicar os links internos (C) | 20h A rascunho do 1º artigo comparativo (só rascunho) | 20h30 A confere os links internos','A, C','-'),
('Sex 11/12','11h ManyChat (T) | 16h15 T3: preparar 10 Pins com as artes da B (C) | 20h B rascunho do kit social: roteiro de Reels e texto do Pin (só rascunho, sem Reddit)','B','-'),
('Seg 14/12','11h ManyChat (T) | 16h15 T3: publicar os 10 Pins (C) | 20h35 leitura 3 do rastreador (3 semanas) | 21h avaliação antes e depois das melhorias | decisão: continuar, reduzir ou ampliar o ritmo','D, T, C','Decidir o ritmo - com C e D'),
('Ter 15 a Qui 17/12','11h ManyChat (T) | 16h15 T2: ter escolhe 2 pares com os cliques da D, qua rascunho, qui publica a página de comparação (C) | Revisão do artigo e do kit; ajustes | qua 16/12 20h D propõe as 3 faixas (mínimo, meta, ousada) em PDF','Você, A, B, D','Revisar artigo e kit - com A e B'),
('Sex 18/12','11h ManyChat (T) | 16h15 medição antes x depois: Search Console, Pinterest e ManyChat (C com D) | 20h B confere os Reels até 26/12 e propõe os lotes de 27/12 em diante','B','-'),
('Seg 21/12','Fechamento da fase 0 (relatório geral e insumos da D)','C, D','Ler'),
('Ter 22/12','20h decisão de expansão das melhorias | decisão da Amazon (4 condições do Guia de Conformidade)','T, C','DECIDIR a Amazon - com C'),
('Seg 28/12','20h30 resumo final do anúncio pago (só leitura)','T','-'),
]
for st,lst in (('Concluído',DONE),('Pendente',R)):
    for r in lst:
        rows.append([Paragraph('<b>%s</b>'%r[0],C),Paragraph(r[1],C),Paragraph(r[2],C),Paragraph(('<b>► VOCÊ: %s</b>'%r[3]) if r[3]!='-' else '-',C),Paragraph('<b>%s</b>'%st,C)])
        styles.append(('BACKGROUND',(0,len(rows)-1),(-1,len(rows)-1),GREEN if st=='Concluído' else YEL))
t=Table(rows,colWidths=[70,400,70,110,62],repeatRows=1)
t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#1F3A5F')),('TEXTCOLOR',(0,0),(-1,0),colors.white),('FONTSIZE',(0,0),(-1,0),8.6),('GRID',(0,0),(-1,-1),0.4,colors.HexColor('#9AA5B1')),('VALIGN',(0,0),(-1,-1),'TOP'),]+styles))
S.append(t)
S.append(PageBreak())
S.append(Paragraph('Todo dia, sem esforço seu',H2))
S.append(Paragraph('Reels: 2 por dia (13h30 e 20h) publicam sozinhos do Meta de 29/11 a 24/12. B confere legenda e horário (só leitura). Leituras do rastreador: 30/11, 03/12, 07/12, 14/12. Relatório geral: toda segunda 21h04.',B))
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
S.append(Paragraph('O que depende de você nesta semana',H2))
S.append(Paragraph('1) Passar as comissões do painel ML até qua 02/12 (para o M4 de quinta publicar). 2) Ver a prévia do M4 na quinta 03/12. 3) Aprovar o texto "quem somos" até seg 07/12. 4) Decidir o ritmo em 14/12 e a Amazon em 22/12.',B))
doc.build(S)
os.makedirs(os.path.join(PASTA,'old_bkp'),exist_ok=True)
for f in glob.glob(os.path.join(PASTA,'PLANO_GERAL_BLOG_*.pdf')):
    if os.path.abspath(f)!=os.path.abspath(out):
        shutil.move(f,os.path.join(PASTA,'old_bkp',os.path.basename(f)))
print('PDF:',out)
