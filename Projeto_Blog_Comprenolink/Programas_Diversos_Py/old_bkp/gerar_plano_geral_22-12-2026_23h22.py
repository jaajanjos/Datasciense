import sys, datetime, os, glob, shutil
PASTA=r'D:/Projeto_Blog_Comprenolink/0- Pendencias/1_Pendencias'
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
REGRAS=['NOVA ORDEM (dono, 22/12 ~23h): cancelado todo o trabalho com os 62/70 anúncios antigos. O blog passa a ter SOMENTE os 108 anúncios novos (lista em Arqs_CSV\\GARIMPO_ML_AFILIADOS_22-12-2026.csv), no padrão do blog.',
'REELS: os novos 108 vão para o Instagram e o Facebook, concluídos em até 10 dias úteis (previsto: 12 por rede por dia, fim em 08/01). Reels antigos não serão mais usados.',
'INÍCIO às 11h, em dia útil; nada executado depois das 18h, salvo exceção do dono. Sem atividade em 24/12, 25/12, 31/12, 01/01 e fins de semana.',
'Blog sem preço e sem "mais vendido/melhor/líder/garantido"; legenda termina só em comprenolink.net; aviso de afiliado. Só produto com link meli.la confirmado.',
'Cópia de segurança antes de mexer. Itens antigos do blog ficam guardados (nada apagado sem o sim do dono). Senha, termos, conta nova e gasto são só do dono; anúncio pago nunca mais.']
SIT=['Blog hoje: ainda os 62 anúncios antigos no ar (troca pelos 108 prevista para Qua 23/12).',
'Redes: 22/12 23h10, os Reels agendados antigos saíram da fila (35 para rascunho). Sobram 16 linhas com "falha ao publicar", que não publicam.',
'Lista dos 108 anúncios novos salva em 22/12 23h02. Links meli.la: a gerar.',
'Tarefas automáticas antigas desligadas em 22/12 23h09: Reels 10+10, conferência dos retirados, anúncios fora do ar e Plano SMART.',
'Última leitura (18/12, 7 dias): 38 visitas e 8 cliques ao Mercado Livre; pode incluir testes.']
FEITO=[
('22/12 manhã','Plano SMART: 3 páginas em rascunho e 3 Stories (agora suspensos)'),
('22/12 15h16-15h22','5 anúncios fora do ar retirados do blog e publicações correspondentes excluídas (1 recusada pela Meta)'),
('22/12 ~16h','Reels dos retirados: 24 para rascunho'),
('22/12 16h57','Reels dos antigos: 1 publicado no Instagram; 19 agendados para 23/12 (depois cancelados às 23h10)'),
('22/12 ~17h55','30 Reels com falha de produtos retirados excluídos da Agenda (com o sim do dono)'),
('22/12 17h58','Cópia de segurança feita pelo dono'),
('22/12 noite','Pesquisa na Central de Afiliados: 3.173 anúncios lidos; 108 escolhidos'),
('22/12 23h02','Lista dos 108 salva em Arqs_CSV (aprovada pelo dono)'),
('22/12 23h09','Ordem nova do dono: 4 tarefas automáticas antigas desligadas'),
('22/12 23h10','35 Reels agendados antigos movidos para rascunho (conferido: nenhum ativo na fila)'),
('22/12 23h12','Este Plano Geral refeito')]
AGENDA=[
('Qua 23/12 11h00','Gerar os 108 links meli.la e conferir se cada produto paga comissão (o que falhar é trocado por reserva)','Claude','-'),
('Qua 23/12 12h00','Montar os 108 anúncios no padrão do blog (texto, foto, selo verificável, botão), com cópia de segurança','Claude','Ver prévia de 1 exemplo'),
('Qua 23/12 14h00','Publicar no blog só os 108; os 62 antigos saem da vista (guardados); páginas de categorias atualizadas','Claude','-'),
('Qua 23/12 15h00','Gerar os Reels azul e amarelo dos primeiros 12 e agendar: 12 no Instagram + 12 no Facebook (saem até 18h)','Claude','PC ligado e Chrome lilás logado'),
('Qua 23/12 16h30','Gerar os vídeos restantes e ajustar a tarefa automática diária para os novos anúncios','Claude','-'),
('Seg 28/12 11h','Reels 13 a 24 (12 + 12)','Claude','-'),
('Ter 29/12 11h','Reels 25 a 36','Claude','-'),
('Qua 30/12 11h','Reels 37 a 48','Claude','-'),
('Seg 04/01 11h','Reels 49 a 60 | definir o processo do blog em 2027 | 1ª leitura das visitas e cliques','Claude + dono','Decidir'),
('Ter 05/01 11h','Reels 61 a 72 | canal do YouTube (dono cria e aceita os termos)','Claude + dono','Criar o canal'),
('Qua 06/01 11h','Reels 73 a 84','Claude','-'),
('Qui 07/01 11h','Reels 85 a 96','Claude','-'),
('Sex 08/01 11h','Reels 97 a 108: conclusão dos 108','Claude','-'),
('Seg 11/01 11h','Conferir no Meta e no blog se os 108 estão no ar; escolher a janela de atribuição do ML (24 h ou 7 dias)','Claude + dono','Decidir a janela'),
('11/01 a 31/03, toda segunda 11h','Relatório da semana: visitas, cliques e vendas; trocar anúncio fora do ar','Claude','Ler'),
('Qui 01/04/2027 11h','Análise do teste orgânico e decisão sobre a Amazon','Claude + dono','DECIDIR'),
('Seg 06/09/2027 11h','Veredito dos 9 meses de orgânico','Claude + dono','DECIDIR')]
DEC=[
('Excluir de vez os Reels antigos já publicados (Instagram e Facebook), os rascunhos e os vídeos antigos do computador','Aguarda o seu sim: exclusão não tem volta'),
('Plano SMART (3 páginas e 3 Stories em rascunho), estudo dos 10 motivos, Pinterest e melhorias antigas','Suspensos pela ordem nova; voltam só se você pedir')]
def tabela(t,cab,linhas,larg):
    S.append(Paragraph(t,H2))
    tb=Table([[Paragraph(str(c),C) for c in l] for l in [cab]+linhas],colWidths=larg,repeatRows=1)
    tb.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#E3EAF2')),('GRID',(0,0),(-1,-1),0.4,colors.HexColor('#9AA5B1')),('VALIGN',(0,0),(-1,-1),'TOP')]))
    S.append(tb)
S.append(Paragraph('REGRAS',H2))
for x in REGRAS: S.append(Paragraph('• '+x,B))
S.append(Paragraph('SITUAÇÃO ATUAL (22/12 noite)',H2))
for x in SIT: S.append(Paragraph(x,B))
tabela('EXECUTADAS (22/12)',['Data e hora','O que foi feito'],[list(x) for x in FEITO],[110,640])
tabela('A EXECUTAR (data e horário de início)',['Quando','O que','Quem','Depende de você'],[list(x) for x in AGENDA],[105,455,70,120])
tabela('AGUARDANDO DECISÃO',['Assunto','Situação'],[list(x) for x in DEC],[520,230])
tabela('MANUTENÇÃO QUE SE REPETE',['Quando','O que','Quem'],[['Dia útil, a cada 30 min, 11h às 17h','Cópia de segurança do blog','Computador'],['Dia útil 11h, 14h e 17h','Atualizar páginas de categorias','Computador'],['Ao terminar cada atividade','Atualizar este Plano Geral','Claude']],[220,430,100])
doc.build(S)
os.makedirs(os.path.join(PASTA,'old_bkp'),exist_ok=True)
for f in glob.glob(os.path.join(PASTA,'PLANO_GERAL_BLOG_*.pdf')):
    if os.path.abspath(f)!=os.path.abspath(out):
        try: os.replace(f,os.path.join(PASTA,'old_bkp',os.path.basename(f)))
        except PermissionError: print('Aberto em outro programa, sai na proxima vez:',os.path.basename(f))
print('PDF:',out)
