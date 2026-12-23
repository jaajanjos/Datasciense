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
'REELS: os novos 108 vão para o Instagram e o Facebook em 3 dias úteis ou antes (dono, 22/12: ao menos 30 por rede por dia; previsto 36, fim em 29/12). Se a Meta limitar a quantidade diária, a sobra vai para o dia útil seguinte.',
'INÍCIO às 11h, em dia útil; nada executado depois das 18h, salvo exceção do dono. Sem atividade em 24/12, 25/12, 31/12, 01/01 e fins de semana.',
'Blog sem preço e sem "mais vendido/melhor/líder/garantido"; legenda termina só em comprenolink.net; aviso de afiliado. Só produto com link meli.la confirmado.',
'Cópia de segurança antes de mexer. Itens antigos do blog ficam guardados (nada apagado sem o sim do dono). Senha, termos, conta nova e gasto são só do dono; anúncio pago nunca mais.']
SIT=['Blog hoje: só os 108 anúncios novos, no guia e nas páginas de categoria (conferido em 23/12).',
'Redes: os 108 Reels publicados no Instagram e no Facebook, com legenda, sem repetido entre os 108 (conferido 23/12 às 06h30). Nada agendado na fila.',
'Continuam no ar: Reels antigos do FACEBOOK (a Meta recusa a exclusão), 1 cópia sem legenda do Reel 2 no Facebook (recusada pela Meta) e fotos antigas de novembro no Instagram.',
'Cópias espelho do projeto ainda não sincronizadas (só com o sim do dono).',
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
('22/12 23h12','Este Plano Geral refeito'),
('22/12 23h14','108 links meli.la gerados e gravados na lista (3 conferidos: levam ao produto certo)'),
('22/12 23h47','131 rascunhos, fila agendada e Reels publicados do Instagram excluídos (com o sim do dono); Facebook recusou'),
('22/12 noite','Montagem dos 108 anúncios pedida à conversa BLOG - Execução (em andamento)'),
('23/12 00h02','Vídeos antigos apagados da pasta do projeto (com a permissão do dono); os 108 novos ficaram em REELS_108'),
('23/12 00h15','Os 108 Reels conferidos um a um; 4 fotos trocadas (itens 1, 21, 54, 85) e 3 textos corrigidos (58, 73, 87). No blog, usar as fotos de REELS_108/fotos_trocadas')
,('23/12 madrugada','Blog: só os 108 publicados, por categoria; 3 categorias novas; 11 artigos e 2 páginas antigas em rascunho; conferência do site sem erro')
,('23/12 madrugada','Reels 1 a 70 publicados no Instagram e no Facebook, com legenda')
,('23/12 madrugada','Corrigidos: itens 2 a 5 sem legenda, cópia do item 2 e do item 34 no Instagram retiradas (recuperáveis)')
,('23/12 02:05','Reels 71 a 108 agendados para 11h nas duas redes (conferidos: 38 + 38, todos com legenda)')
,('23/12 06h12-06h27','A pedido do dono, os 38 agendados publicados na hora nas duas redes')
,('23/12 06h30','Conferência final: blog 108, Instagram 108 (perfil com 117 publicações) e Facebook 108, todos com legenda')
,('23/12 06h40','Bio do Instagram atualizada de 9 para 12 categorias (com o sim do dono)')
,('23/12 06h36','Post de boas-vindas com 12 categorias publicado no Instagram (aprovado pelo dono); falta fixar')
,('23/12 06h45','Página "Viu no vídeo?" publicada (comprenolink.net/viu-no-video) com os 108 e botão no início do blog; 1 Reel do Facebook com link direto para teste')
,('23/12 07h00-07h45','Link direto aprovado pelo dono: 61 Reels do Facebook já com o link do produto (48 deles também com "Veja todos os achados"). Faltam 47; a Meta pediu pausa')
,('23/12 07h15','Página "Viu no vídeo?" com texto novo e botões de categoria')
,('23/12 07h48','Quem toca no link da bio do Instagram agora cai direto na lista "Viu no vídeo?" (testado)')
,('23/12 07h55','Ida direta para a lista reforçada: vale para quem chega de dentro do Instagram ou do Facebook')
,('23/12 11h15','Página do Facebook: link e texto de apresentação apontando direto para a lista completa; 1 Reel com o link da lista na 1ª linha')
,('23/12 11h35','Reel de teste do Kit Principia COM SOM publicado só no Facebook (2º exemplar; aguardando o teste do dono; apagar um dos dois só com o sim)')
,('23/12 11h38','Teste com som aprovado pelo dono; texto trocado para "Acesse a lista aqui"')
,('23/12 10h58-11h03','Mais 5 Reels do Facebook completos (53 com as duas linhas); a Meta voltou a recusar e foi feita nova pausa'),('23/12 12h01','Facebook: 12 Reels novos no ar, com sininho suave, troca de tela limpa e link da lista na 1ª linha (dono testou e aprovou)')
,('23/12 12h24','Facebook: mais 36 Reels novos agendados na Meta (12 em 28/12, 12 em 29/12, 12 em 30/12). O envio do grupo seguinte parou em 0% e foi interrompido'),('23/12 14h08','Blog conferido: os 108 no ar, por categoria e na lista. Backup das conversas OK (14h05). Envio dos 60 Reels cancelado pelo dono antes de começar; fica para 28/12 11h')]
AGENDA=[
('Seg 28/12 11h','Facebook: enviar e agendar os 60 Reels novos que faltam (números 048 a 108, sem o 086), 12 por dia de 04/01 a 08/01','Claude','Chrome aberto'),
('Qua 30/12 11h','Conferir blog e redes após os 108','Claude','-'),
('Qua 30/12 11h','Trocar "2026" por "2027" em tudo que fala do ano: blog, Instagram e Facebook (mostrar exemplo antes; terminar até 18h)','Claude','Aprovar o exemplo'),
('Seg 04/01 11h','Definir o processo do blog em 2027; 1ª leitura de visitas e cliques','Claude + dono','Decidir'),
('Ter 05/01 11h','Canal do YouTube (dono cria e aceita os termos)','Dono + Claude','Criar o canal'),
('Seg 11/01 11h','Escolher a janela de atribuição do ML (24 h ou 7 dias)','Claude + dono','Decidir'),
('11/01 a 31/03, toda segunda 11h','Relatório da semana; trocar anúncio fora do ar','Claude','Ler'),
('Qui 01/04/2027 11h','Análise do teste orgânico e decisão sobre a Amazon','Claude + dono','DECIDIR'),
('Seg 06/09/2027 11h','Veredito dos 9 meses de orgânico','Claude + dono','DECIDIR')]
DEC=[
('Reels antigos do Facebook (sem som) repetidos com os novos','Apagar não tem volta: só com o seu sim'),
('Fixar o post novo de boas-vindas (12 categorias) e desafixar o antigo','Só pelo app do Instagram no celular'),
('Reels antigos do Facebook e cópia do Reel 2 (Power bank Baseus)','A Meta recusou pelo Business Suite: excluir pela própria Página ou liberar a permissão'),
('Plano SMART (3 páginas e 3 Stories em rascunho), estudo dos 10 motivos, Pinterest e melhorias antigas','Suspensos pela ordem nova; voltam só se você pedir')]
def tabela(t,cab,linhas,larg):
    S.append(Paragraph(t,H2))
    tb=Table([[Paragraph(str(c),C) for c in l] for l in [cab]+linhas],colWidths=larg,repeatRows=1)
    tb.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#E3EAF2')),('GRID',(0,0),(-1,-1),0.4,colors.HexColor('#9AA5B1')),('VALIGN',(0,0),(-1,-1),'TOP')]))
    S.append(tb)
S.append(Paragraph('REGRAS',H2))
for x in REGRAS: S.append(Paragraph('• '+x,B))
S.append(Paragraph('SITUAÇÃO ATUAL (23/12)',H2))
for x in SIT: S.append(Paragraph(x,B))
tabela('EXECUTADAS (22 e 23/12)',['Data e hora','O que foi feito'],[list(x) for x in FEITO],[110,640])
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
