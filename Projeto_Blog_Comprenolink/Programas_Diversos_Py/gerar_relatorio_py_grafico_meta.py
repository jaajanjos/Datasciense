# -*- coding: utf-8 -*-
r"""gerar_relatorio_py_grafico_meta.py  (criado em 24/11/2026 por ordem do dono, via conversa Execução)

PARA QUE SERVE: gera o PDF diário da conversa "1- PY- Prog gerador gráfico de anúncio META - BLOG" mostrando
APENAS as atividades que esta conversa vai executar no NOVO PLANO (virada para o orgânico), em ordem de data:
Atividade (com "para que serve") | Status | Quem | Data e horário.
Regras: sem histórico do anúncio antigo; atividade concluída SAI da lista (mude o status para "Concluída" e ela
some na próxima geração); atividade nova ENTRA conforme o plano ou replanejamento. Só gerar quando houver atividade.
Uma versão só na pasta; as anteriores vão para old_bkp.
Saída: D:\Projeto_Blog_Comprenolink\0- Pendencias\4_Relatorio_Ativ_Claude_no_Blog\
       1- PY- Prog gerador grafico de anuncio META - BLOG_DD_MM_AAAA_HHhMM.pdf
Uso: python -X utf8 "D:\Projeto_Blog_Comprenolink\Programas_Diversos_Py\gerar_relatorio_py_grafico_meta.py"
"""
import datetime as dt
import glob
import os
import shutil

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

PASTA = r"D:\Projeto_Blog_Comprenolink\0- Pendencias\4_Relatorio_Ativ_Claude_no_Blog"
PREFIXO = "1- PY- Prog gerador grafico de anuncio META - BLOG"

# (data de ordenação AAAA-MM-DD HH:MM, atividade, para que serve, status, quem, data e horário[, concluída em DD/MM/AAAA])
# Status: "Pendente", "Em andamento" ou "Concluído". Concluído só depois de validado; fica no PDF NO DIA da conclusão
# (7º item = data da conclusão) e sai no dia seguinte. Cores (ordem do dono 25/11): concluído = verde claro #DCFCE7,
# status verde negrito; em andamento = amarelo #FEF08A, status âmbar negrito #A16207; pendente = sem cor.
ATIVIDADES = [
    ("2026-11-27 10:30", "Pausa da campanha bf_26_entrada: pausada em 27/11 pela conversa C (Planejamento e mentoria técnica) a pedido do dono ('pode pausar agora'), só o botão Ativado/Desativado, sem mexer em verba, arte ou pagamento",
     "parar de gastar com o anúncio sem venda", "Concluído", "Conversa C, a pedido do dono", "sex 27/11 manhã", "27/11/2026"),
    ("2026-11-28 10:00", "Fechamento do anúncio bf_26_entrada (já pausada em 27/11): somou os números finais de 20/11 a 27/11 (gasto R$ 55,37), conferiu vendas no ML Afiliados (0 vendas), confirmou na tela que segue Desativada e registrou (sem pausar de novo); fechamento de custo de TODOS os anúncios pagos (teste_11a13_11 + bf_26_entrada = R$ 105,04, 0 venda provada) em PDF à parte",
     "parar de gastar sem resultado", "Concluído", "Claude (1-PY), tarefa automática", "sáb 28/11 10:00", "28/11/2026"),
    ("2026-11-28 10:01", "Linha de base do orgânico de 16 a 28/11 (sem anúncio e sem teste), por origem, no mesmo download do fechamento: LINHA_BASE_ORGANICO_16_28_11.csv",
     "ter com o que comparar nas leituras de segunda", "Concluído", "Claude (1-PY), tarefa automática", "sáb 28/11 10:00", "28/11/2026"),
    ("2026-11-29 09:00", "Linha de confiança no topo das categorias e do guia: \"Você compra direto no site oficial do Mercado Livre...\" (no gerador, com backup e conferência)",
     "tirar o medo de golpe e fazer comprar pelo link", "Concluído", "Claude (1-PY), tarefa automática", "dom 29/11 09:00 (conferida até 09:30)", "29/11/2026"),
    ("2026-11-30 20:35", "Leitura 1 do rastreador: cliques para o ML por origem (7 dias x linha de base), contando à parte o Instagram com etiqueta da bio; resultado em 1 linha à Execução",
     "saber se o orgânico traz cliques", "Pendente", "Claude (1-PY), acionada pela Execução", "seg 30/11 20:35"),
    ("2026-11-30 21:00", "Linha semanal à Execução: o que fez, o que está pendente, o que precisa do dono",
     "o dono ler tudo num lugar só", "Pendente", "Claude (1-PY)", "toda segunda, antes das 21:00"),
    ("2026-12-03 20:35", "Leitura parcial do rastreador (meio da semana)",
     "acompanhar a tendência antes da decisão da fase 2", "Pendente", "Claude (1-PY), acionada pela Execução", "qui 03/12"),
    ("2026-12-07 20:35", "Leitura 2 do rastreador (para a decisão da fase 2: 3 Reels por dia só com uso < 60% e cliques subindo)",
     "aumentar o esforço só com evidência", "Pendente", "Claude (1-PY), acionada pela Execução", "seg 07/12 20:35"),
    ("2026-12-14 20:35", "Leitura 3 do rastreador (tendência das 3 leituras para a decisão continuar, aumentar ou reduzir)",
     "decidir com fato, não com hipótese", "Pendente", "Claude (1-PY), acionada pela Execução", "seg 14/12 20:35"),
    ("2026-12-08 20:00", "PREPARO DA FASE 1 (adiantado): mapa de cliques por PRODUTO no rastreador (confirmar se ele separa por produto; se não, propor o ajuste sem alterar o blog sem 'de acordo'); só leitura e análise, PDF curto",
     "saber quais produtos atraem clique para focar neles", "Pendente", "Claude (1-PY)", "ter 08/12 20:00"),
    ("2026-12-16 20:00", "Comparar as 3 leituras com a linha de base (16–28/11) e propor 3 faixas para o ciclo (mínimo / meta / ousada), em PDF",
     "ter metas realistas com base em fato", "Pendente", "Claude (1-PY)", "qua 16/12 20:00"),
    ("2026-12-21 20:00", "Insumos para o fechamento da fase 0 (números consolidados das leituras e do fechamento do anúncio) para a Execução",
     "fechar a fase 0 com números", "Pendente", "Claude (1-PY)", "seg 21/12 20:00"),
]
# Diretriz do dono (29/11, via Execução): atividade em todo dia útil, uma por noite (seg–sex após 20h; sáb/dom sem
# atividade), 'Uso estimado' antes e conferência depois. Leituras incluem as origens bio (utm_source=instagram&utm_medium=bio)
# e ig/social. Anúncio pago NUNCA mais: nada na conta Meta.


def concluida(a):
    return a[3].lower().startswith("conclu")


def mostrar(a, hoje):
    if not concluida(a):
        return True
    return len(a) > 6 and a[6] == hoje   # concluída fica só no dia da conclusão


def main():
    agora = dt.datetime.now()
    hoje = f"{agora:%d/%m/%Y}"
    ativas = sorted([a for a in ATIVIDADES if mostrar(a, hoje)], key=lambda a: a[0])
    os.makedirs(os.path.join(PASTA, "old_bkp"), exist_ok=True)
    travados = []
    for x in glob.glob(os.path.join(PASTA, PREFIXO + "_*.pdf")):
        try:
            shutil.move(x, os.path.join(PASTA, "old_bkp", os.path.basename(x)))
        except PermissionError:
            travados.append(os.path.basename(x))
    saida = os.path.join(PASTA, f"{PREFIXO}_{agora:%d_%m_%Y_%Hh%M}.pdf")

    s = getSampleStyleSheet()
    h1 = ParagraphStyle("h1", parent=s["Title"], fontSize=16)
    h2 = ParagraphStyle("h2", parent=s["Heading2"], fontSize=12)
    p = ParagraphStyle("p", parent=s["BodyText"], fontSize=9.5, leading=13)
    c = ParagraphStyle("c", parent=s["BodyText"], fontSize=8.5, leading=11)
    cb = ParagraphStyle("cb", parent=c, textColor=colors.white)
    doc = SimpleDocTemplate(saida, pagesize=landscape(A4), leftMargin=1.4 * cm, rightMargin=1.4 * cm,
                            topMargin=1.3 * cm, bottomMargin=1.3 * cm, title="Atividades da conversa 1-PY no novo plano")
    dados = [[Paragraph(x, cb) for x in ("Atividade", "Status", "Quem", "Data e horário")]]
    estilo = [("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1f2937")), ("GRID", (0, 0), (-1, -1), 0.4, colors.grey),
              ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("PADDING", (0, 0), (-1, -1), 4)]
    for n, a in enumerate(ativas, start=1):
        _, atv, para, st, quem, quando = a[:6]
        if concluida(a):
            st_txt = '<font color="#15803d"><b>Concluído</b></font>'
            estilo.append(("BACKGROUND", (0, n), (-1, n), colors.HexColor("#DCFCE7")))
        elif st.lower().startswith("em andamento"):
            st_txt = '<font color="#A16207"><b>Em andamento</b></font>'
            estilo.append(("BACKGROUND", (0, n), (-1, n), colors.HexColor("#FEF08A")))
        else:
            st_txt = st
        dados.append([Paragraph(f"{atv}. <b>Para que serve:</b> {para}", c), Paragraph(st_txt, c), Paragraph(quem, c), Paragraph(quando, c)])
    t = Table(dados, colWidths=[15.5 * cm, 2.4 * cm, 4.6 * cm, 4.4 * cm], repeatRows=1)
    t.setStyle(TableStyle(estilo))
    e = [Paragraph("Atividades da conversa 1- PY- Prog gerador gráfico de anúncio META - BLOG", h1),
         Paragraph(f"Atualizado em {agora:%d/%m/%Y às %H:%M}. Só as atividades que esta conversa vai executar no NOVO PLANO "
                   f"(virada para o orgânico, 29/11), em ordem de data. Verde = concluída hoje (sai amanhã); amarelo = em andamento; "
                   f"sem cor = pendente.", p),
         Spacer(1, 6), Paragraph("Atividades em ordem de data", h2), t]
    doc.build(e)
    print("PDF:", saida)
    restantes = [os.path.basename(x) for x in glob.glob(os.path.join(PASTA, PREFIXO + "_*.pdf"))]
    if travados:
        print("ATENCAO: arquivo antigo travado (aberto no app/visualizador), feche a aba e rode de novo:", ", ".join(travados))
    print("Na pasta ficou:", ", ".join(restantes))
    print("Envie ao dono como ANEXO (SendUserFile display 'attach'), nao 'render'.")


if __name__ == "__main__":
    main()
