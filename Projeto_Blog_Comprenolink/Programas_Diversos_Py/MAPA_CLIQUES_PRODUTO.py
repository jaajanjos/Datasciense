# -*- coding: utf-8 -*-
r"""MAPA_CLIQUES_PRODUTO.py  (criado em 11/12/2026, conversa 1-PY / D)

PARA QUE SERVE: mostrar quais PRODUTOS do blog levam gente ao Mercado Livre (cliques), por página/categoria,
desde o início do orgânico (29/11). Base para escolher os pares da página de comparação (T2) e focar nos produtos
que atraem clique. Só leitura: não altera o blog nem os dados brutos.
Usa as mesmas regras da LEITURA_RASTREADOR_ORGANICO.py: sem campanhas pagas, sem testes (teste_rastreio*), e
rajada (sessão com 4+ cliques em 15 min) conta 1 clique. Mostra bruto e descontado.
Saída: 0- Pendencias\4_Relatorio_Ativ_Claude_no_Blog\MAPA_CLIQUES_PRODUTO_DD_MM_AAAA_HHhMM.pdf (+ .csv); 1 versão,
antigas vão para old_bkp.
Uso: python -X utf8 "D:\Projeto_Blog_Comprenolink\Programas_Diversos_Py\MAPA_CLIQUES_PRODUTO.py" [--sem-baixar] [--desde 2026-11-29]
"""
import argparse
import csv
import datetime as dt
import glob
import importlib.util
import os
import shutil
from collections import defaultdict

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

AQUI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("leitura", os.path.join(AQUI, "LEITURA_RASTREADOR_ORGANICO.py"))
L = importlib.util.module_from_spec(spec)
spec.loader.exec_module(L)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sem-baixar", action="store_true")
    ap.add_argument("--desde", default="2026-11-29")
    a = ap.parse_args()
    agora = dt.datetime.now()
    desde = dt.datetime.strptime(a.desde, "%Y-%m-%d")
    aviso, caminho = None, None
    if not a.sem_baixar:
        caminho, aviso = L.baixar()
    if not caminho:
        caminho = max(glob.glob(os.path.join(L.PASTA_ACESSOS, "acessos_*.csv")), key=os.path.getmtime)
    linhas = [l for l in L.ler(caminho) if desde <= l["_t"] <= agora]

    # cliques por produto (descontado e bruto), páginas e origens
    prod = defaultdict(lambda: {"desc": 0, "bruto": 0, "paginas": defaultdict(int), "origens": defaultdict(int)})
    visitas_pag = defaultdict(set)
    for l in linhas:
        pag = (l.get("pagina") or "").strip() or "(sem página)"
        if l.get("tipo") == "visita":
            visitas_pag[pag].add(l.get("sessao"))
            continue
        if l.get("tipo") != "clique":
            continue
        nome = (l.get("produto") or "").strip() or "(sem nome de produto)"
        p = prod[nome]
        p["bruto"] += 1
        if not l.get("_rajada"):
            p["desc"] += 1
            p["paginas"][pag] += 1
            p["origens"][l["_o"]] += 1
    ordem = sorted(prod.items(), key=lambda kv: (-kv[1]["desc"], -kv[1]["bruto"], kv[0]))
    tot_desc = sum(v["desc"] for v in prod.values())
    tot_bruto = sum(v["bruto"] for v in prod.values())
    sem_nome = prod.get("(sem nome de produto)", {"desc": 0})["desc"] if "(sem nome de produto)" in prod else 0

    # por página (categoria)
    pag_cliques = defaultdict(lambda: defaultdict(int))
    for nome, v in prod.items():
        for pg, n in v["paginas"].items():
            pag_cliques[pg][nome] += n

    os.makedirs(os.path.join(L.PASTA_REL, "old_bkp"), exist_ok=True)
    for x in glob.glob(os.path.join(L.PASTA_REL, "MAPA_CLIQUES_PRODUTO_*.*")):
        try:
            shutil.move(x, os.path.join(L.PASTA_REL, "old_bkp", os.path.basename(x)))
        except PermissionError:
            print("ATENCAO: arquivo travado:", os.path.basename(x))
    nome_arq = f"MAPA_CLIQUES_PRODUTO_{agora:%d_%m_%Y_%Hh%M}"
    with open(os.path.join(L.PASTA_REL, nome_arq + ".csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["produto", "cliques_descontados", "cliques_brutos", "paginas", "origens"])
        for nome, v in ordem:
            w.writerow([nome, v["desc"], v["bruto"],
                        " | ".join(f"{k} ({n})" for k, n in sorted(v["paginas"].items(), key=lambda x: -x[1])),
                        " | ".join(f"{k} ({n})" for k, n in sorted(v["origens"].items(), key=lambda x: -x[1]))])

    s = getSampleStyleSheet()
    p = ParagraphStyle("p", parent=s["BodyText"], fontSize=9.5, leading=13)
    h1 = ParagraphStyle("h1", parent=s["Title"], fontSize=15)
    h2 = ParagraphStyle("h2", parent=s["Heading2"], fontSize=11.5)
    cb = ParagraphStyle("cb", parent=p, fontSize=8.5, textColor=colors.white)
    c = ParagraphStyle("c", parent=p, fontSize=8, leading=10)
    est = lambda: TableStyle([("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1f2937")),
                              ("GRID", (0, 0), (-1, -1), 0.4, colors.grey), ("VALIGN", (0, 0), (-1, -1), "MIDDLE")])

    t1 = [[Paragraph(x, cb) for x in ("Produto", "Cliques (descontado)", "Brutos", "Página(s)", "Origem")]]
    for nome, v in ordem:
        t1.append([Paragraph(nome, c), Paragraph(str(v["desc"]), c), Paragraph(str(v["bruto"]), c),
                   Paragraph(", ".join(f"{k} ({n})" for k, n in sorted(v["paginas"].items(), key=lambda x: -x[1])) or "-", c),
                   Paragraph(", ".join(f"{k} ({n})" for k, n in sorted(v["origens"].items(), key=lambda x: -x[1])) or "-", c)])
    tab1 = Table(t1, colWidths=[6.0 * cm, 2.2 * cm, 1.4 * cm, 5.0 * cm, 3.6 * cm], repeatRows=1)
    tab1.setStyle(est())

    t2 = [[Paragraph(x, cb) for x in ("Página", "Visitas", "Cliques ao ML", "Produtos clicados")]]
    todas = set(visitas_pag) | set(pag_cliques)
    for pg in sorted(todas, key=lambda x: (-sum(pag_cliques[x].values()), -len(visitas_pag[x]), x)):
        n = sum(pag_cliques[pg].values())
        t2.append([Paragraph(pg, c), Paragraph(str(len(visitas_pag[pg])), c), Paragraph(str(n), c),
                   Paragraph(", ".join(f"{k} ({q})" for k, q in sorted(pag_cliques[pg].items(), key=lambda x: -x[1])) or "-", c)])
    tab2 = Table(t2, colWidths=[5.0 * cm, 1.6 * cm, 2.2 * cm, 9.4 * cm], repeatRows=1)
    tab2.setStyle(est())

    mais = [f"{n} ({v['desc']})" for n, v in ordem if v["desc"] >= 2]
    e = [Paragraph("Mapa de cliques por produto (rastreador do blog, orgânico)", h1),
         Paragraph(f"Gerado em {agora:%d/%m/%Y às %H:%M}. Período: {desde:%d/%m/%Y} a {agora:%d/%m/%Y}. "
                   f"Para que serve: saber quais produtos levam gente ao Mercado Livre, para focar neles e escolher os pares "
                   f"da página de comparação.", p),
         Paragraph("Conclusão", h2),
         Paragraph(f"No período: {tot_desc} cliques ao ML descontados ({tot_bruto} brutos), em {sum(1 for v in prod.values() if v['desc'])} "
                   f"produto(s). Produtos com 2 ou mais cliques: {', '.join(mais) if mais else 'nenhum'}. "
                   f"Sim, o rastreador separa por produto (coluna 'produto'); cliques sem nome de produto: {sem_nome}.", p),
         Paragraph("Pontos de atenção", h2),
         Paragraph("• Números pequenos: com poucos cliques por produto, a ordem pode mudar com 1 ou 2 cliques; não é tendência.", p),
         Paragraph("• Excluídos: campanhas pagas, testes (teste_rastreio*, origem teste, 127.0.0.1). Rajada (mesma sessão, 4+ cliques "
                   "em 15 min) conta 1 clique; os brutos aparecem ao lado. Dados brutos não são apagados.", p),
         Paragraph("• Clique para o ML não é venda: a venda aparece no ML Afiliados com atraso e é paga em cerca de 60 dias.", p),
         Paragraph("• Alguns nomes vêm do botão (ex.: 'Escolha rápida: um destaque de...'), não do produto em si; o nome é o que o blog grava no clique.", p),
         Spacer(1, 6), Paragraph("Cliques por produto", h2), tab1, Spacer(1, 8),
         Paragraph("Cliques por página (categoria)", h2), tab2, Spacer(1, 6)]
    if aviso:
        e.append(Paragraph("• Download: " + aviso, p))
    e.append(Paragraph(f"Fonte: rastreador do blog, arquivo {os.path.basename(caminho)}.", p))
    SimpleDocTemplate(os.path.join(L.PASTA_REL, nome_arq + ".pdf"), pagesize=A4, leftMargin=1.3 * cm, rightMargin=1.3 * cm,
                      topMargin=1.3 * cm, bottomMargin=1.3 * cm, title="Mapa de cliques por produto").build(e)
    print("PDF:", os.path.join(L.PASTA_REL, nome_arq + ".pdf"))
    print(f"RESUMO: {tot_desc} cliques descontados ({tot_bruto} brutos) desde {desde:%d/%m}; sem nome: {sem_nome}")
    for nome, v in ordem:
        print(f"  {v['desc']:>3} ({v['bruto']:>3})  {nome[:60]}  | {dict(v['paginas'])}")


if __name__ == "__main__":
    main()
