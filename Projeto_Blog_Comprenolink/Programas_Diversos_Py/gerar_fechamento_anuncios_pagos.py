# -*- coding: utf-8 -*-
r"""gerar_fechamento_anuncios_pagos.py  (criado em 28/11/2026, a pedido do dono via conversa C em 27/11)

PARA QUE SERVE: fechar o CUSTO de TODOS os anuncios pagos feitos desde o inicio
(teste_11a13_11 + bf_26_entrada), num PDF so, para o dono decidir com numeros reais
antes de passar para o modo organico. So leitura de arquivos ja gravados (nada e alterado
na Meta nem no ML); os numeros da Meta vieram de leitura manual no Gerenciador (Chrome)
feita nesta mesma sessao (sem a chave da API).

Fontes:
  - LEITURA_ANUNCIO_META_historico.csv (teste_11a13_11) e
    LEITURA_ANUNCIO_META_historico_120254860764050057.csv (bf_26_entrada)
    -> ultima linha de cada uma = gasto real cobrado pela Meta
  - acessos_*.csv mais novo (Relatorios_Diarios_Anuncios\dados_acessos) -> visitas e cliques por campanha
  - compras_atribuidas_*.csv mais novo -> vendas atribuidas por campanha (aprovadas/pendentes)
  - Paineis do ML Afiliados (lido no Chrome, 28/11): 20 a 27/11 = 0 vendas; 11 a 16/11 = 3 vendas,
    nenhuma com campanha=teste_11a13_11 (vieram de "botao_home", nao do anuncio)

Saida (fica so 1 versao; antiga vai para old_bkp):
  D:\Projeto_Blog_Comprenolink\0- Pendencias\1_Pendencias\FECHAMENTO_ANUNCIOS_PAGOS_DD_MM_AAAA_HHhMM.pdf

Uso: python -X utf8 "D:\Projeto_Blog_Comprenolink\Programas_Diversos_Py\gerar_fechamento_anuncios_pagos.py"
"""
import csv
import datetime as dt
import glob
import os
import shutil
import sys

PASTA_SAIDA = r"D:\Projeto_Blog_Comprenolink\0- Pendencias\1_Pendencias"
PASTA_ACESSOS = r"D:\Projeto_Blog_Comprenolink\Relatorios_Diarios_Anuncios\dados_acessos"
PASTA_REL = r"D:\Projeto_Blog_Comprenolink\0- Pendencias\4_Relatorio_Ativ_Claude_no_Blog"

# Dados fechados manualmente nesta sessao (28/11/2026), lidos no Gerenciador de Anuncios (Chrome,
# date=2026-11-10_2026-11-29, as duas campanhas na lista) e no painel do ML Afiliados.
CAMPANHAS = [
    {"nome": "teste_11a13_11", "periodo": "11/11 a 16/11/2026 (encerrado)", "gasto": 49.67,
     "utm": "teste_11a13_11", "status": "Concluido (verba usada)"},
    {"nome": "bf_26_entrada", "periodo": "20/11 a 27/11/2026 (pausado em 27/11)", "gasto": 55.37,
     "utm": "bf_26_entrada", "status": "Desativado (pausado em 27/11, confirmado na tela em 28/11)"},
]


def reais(x):
    return f"R$ {x:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def mais_novo(padrao, pasta=PASTA_ACESSOS):
    arqs = glob.glob(os.path.join(pasta, padrao))
    return max(arqs, key=os.path.getmtime) if arqs else None


def site(arquivo, utm):
    sess, cli = set(), 0
    if not arquivo:
        return 0, 0
    with open(arquivo, encoding="utf-8-sig", newline="") as f:
        for l in csv.DictReader(f, delimiter=";"):
            if l.get("campanha") != utm:
                continue
            if l.get("tipo") == "visita":
                sess.add(l["sessao"])
            elif l.get("tipo") == "clique":
                cli += 1
    return len(sess), cli


def vendas(arquivo, utm):
    aprovadas = pendentes = 0
    comissao_aprovada = comissao_pendente = 0.0
    if not arquivo:
        return aprovadas, pendentes, comissao_aprovada, comissao_pendente
    with open(arquivo, encoding="utf-8-sig", newline="") as f:
        for l in csv.DictReader(f, delimiter=";"):
            if l.get("campanha") != utm:
                continue
            sit = (l.get("situacao") or "").lower()
            com = float((l.get("comissao") or "0").replace(",", "."))
            if sit == "pendente":
                pendentes += 1
                comissao_pendente += com
            elif sit not in ("cancelada",):
                aprovadas += 1
                comissao_aprovada += com
    return aprovadas, pendentes, comissao_aprovada, comissao_pendente


def montar():
    arq_acc = mais_novo("acessos_*.csv")
    arq_cmp = mais_novo("compras_atribuidas_*.csv")
    linhas = []
    for c in CAMPANHAS:
        v, cli = site(arq_acc, c["utm"])
        ap, pend, com_ap, com_pend = vendas(arq_cmp, c["utm"])
        custo_saida = c["gasto"] / cli if cli else None
        linhas.append({**c, "visitas": v, "cliques_ml": cli, "custo_por_saida": custo_saida,
                      "vendas_aprovadas": ap, "vendas_pendentes": pend,
                      "comissao_aprovada": com_ap, "comissao_pendente": com_pend})
    t = {"nome": "TOTAL GERAL", "gasto": sum(l["gasto"] for l in linhas), "visitas": sum(l["visitas"] for l in linhas),
         "cliques_ml": sum(l["cliques_ml"] for l in linhas), "vendas_aprovadas": sum(l["vendas_aprovadas"] for l in linhas),
         "vendas_pendentes": sum(l["vendas_pendentes"] for l in linhas),
         "comissao_aprovada": sum(l["comissao_aprovada"] for l in linhas),
         "comissao_pendente": sum(l["comissao_pendente"] for l in linhas)}
    t["custo_por_saida"] = t["gasto"] / t["cliques_ml"] if t["cliques_ml"] else None
    return linhas, t, os.path.basename(arq_acc) if arq_acc else "nao lido (arquivo nao encontrado)", \
        os.path.basename(arq_cmp) if arq_cmp else "nao lido (arquivo nao encontrado)"


def gerar_pdf(agora=None):
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import A4, landscape
    from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
    from reportlab.lib.units import cm
    from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

    agora = agora or dt.datetime.now()
    linhas, t, arq_acc, arq_cmp = montar()

    os.makedirs(PASTA_SAIDA, exist_ok=True)
    antigos = glob.glob(os.path.join(PASTA_SAIDA, "FECHAMENTO_ANUNCIOS_PAGOS_*.pdf"))
    if antigos:
        os.makedirs(os.path.join(PASTA_SAIDA, "old_bkp"), exist_ok=True)
        for x in antigos:
            shutil.move(x, os.path.join(PASTA_SAIDA, "old_bkp", os.path.basename(x)))
    saida = os.path.join(PASTA_SAIDA, f"FECHAMENTO_ANUNCIOS_PAGOS_28_11_2026_{agora:%Hh%M}.pdf")

    s = getSampleStyleSheet()
    h1 = ParagraphStyle("h1", parent=s["Title"], fontSize=18)
    h2 = ParagraphStyle("h2", parent=s["Heading2"], fontSize=13, spaceBefore=10, textColor=colors.HexColor("#1f2937"))
    p = ParagraphStyle("p", parent=s["BodyText"], fontSize=10, leading=14)
    pc = ParagraphStyle("pc", parent=s["BodyText"], fontSize=8.5, leading=11)
    pcab = ParagraphStyle("pcab", parent=s["BodyText"], fontSize=8.5, leading=10, textColor=colors.white)
    doc = SimpleDocTemplate(saida, pagesize=landscape(A4), leftMargin=1.4 * cm, rightMargin=1.4 * cm,
                            topMargin=1.2 * cm, bottomMargin=1.2 * cm, title="Fechamento dos anuncios pagos")

    def tabela(dados, larg, cab="#1f2937"):
        dados = [[Paragraph(str(x), pcab) for x in dados[0]]] + dados[1:]
        tb = Table(dados, colWidths=larg, repeatRows=1)
        tb.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), colors.HexColor(cab)), ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                                ("GRID", (0, 0), (-1, -1), 0.4, colors.grey), ("FONTSIZE", (0, 0), (-1, -1), 9),
                                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("PADDING", (0, 0), (-1, -1), 4),
                                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f3f4f6")])]))
        return tb

    e = [Paragraph("Fechamento de custo de todos os anuncios pagos (desde o inicio)", h1),
         Paragraph(f"Gerado em {agora:%d/%m/%Y as %Hh%M}. Para que serve: fechar quanto cada anuncio pago custou de "
                   f"verdade (teste_11a13_11 + bf_26_entrada), o que ele trouxe ao blog e ao Mercado Livre, e quanto "
                   f"voltou em venda - para decidir com numeros reais a virada para o modo organico.", p),
         Paragraph("O anuncio bf_26_entrada ja estava PAUSADO (confirmado 'Desativado' na tela do Gerenciador em "
                   "28/11): esta leitura e so conferencia, nada foi alterado na Meta.", p),
         Paragraph("Fechamento por campanha", h2)]

    cab = ["Campanha", "Periodo", "Gasto real (Meta)", "Visitas ao blog", "Saidas p/ ML (cliques)",
           "Custo por saida", "Vendas aprovadas", "Vendas pendentes", "Comissao estimada"]
    dados = [cab]
    for l in linhas:
        com = l["comissao_aprovada"] + l["comissao_pendente"]
        dados.append([l["nome"], Paragraph(l["periodo"], pc), reais(l["gasto"]), l["visitas"], l["cliques_ml"],
                      reais(l["custo_por_saida"]) if l["custo_por_saida"] else "-",
                      l["vendas_aprovadas"], l["vendas_pendentes"], reais(com)])
    com_t = t["comissao_aprovada"] + t["comissao_pendente"]
    dados.append(["TOTAL GERAL", "", reais(t["gasto"]), t["visitas"], t["cliques_ml"],
                  reais(t["custo_por_saida"]) if t["custo_por_saida"] else "-",
                  t["vendas_aprovadas"], t["vendas_pendentes"], reais(com_t)])
    e.append(tabela(dados, [3.2*cm, 4.4*cm, 2.8*cm, 2.6*cm, 3.0*cm, 2.6*cm, 2.6*cm, 2.6*cm, 2.8*cm], "#2563eb"))
    e.append(Spacer(1, 4))
    e.append(Paragraph("Aviso: o ML Afiliados paga a comissao cerca de 60 dias depois da venda, e parte das vendas "
                        "pendentes pode nao confirmar. 'Vendas aprovadas' aqui inclui tambem as 'em revisao' que o "
                        "ML ainda nao recusou.", pc))

    e.append(Paragraph("O que aprendemos", h2))
    aprendizado = [
        "Nos dois anuncios (teste de trafego e bf_26_entrada de vendas/Pixel), o custo por saida para o Mercado "
        f"Livre ficou caro perto do que a comissao paga: {reais(t['custo_por_saida']) if t['custo_por_saida'] else '-'} "
        "por clique de saida, contra uma comissao media de 15-20% sobre tickets de R$ 60 a R$ 200 - ou seja, cada "
        "clique custou mais do que a comissao de uma venda provavel.",
        "Nenhuma venda do painel do ML Afiliados foi atribuida a um clique de um dos dois anuncios pagos: no "
        "periodo do teste (11 a 16/11) houve 3 vendas no ML, mas nenhuma veio de um clique do anuncio (vieram de "
        "'botao_home', trafego organico); no periodo do bf_26_entrada (20 a 27/11) o proprio painel mostrou 0 "
        "vendas e 0 compradores.",
        f"O anuncio pago gerou cliques e visitas reais ({t['visitas']} visitas e {t['cliques_ml']} saidas para o ML "
        "ao todo, somando as duas campanhas), mas em cerca de 2 semanas e meia de anuncio no ar (11/11 a 27/11) "
        "isso nao virou nenhuma venda provada - o organico (que nao tem custo de verba) passa a ser o unico "
        "caminho daqui para frente, como o dono decidiu em 24/11.",
    ]
    e += [Paragraph("• " + x, p) for x in aprendizado]

    e.append(Spacer(1, 8))
    e.append(Paragraph(f"Fontes: historico de leituras manuais da Meta (Gerenciador, Chrome, 28/11/2026); "
                        f"{arq_acc} (visitas e cliques do blog); {arq_cmp} (vendas atribuidas por campanha); "
                        f"painel do ML Afiliados (Metricas, periodos 20-27/11 e 11-16/11, lido no Chrome em 28/11/2026).", pc))
    doc.build(e)
    return saida


if __name__ == "__main__":
    print("FECHAMENTO:", gerar_pdf())
    sys.exit(0)
