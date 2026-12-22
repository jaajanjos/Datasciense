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
REGRAS=['COTA DO CLAUDE (dono, 22/12): o trabalho é dividido em 3 blocos (11h, 13h e 15h), no máximo 2 tarefas pesadas (navegador) por dia; antes de uma pesada, conferir o uso e, se estiver alto, passar para o bloco ou dia útil seguinte.', 'REPLANEJAMENTO (dono, 22/12): o que não der certo, por qualquer motivo, volta para o próximo dia útil possível, nunca para 10 ou 20 dias depois.', 'NADA é executado depois das 18h, a partir de 22/12 (dono), salvo exceção que ele decidir.', 'INÍCIO (dono, 22/12): toda atividade começa às 11h, em dia útil; a última começa até 17h. Sem atividade em 24/12, 25/12, 31/12 e 01/01. O PLANO SMART continua (rotina automática plano-smart-manha, dia útil 11h). As rotinas antigas ficam pausadas, sem apagar. Reels agendados seguem nos horários de publicação.', 'Anúncio pago nunca mais; só orgânico. Blog sem preço e sem "mais vendido/melhor/líder"; cópia de segurança antes de mexer.', 'Senha, termos, conta nova, apagar e gasto são só do dono.', 'Desde 15/12 o Planejamento (C) gerencia e executa tudo; onde o calendário diz "Execução", quem faz é a C.', 'Computador ligado com o aplicativo aberto das 11h às 18h; não comprar pelos próprios links.', 'Plano Geral: único PDF, em 0- Pendencias\\1_Pendencias (anteriores em old_bkp). Arquivos .md em Arqs_MD e .csv em Arqs_CSV. O que for concluído vai para Arqs_MD\\HISTORICO_CONCLUIDO.md.', 'Amazon: abrir conta só quando o Planejamento avisar. Aprovado pelo dono em 13/12: terminar tudo o que for possível no orgânico, testar de 04/01 a 31/03/2027 (pode ser prorrogado) e só então decidir. Metas propostas para abrir: (1) 20 visitas orgânicas por dia em média em 14 dias; (2) pelo menos 1 venda por semana no ML por 4 semanas; (3) preparação da linha 8 pronta. Parcial no começo de cada mês. A comissão é paga cerca de 60 dias depois: decidir pelas vendas registradas. Não há dado para prometer resultado.']
SIT=['62 anúncios no guia (22/12: 144 sem visita retirados). Meta: 70. REELS 10+10 por dia útil até todos estarem no Instagram e no Facebook (6 dias úteis: 23/12 a 05/01). Feito 22/12: 10+10.', 'Reels até 10/01 (conferido 22/12): até 11/01, só em dia útil (15h40 até 01/01, 16h00 depois). PLANO SMART: lote em rascunho aguarda o seu pode. ManyChat pausado; Pinterest com o link do blog bloqueado (contestação sem resposta).', 'Leitura de 18/12 (7 dias): 38 visitas e 8 cliques ao Mercado Livre; pode incluir testes.', 'Vendas (extrato de 14/12): 5 aprovadas (R$ 27,30), 3 em revisão, 2 recusadas.', 'Próximo marco: medir o efeito das mudanças até 01/01 e iniciar o teste do orgânico em 04/01.']  # no maximo 5 linhas
PEND=[
('Qua 16/12 11h', '10 Pins novos no Pinterest. PARADO: o Pinterest bloqueia o link do blog (conferido 15/12 20h50). Só sai depois que o bloqueio for retirado. Contestação enviada 15/12; aguardando resposta por e-mail', 'Execução', 'Avisar quando chegar o e-mail do Pinterest'),
]
MINE=[
('Qua 23/12 11h', 'PINTEREST (nao esquecer): se o link continuar bloqueado, decidir juntos se insiste com o suporte ou deixa o Pinterest de lado', 'Dono + Planejamento', 'DECIDIR'),
('Qui 01/04/2027 11h', 'Analisar o teste e decidir: abrir a Amazon, prorrogar ou não', 'Junto com o Planejamento', 'Pendente'),
]
R=[
('Qua 23/12 11h30', 'REELS 10+10: 10 no Instagram e 10 no Facebook por dia útil até concluir (dias 23, 28, 29, 30/12, 04 e 05/01; vão ao ar no dia útil seguinte). Início 11h30 (tarefa reels-10-por-rede). Instagram: faltam 14 dos 62', 'C', 'Deixar o PC ligado e o Chrome logado no Meta'),
('Qua 23/12 11h', 'Conferir as 60 linhas "Falha ao publicar" dos produtos retirados, antes das 15h40', 'C', '-'),
('Qua 23/12 13h', '70 ANÚNCIOS: incluir 8 anúncios novos no blog (os que mais vendem) para entrarem na fila dos Reels', 'C', 'Confirmar o dia'),

('Qua 23/12 13h', 'Corrigir o Quadro do Dia (conta visitas de teste e mostra Google como "Direto ou site") e conferir as 10 vendas pendentes do quadro (extrato de 14/12 tem 3 em revisão)', 'C', 'Dar o ok'),
('Qua 23/12 13h', 'Corrigir a descrição interna da foto do item 212 do guia (fala em computador; a foto é da TV) e a numeração do rastreador de anúncios, que se perde quando o guia muda', 'C', '-'),
('Seg 04/01/2027 11h', 'Definir com o dono o processo do blog para o ano todo (tarefa definir-processo-blog-2027)', 'Dono + C', 'DECIDIR'),
('22/12 a 11/01', 'Reels saem sozinhos. NOVO HORÁRIO (dono, 22/12): até 01/01 às 15h40; a partir de 04/01 às 16h00 (os que vieram de 02 e 03/01 saem 04/01 às 15h40). Fim de semana não publica: vai para o 1º dia útil (26-27/12 em 28/12; 09-10/01 em 11/01). Feito e conferido em 22/12; a partir de 04/01/2027 sempre às 16h00. Nada à noite', 'Automático (Meta)', '-'),
('Ter 05/01/2027 11h', 'YouTube Shorts: você cria o canal e aceita os termos (eu te guio); em seguida eu publico os mesmos Reels (conferir antes as regras de link na descrição)', 'Claude', 'Criar o canal e aceitar os termos'),
('Qua 23/12 11h', 'PLANO SMART: lote pronto em 22/12 (3 páginas em rascunho + 3 Stories). Prévia: tecnicas_tarde\\lote_smart_22-12-2026\\ABRIR_PREVIA_DO_LOTE.html; publicar e agendar depois do pode. Se apertar, publicar Seg 28/12 com calma (não forçar antes do Natal)', 'C', 'Dar 1 pode para o lote'),
('Qua 23/12 11h', 'Item 44 do guia: o texto diz Whey 2 kg, mas o anúncio é um kit (whey, creatina, BCAA e coqueteleira). Corrigir o texto?', 'C', 'DECIDIR'),
('Seg 11/01/2027', 'Central de Afiliados ML: escolher a janela de atribuição (24 horas ou 7 dias), opção nova a partir desta data', 'C + dono', 'DECIDIR'),
('Qua 23/12 13h', 'DADOS LIMPOS (ajuste 21/12, só leitura): conferir se a leitura separa certo Google e Direto e tirar os 14 cliques do celular de 18/12, antes da comparação de 04/01. O conserto do Quadro do Dia continua esperando o seu ok', 'C', '-'),
('Seg 28/12 11h', 'PLANO SMART: leitura dos cliques nas páginas novas e ajustes técnicos', 'C', '-'),
('Sex 08/01 11h', 'PLANO SMART: marco de 14 dias (relatório e recomendação)', 'C', 'Decidir: seguir, ajustar ou reverter'),
('11/01 a 31/03/2027, toda semana', 'PLANO SMART: lote semanal = 1 página de decisão + Stories (academia/suplementos, volta às aulas)', 'C', '1 pode por semana'),
('Qua 23/12 11h', 'Decidir sobre os destaques e a expansão (ficou de 22/12; tarefa automática pausada)', 'C', 'DECIDIR'),
('Qua 23/12 15h', 'Botão visível e "Escolha rápida" nos artigos | Bing: sitemap e aviso de artigo novo (se o dia apertar, passa para Seg 28/12: prioridade é o PLANO SMART)', 'Execução', '-'),
('Seg 28/12 13h', 'Links entre artigos, categorias e guia | marcação para o Google (perguntas e lista de produtos) (se o dia apertar, passa para Seg 28/12)', 'Execução', '-'),
('Ter 29/12 13h', '2 artigos novos', 'Execução', '-'),
('Ter 29/12 11h', 'REELS depois de 10/01: preparar os próximos e mostrar um exemplo; agendar para não haver dia útil sem publicação a partir de 12/01', 'C', 'Aprovar o exemplo'),
('Ter 29/12 11h', 'Pins CONGELADOS (ajuste 21/12): o link do blog segue bloqueado no Pinterest; o horário vai para as páginas de decisão do PLANO SMART', 'C', '-'),
('Qua 30/12 11h', 'Publicação com link no Facebook | resumo do mês e meta de janeiro', 'Execução', 'Ler'),
('Seg 28/12 15h', 'ESTUDO DOS 10 MOTIVOS (pedido do dono 17/12): preparar o quadro de diagnostico e guardar os numeros de dezembro como ponto de partida', 'Execução', '-'),
('04/01 a 31/03/2027, toda segunda 11h', 'TESTE do orgânico (prorrogável): vendas do ML e Google', 'Execução', '-'),
('04/01 a 31/03/2027, terça e quinta 11h', 'TESTE: 1 artigo novo por dia desses', 'Execução', '-'),
('28/12 em diante, toda segunda 11h', 'Relatório geral da semana (tarefa automática pausada: a C faz)', 'C', 'Ler'),
('Seg 04/01 11h', 'Comparar visitas e cliques antes e depois das mudanças de 18/12 (14 dias, sem os testes)', 'C', '-'),
('04/01 a 31/03/2027, quarta 11h', 'TESTE: 10 Pins novos. CONGELADO até o Pinterest liberar o link (ajuste 21/12)', 'Execução', '-'),
('04/01 a 31/03/2027, sexta 11h', 'TESTE: resumo da semana e ajuste', 'Execução', 'Ler'),
('Seg 04/01 11h', 'ESTUDO 1: motivos 1, 3, 9 e 10 e arvore A-D (onde esta o gargalo: visitas, cliques, vendas, comissao) (visitas por dia, posicao no Google, paginas indexadas, velocidade no celular, rotina de medicao)', 'Execução', '-'),
('Ter 05/01 11h', 'ESTUDO 2: motivos 2, 4, 5, 8 e 11 (comissao media por venda) (buscas do Google, nota de cada artigo, cliques por produto, foco por categoria)', 'Execução', '-'),
('Qua 06/01 11h', 'ESTUDO 3: motivos 6 e 7 (anuncios fortes entre os mais clicados, botao e links no celular)', 'Execução', '-'),
('Qui 07/01 11h', 'ESTUDO: quadro final com semaforo (verde/amarelo/vermelho) e os 3 ajustes prioritarios', 'Planejamento', 'APROVAR os ajustes'),
('Seg 11/01 11h', 'ESTUDO: executar os 3 ajustes aprovados, anotando o antes | 25/01 e 01/02: reler e comparar (depois)', 'Execução', '-'),
('Seg 11/01 11h', 'Reavaliar os produtos sem clique (combinado em 15/12: a partir de 10/01); nada é apagado', 'C', 'Aprovar o que sair'),
('Qua 23/12 11h', 'Alinhar a meta do painel (2% de venda, R$ 10) com a do plano (6%, R$ 13)', 'C', 'Decidir'),
('Ter 29/12 15h', 'Plano para melhorar as artes', 'Execução', 'Aprovar'),
('Qua 30/12 13h', 'Caixa de busca de produtos na página inicial e no guia', 'C', 'Aprovar o exemplo'),
('Qua 30/12 15h', 'Guia mais curto: destaques por categoria com link para a página da categoria, sem apagar produtos', 'C', 'Aprovar o exemplo'),
('01/02, 01/03 e 01/04/2027 11h', 'Parcial do mês do teste (01/04 = análise final)', 'Planejamento', 'Em abril: decidir sobre a Amazon'),
('Seg 06/09/2027 11h', 'VEREDITO dos 9 meses de organico (relato do dono, 17/12: rever a estrategia se nao houver resultado): decidir com os dados do estudo', 'Planejamento', 'DECIDIR'),
('Ter 30/11/2027 11h', '12 MESES de organico: reavaliar se o modelo continua (relato do dono, 17/12)', 'Planejamento', 'DECIDIR'),
]
assert len(SIT)<=5
def tabela(t,cab,linhas,larg):
    S.append(Paragraph(t,H2))
    tb=Table([[Paragraph(str(c),C) for c in l] for l in [cab]+linhas],colWidths=larg,repeatRows=1)
    tb.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#E3EAF2')),('GRID',(0,0),(-1,-1),0.4,colors.HexColor('#9AA5B1')),('VALIGN',(0,0),(-1,-1),'TOP')]))
    S.append(tb)
S.append(Paragraph('REGRAS FIXAS',H2))
for x in REGRAS: S.append(Paragraph('• '+x,B))
S.append(Paragraph('SITUAÇÃO ATUAL (22/12)',H2))
for x in SIT: S.append(Paragraph(x,B))
from reportlab.platypus import PageBreak
S.append(PageBreak())
tabela('REELS 10 NO INSTAGRAM + 10 NO FACEBOOK ATÉ CONCLUIR OS 70 (dono, 22/12)',['Dia útil','Início da atividade','Preparo e agendo','Vai ao ar (horário)'],[['Hoje, Ter 22/12', 'tarde', 'FEITO: 10 + 10', 'Qua 23/12, 11h00 às 17h00 (1 saiu em 22/12)'], ['1º: Qua 23/12', '11h30', '10 + 10', 'Seg 28/12, 11h às 17h'], ['2º: Seg 28/12', '11h30', '10 + 10', 'Ter 29/12, 11h às 17h'], ['3º: Ter 29/12', '11h30', '10 + 10', 'Qua 30/12, 11h às 17h'], ['4º: Qua 30/12', '11h30', '10 + 10', 'Seg 04/01, 11h às 17h'], ['5º: Seg 04/01', '11h30', 'o que faltar', 'Ter 05/01, 11h às 17h'], ['6º: Ter 05/01', '11h30', 'sobra e anúncios novos', 'Qua 06/01, 11h às 17h']],[140,120,200,290])
for x in ['Instagram: dos 62 anúncios atuais faltavam 14 depois de 22/12. Facebook: a tarefa confere na Agenda do Meta antes de cada lote.','VÍDEOS PRONTOS (22/12): 62 de 62, com legenda, em Planejamentos\\Andamento\\Divugação_WhastsApp_Instagram\\REELS_NOVO_BLOG\\23_TROCA_22-12 (uma pasta por anúncio). Nos dias planejados é só agendar.','Para chegar a 70 faltam 8 anúncios novos no blog (dia a confirmar); sem eles os Reels param em 62.','Sem atividade em 24/12, 25/12, 31/12, 01/01 e fins de semana. Início: 11h30 (o aplicativo pode atrasar alguns minutos). Publicações a cada 40 min. Tarefa automática: reels-10-por-rede (PC ligado, app aberto, Chrome logado no Meta).']: S.append(Paragraph('• '+x,B))
# UMA LISTA SO (dono, 20/12: pendencia e atividade a executar sao a mesma coisa). PEND = sem data (parado/sem pressa) ou a confirmar
def _quem(q): return 'Claude' if q in ('Execução','Planejamento','C') else q
_datados=list(R)+[x for x in PEND if x[1].startswith('Confirmar:')]+[m and (m[0],'Pinterest: se o link continuar bloqueado, decidir se insiste com o suporte ou deixa o Pinterest de lado','C','DECIDIR') for m in MINE if m[1].startswith('PINTEREST')]
import re as _re
def _ordem(r):
    q=r[0]; m=_re.search(r'(\d\d)/(\d\d)',q); d,mes=int(m[1]),int(m[2]); y=_re.search(r'/(20\d\d)',q); h=_re.search(r'(\d{1,2})h(\d\d)?',q)
    return (int(y[1]) if y else (2026 if mes==12 else 2027),mes,d,int(h[1]) if h else 0,int(h[2] or 0) if h else 0)
_parados=[('Parado desde 16/12' if x[0].startswith('Qua 16/12') else x[0],)+tuple(x[1:]) for x in PEND if not x[1].startswith('Confirmar:')]
_tudo=sorted(_datados,key=_ordem)+_parados
tabela('TUDO O QUE FALTA FAZER (PENDÊNCIAS)',['Quando','O que','Quem','O que depende de você'],[[x[0],x[1],_quem(x[2]),x[3]] for x in _tudo],[95,460,70,125])
S.append(Paragraph('MANUTENÇÃO QUE SE REPETE',H2))
manut=[['Quando','O que é','Para que serve','Quem'],
['Dia útil, a cada 30 minutos, das 11h às 17h','Cópia de segurança do blog','Recuperar o site se algo der errado','Automático (computador)'],
['Dia útil, 11h, 14h e 17h','Atualizar as páginas de categorias','Categorias iguais ao guia','Automático (computador)'],
['Só dia útil: até 01/01 às 15h40; depois às 16h00','Reels agendados publicam sozinhos','Manter o perfil ativo','Automático (Meta)'],
['Dia útil 11h','Conferir os Reels do dia (Pins congelados até o Pinterest liberar o link)','Achar erro cedo','Execução'],
['Quando rodar o menu','Conferir os anúncios no Mercado Livre, trocar os fora do ar e gerar o painel','Não perder clique em link morto','Você ou Execução'],
['Toda segunda 11h','Relatório geral','Saber o que foi feito e o que falta','Claude'],
['Toda sexta (junto com o resumo da semana)','Organizar a memória do Claude: juntar repetidas e arquivar o que venceu, sem apagar','Menos chance de erro por excesso de informação','Claude'],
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
# PLANO SMART aprovado pelo dono em 21/12/2026 (impresso no final por pedido do dono). Arquivo: Arqs_MD\PLANO_SMART_PRIMEIRA_VENDA_21-12-2026.md
S.append(Paragraph('PLANO SMART: PRIMEIRA VENDA NO MERCADO LIVRE (aprovado em 21/12/2026)',H2))
S.append(Paragraph('Base: engenharia reversa e diagnóstico de 21/12 (100 visitas em 3 semanas, 34 cliques ao ML = 34%, Google 5 visitas/semana, 0 vendas). O clique já está bom; faltam visitantes com intenção de compra e um caminho mais curto até o anúncio.',B))
tabela('S: Específico',['#','Frente','Quem executa'],[
['1','Verificar o Search Console pela sessão do Chrome lilás','Claude (dono só faz login se a sessão pedir)'],
['2','Páginas de decisão: temas pela busca real, molde das 11 comparações, em rascunho','Claude'],
['3','Investigar link direto ao anúncio (hoje o meli.la abre o perfil social)','Claude'],
['4','Botão "Ver preço e frete no Mercado Livre" + selo verificável (Full, Loja oficial, MercadoLíder, Frete grátis), só nas páginas novas','Claude (com backup)'],
['5','Stories/Reels azul e amarelo apontando para cada página nova','Claude (publica após o "pode" do dono)']],[25,505,220])
tabela('M: Mensurável',['Indicador','Hoje','08/01/2027','31/03/2027'],[
['Search Console','Verificado: 8 cliques e 158 aparições (26/10 a 20/12)','Verificado + 1ª leitura','Leitura mensal'],
['Visitas do Google por semana','5','10','50'],
['Páginas de decisão novas','0','3','15'],
['Cliques reais ao ML','34 em 3 semanas','Igual ou maior','3 vezes'],
['Vendas (Central de Afiliados)','0','-','1ª venda até 31/01; 5 a 10 por mês em março']],[200,150,150,250])
S.append(Paragraph('Fontes: rastreador (snippet id 5), Search Console e Central de Afiliados ML.',B))
S.append(Paragraph('A: Atingível',H2))
for x in ['Reaproveita o que existe: gerenciar_blog.py, classes cnl-*, backups automáticos.','Não mexe nas tarefas de 30 min e 3 h, nos 212 itens nem nas 9 categorias.','Nada pago e sem Amazon.']: S.append(Paragraph('• '+x,B))
S.append(Paragraph('R: Relevante',H2))
S.append(Paragraph('Toda ação precisa responder SIM a: "isso leva alguém que já quer comprar até o produto?"',B))
tabela('T: Prazo (só dias úteis)',['Quando','O quê','Dono'],[
['Ter 22/12 (FEITO)','Search Console, 3 temas, link direto','-'],
['Ter 22/12 (FEITO)','3 páginas em rascunho, Stories, botão e selo','-'],
['Qua 23/12 11h','Mostrar o lote com prévia; publicar e agendar depois do pode (se apertar: Seg 28/12)','1 "pode"'],
['Seg 28/12','Dados limpos: Google x Direto e tirar os cliques do celular de 18/12 (só leitura)','-'],
['Qui 24 e Sex 25/12','Pausa (Natal)','-'],
['Seg 28/12','Leitura dos cliques e ajustes','-'],
['Seg 04/01','1ª leitura do Search Console + antes/depois de 18/12','-'],
['Sex 08/01','Marco de 14 dias: relatório e recomendação','Decidir'],
['11/01 a 31/03','1 página de decisão + Stories por semana','1 "pode" por semana'],
['Qui 01/04/2027','Análise final do teste orgânico','Decidir']],[120,480,150])
S.append(Paragraph('Ajustes aprovados em 21/12 (sugestão do especialista, com a análise do Claude)',H2))
for x in ['Pins congelados até o Pinterest liberar o link; o horário vai para as páginas de decisão. YouTube continua em 05/01 (depende do dono).','Dados limpos antes de 28/12: Search Console mede o Google na fonte; conferir Google x Direto na leitura e tirar os cliques do celular de 18/12. Conserto do Quadro do Dia segue esperando o ok do dono.','Se 22 e 23/12 apertarem, Pins e Bing saem primeiro. As páginas não são forçadas antes do Natal: se preciso, publicar em 28/12 com calma.']: S.append(Paragraph('• '+x,B))
S.append(Paragraph('Regras do plano',H2))
for x in ['Backup em old_bkp antes de editar; nada é apagado.','Código e arquivos do projeto: Claude executa com backup e informa.','Conteúdo público novo só sai depois do "pode" do lote.','Sem preço; sem "melhor", "mais vendido", "líder" ou "garantido"; legenda termina só em comprenolink.net.','Senha, login, "Autorizar" e termos são sempre do dono.']: S.append(Paragraph('• '+x,B))
doc.build(S)
os.makedirs(os.path.join(PASTA,'old_bkp'),exist_ok=True)
for f in glob.glob(os.path.join(PASTA,'PLANO_GERAL_BLOG_*.pdf')):
    if os.path.abspath(f)!=os.path.abspath(out):
        try: os.replace(f,os.path.join(PASTA,'old_bkp',os.path.basename(f)))
        except PermissionError: print('Aberto em outro programa, sai na proxima vez:',os.path.basename(f))
print('PDF:',out)
