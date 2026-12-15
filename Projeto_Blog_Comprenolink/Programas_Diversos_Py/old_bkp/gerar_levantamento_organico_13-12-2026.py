# Levantamento e plano de venda orgânica (13/12/2026, pedido do dono). Uso: python -X utf8 gerar_levantamento_organico.py
import csv, os
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle, Spacer

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SAIDA = os.path.join(BASE, "0- Pendencias", "1_Pendencias", "LEVANTAMENTO_E_PLANO_VENDA_ORGANICA_13-12.pdf")
v = lambda s: float(s.replace(".", "").replace(",", "."))
with open(os.path.join(BASE, "Relatorios_Diarios_Anuncios", "vendas_afiliados", "vendas_ml_2026-11-16.csv"), encoding="utf-8-sig") as f:
    R = [r for r in csv.DictReader(f, delimiter=";") if r.get("Valor")]
brl = lambda x: ("R$ %.2f" % x).replace(".", ",")
rev = [r for r in R if r["Status"].startswith("Em")]
rec = [r for r in R if r["Status"].startswith("Recusada")]

ss = getSampleStyleSheet()
H, B, C = ss["Heading2"], ss["BodyText"], ss["BodyText"].clone("c", fontSize=8.6, leading=10.6)
def tab(linhas, larg):
    t = Table([[Paragraph(str(c), C) for c in l] for l in linhas], colWidths=larg, repeatRows=1)
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#DCE6F2")), ("GRID", (0, 0), (-1, -1), .4, colors.HexColor("#9AA5B1")), ("VALIGN", (0, 0), (-1, -1), "TOP")]))
    return t

S = [Paragraph("Venda orgânica: levantamento e plano antes da Amazon (13/12/2026)", ss["Title"])]
S += [Paragraph("1. Onde estamos (só dado medido)", H), tab([
    ["O que", "Número", "Fonte", "O que significa"],
    ["Visitas orgânicas 29/11 a 13/12", "49 (cerca de 3 por dia), 34 sem origem identificada", "rastreador do blog, 13/12 15h17", "É o gargalo: falta gente chegando. Parte do 'sem origem' pode ser teste nosso"],
    ["Cliques para o Mercado Livre", "32, em 13 visitas", "rastreador", "Quem chega clica; amostra pequena"],
    ["Origem das visitas", "Instagram 12, Facebook 2", "rastreador", "Redes trazem pouco; o Reel não tem link clicável"],
    ["Google", "1 clique e 36 aparições em 28 dias (05/11 a 02/12)", "Search Console, lido 04/12", "O Google quase não mostra o blog"],
    ["Vendas no relatório do ML", "%d registros; %d em revisão (comissão %s); %d recusadas por conta vinculada" % (len(R), len(rev), brl(sum(v(r["Comissao"]) for r in rev)), len(rec)), "vendas_ml_2026-11-16.csv (exportado 16/11)", "Compra com conta ligada à nossa não paga. Relatório desatualizado"],
], [150, 180, 140, 310])]

S += [Spacer(1, 6), Paragraph("2. O que falta (em ordem de importância)", H), tab([
    ["#", "Necessidade", "Ação", "Como saber se deu certo"],
    ["1", "Medir certo", "Exportar vendas do ML toda segunda; marcar nossos aparelhos como teste; não comprar pelos próprios links", "Relatório da semana com visitas, cliques e vendas reais"],
    ["2", "Google mostrar o blog", "Pedir indexação de cada artigo novo, conferir sitemap e páginas fora do índice; título com o nome que a pessoa procura", "Aparições e cliques no Search Console sobem"],
    ["3", "Conteúdo que responde dúvida", "Publicar artigos 5 a 10 (rascunhos prontos) e depois 2 por semana, ligando artigo, categoria e guia", "Visitas vindas do Google por artigo"],
    ["4", "Pinterest (link clicável)", "10 Pins novos por semana apontando para artigo ou guia (só grátis)", "Cliques no Pin e visitas 'pinterest' no painel"],
    ["5", "Redes com link clicável", "Cada artigo vira 1 publicação com link na Página do Facebook; link da bio do Instagram aponta para o artigo ou guia da semana", "Visitas por origem"],
    ["6", "Blog converter melhor", "Velocidade no celular, botão visível na primeira tela, 'Escolha rápida' nos artigos, tirar produto fraco", "Cliques para o ML dividido por visitas"],
    ["7", "Confiança", "Fotos e texto próprios, aviso de afiliado visível, sem preço e sem promessa", "Sem recusa; tempo no site"],
    ["8", "Preparar a Amazon (sem abrir)", "Frase oficial de associado, parágrafo na Política e Sobre, retirar sobras de Black Friday, conferir no contrato as regras (3 vendas em 180 dias: não verificado)", "Lista pronta para o dia da abertura"],
], [20, 150, 370, 240])]

S += [Spacer(1, 6), Paragraph("3. Agenda (dia útil: 11h15 e 16h15, depois da renovação do limite)", H), tab([
    ["Dia", "11h15", "16h15"],
    ["Seg 14/12", "Exportar vendas do ML; marcar aparelhos de teste; FAQ para o Google; artigo 5", "Velocidade no celular; artigos 6 e 7; pedir indexação dos artigos 1 a 7"],
    ["Ter 15/12", "Artigos 8, 9 e 10", "Página de comparação; pedir indexação"],
    ["Qua 16/12", "Tirar produtos fracos (com backup)", "10 Pins novos (kit revisado)"],
    ["Qui 17/12", "Publicação com link no Facebook (2 artigos); link da bio", "Conferir sitemap e páginas fora do índice"],
    ["Sex 18/12", "Antes x depois (Google, visitas, cliques)", "Resumo de 5 linhas; fila de Reels"],
    ["Seg 21/12", "Vendas do ML; fechamento da fase 1", "Preparar Amazon: frase, Política, Sobre (sem abrir conta)"],
    ["Ter 22/12", "2 artigos novos (temas pelo mapa de cliques)", "10 Pins; decisão com o dono"],
    ["Qua 23/12", "Botão e 'Escolha rápida' nos artigos", "Links entre artigos, categorias e guia"],
    ["28 a 30/12", "2 artigos; 10 Pins; publicação com link", "Resumo do mês e meta de janeiro"],
    ["Toda semana (janeiro)", "Seg: vendas e Search Console; ter e qui: 1 artigo", "Qua: 10 Pins; sex: resumo e ajuste"],
], [120, 330, 330])]

S += [Spacer(1, 6), Paragraph("4. Quando abrir a Amazon (proposta, o dono decide)", H),
      Paragraph("Abrir só quando houver: (1) média de 20 visitas orgânicas por dia em 14 dias; (2) pelo menos 1 venda por semana no ML por 4 semanas; (3) itens da linha 8 prontos. Revisão na 1ª segunda de cada mês. Hoje estamos em cerca de 3 visitas por dia. Não há dado para prometer prazo nem venda.", B),
      Paragraph("5. O que depende do dono", H),
      Paragraph("Digitar senhas quando pedirem; não comprar pelos próprios links; dizer quais aparelhos são seus; decidir em 22/12.", B)]
SimpleDocTemplate(SAIDA, pagesize=landscape(A4), leftMargin=26, rightMargin=26, topMargin=24, bottomMargin=24).build(S)
print(SAIDA)
