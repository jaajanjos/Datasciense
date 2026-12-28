import sys, datetime, os, glob, shutil
PASTA=r'D:/Projeto_Blog_Comprenolink/0- Pendencias/1_Pendencias'
# REGRA (dono, 20/12 e 23/12): o PDF mostra SOMENTE o que sera realizado; o que for feito vai direto para o historico, nunca para este arquivo.
# USO: python -X utf8 gerar_plano_geral.py  (edite SIT, PEND, MINE e R; concluido vai para Arqs_MD/HISTORICO_CONCLUIDO.md; so ha 1 versao na pasta, as antigas vao para old_bkp)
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
S.append(Paragraph('PLANO GERAL DO BLOG COMPRENOLINK',H))
S.append(Paragraph('Atualizado em %s. O que já foi feito está em Arqs_MD\\HISTORICO_CONCLUIDO.md.'%datetime.datetime.now().strftime('%d/%m/%Y %H:%M'),B))
AGENDA=[
('29 e 30/12 ~13h', 'Facebook: saem sozinhos os 24 Reels já agendados (12 por dia), salvo se o Plano de vendas for aprovado', 'Meta (automático)', '-'),
('04/01 a 08/01 ~11h45', 'Facebook: saem sozinhos os 60 Reels agendados em 24/12 (12 por dia)', 'Meta (automático)', '-'),
('Ter 29/12 11h00', 'Instagram e Facebook: saem sozinhos os 3 Stories das páginas novas', 'Meta (automático)', '-'),
('Qua 30/12 11h00', 'Conferir o remix do Reel do andador, o link dele (Chrome preto) e gerar os textos de venda do anúncio 47 nas categorias', 'BLOG - Planejamento', '-'),
('Qua 30/12 11h00', 'Conferir blog e redes após os 108', 'BLOG - Execução', '-'),
('Qua 30/12 13h00', 'SMART: conferir indexação, cliques dos Stories/Reels e o link direto (meta: Search Console verificado e 3 páginas enviadas)', 'BLOG - Execução', '-'),
('Qua 30/12 14h00', 'Trocar "2026" por "2027" em tudo que fala do ano: blog, Instagram e Facebook (mostrar exemplo antes; terminar até 18h)', 'BLOG - Execução', 'Aprovar o exemplo'),
('Seg 04/01 11h', 'Definir o processo do blog em 2027; 1ª leitura de visitas e cliques', 'BLOG - Execução + dono', 'Decidir'),
('Ter 05/01 11h', 'Canal do YouTube (dono cria e aceita os termos)', 'Dono + BLOG - Execução', 'Criar o canal'),
('Seg 11/01 11h', 'Escolher a janela de atribuição do ML (24 h ou 7 dias)', 'BLOG - Execução + dono', 'Decidir'),
('11/01 a 31/03, toda segunda 11h', 'Relatório da semana; trocar anúncio fora do ar', 'BLOG - Execução', 'Ler'),
('04/01 a 31/03, toda segunda 11h', 'SMART: 1 página de decisão + Stories (meta até 31/03: 12 páginas, 20 a 30 visitas do Google por semana)', 'BLOG - Execução', 'Aprovar o lote'),
('01/02 e 01/03 11h00', 'SMART: leitura mensal do Search Console e das vendas na Central de Afiliados', 'BLOG - Execução', 'Ler'),
('Qua 31/03/2027 11h', 'SMART: análise final do teste orgânico (metas: 1ª venda até 31/01; 3 a 5 por mês em março; páginas novas 100% indexadas; 2× os cliques ao Mercado Livre)', 'BLOG - Execução + dono', 'DECIDIR'),
('Qui 01/04/2027 11h', 'Análise do teste orgânico e decisão sobre a Amazon', 'BLOG - Execução + dono', 'DECIDIR'),
('Seg 06/09/2027 11h', 'Veredito dos 9 meses de orgânico', 'BLOG - Execução + dono', 'DECIDIR')]
# REPLANEJAMENTO (dono, 23/12): o que nao foi executado aparece aqui, em AMARELO, com a nova data. Ao executar, tirar da lista.
REPL=[]
def destaque():
    S.append(Paragraph('REPLANEJAMENTO (não executado na data prevista)',H2))
    linhas=[['Nova data','O que','Data anterior','Motivo']]+([list(x) for x in REPL] or [['-','Nada atrasado','-','-']])
    tb=Table([[Paragraph(str(c),C) for c in l] for l in linhas],colWidths=[105,330,80,235],repeatRows=1)
    tb.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),colors.HexColor('#FFF200')),('GRID',(0,0),(-1,-1),0.6,colors.HexColor('#B59F00')),('VALIGN',(0,0),(-1,-1),'TOP')]))
    S.append(tb)
DEC=[
('Plano de vendas (tabela acima)','Aguarda o pode do dono'),
('Fixar o post novo de boas-vindas (12 categorias) e desafixar o antigo','Só pelo app do Instagram no celular'),
('Estudo dos 10 motivos, Pinterest e melhorias antigas','Suspensos pela ordem nova; voltam só se você pedir')]
def tabela(t,cab,linhas,larg):
    S.append(Paragraph(t,H2))
    tb=Table([[Paragraph(str(c),C) for c in l] for l in [cab]+linhas],colWidths=larg,repeatRows=1)
    tb.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#E3EAF2')),('GRID',(0,0),(-1,-1),0.4,colors.HexColor('#9AA5B1')),('VALIGN',(0,0),(-1,-1),'TOP')]))
    S.append(tb)
S.append(Paragraph('<b>Gerenciamento geral:</b> José Antônio &nbsp;·&nbsp; <b>Supervisão técnica:</b> BLOG - Planejamento e mentoria técnica &nbsp;·&nbsp; <b>Execução:</b> BLOG - Execução (guia em Arqs_MD\\GUIA_CONVERSA_EXECUCAO_23-12-2026.md)',B))
destaque()
tabela('A EXECUTAR (data e horário de início)',['Quando','O que','Quem','Depende de você'],[list(x) for x in AGENDA],[105,420,105,120])
VENDAS=[
('Ter 29/12 11h','Corrigir o verificador para não abrir links de afiliado; passar os 84 Reels do Facebook para rascunho antes das 13h e soltar 1 por dia útil','BLOG - Planejamento'),
('Ter 29/12 12h','Prévia única do blog: páginas "Como escolher" no lugar das comparações, botão "Ver no Mercado Livre", 12 produtos em destaque, Volta às aulas no lugar de Natal, aviso de cookies menor','BLOG - Planejamento'),
('Ter 29/12 (10 min)','Perfil do Mercado Livre com nome Compre no Link e logo; conferir canais cadastrados e titular; fixar o post novo no Instagram','Dono'),
('Qua 30/12 11h','Publicar o lote do blog aprovado e conferir no celular','BLOG - Execução'),
('Seg 04/01 11h','Primeiro placar de vendas; Volta às aulas no início; 1 Reel por dia útil','Planejamento + Execução'),
('Ter 05/01 11h','Página "Como escolher caixa de som"','BLOG - Execução'),
('Qui 07/01 11h','2 primeiros vídeos reais (dono grava 15 min; nós editamos)','Dono + BLOG - Execução'),
('Ter 12/01 11h','Página "Como escolher air fryer"','BLOG - Execução'),
('Sex 29/01 11h','Balanço: o que trouxe visita, o que parar e o que dobrar','Planejamento + dono')]
tabela('PLANO DE VENDAS (proposta de 28/12; só começa com o "pode"; detalhes em Arqs_MD\\PLANO_VENDAS_28-12-2026.md)',['Quando','O que','Quem'],[list(x) for x in VENDAS],[105,495,150])
tabela('AGUARDANDO DECISÃO',['Assunto','Situação'],[list(x) for x in DEC],[520,230])
tabela('MANUTENÇÃO QUE SE REPETE',['Quando','O que','Quem'],[['Dia útil, a cada 30 min, 11h às 17h','Cópia de segurança do blog','Computador'],['Dia útil 11h, 14h e 17h','Atualizar páginas de categorias','Computador'],['Dia útil com atividade, 11h','Enviar "começar" à conversa Execução (aprovação do dono para iniciar)','BLOG - Planejamento (automático)'],['Ao terminar cada atividade','Atualizar este Plano Geral','BLOG - Execução'],['Toda segunda 11h e antes de cada post','Conferir os links dos anúncios no Chrome preto','BLOG - Planejamento']],[220,430,100])
doc.build(S)
os.makedirs(os.path.join(PASTA,'old_bkp'),exist_ok=True)
for f in glob.glob(os.path.join(PASTA,'PLANO_GERAL_BLOG_*.pdf')):
    if os.path.abspath(f)!=os.path.abspath(out):
        try: os.replace(f,os.path.join(PASTA,'old_bkp',os.path.basename(f)))
        except PermissionError: print('Aberto em outro programa, sai na proxima vez:',os.path.basename(f))
print('PDF:',out)
