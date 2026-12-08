# -*- coding: utf-8 -*-
r"""LEITURA_RASTREADOR_ORGANICO.py  (criado em 30/11/2026, conversa 1-PY / D)

PARA QUE SERVE: leitura do orgânico (sem anúncio pago) no rastreador do blog. Baixa os acessos agora, separa por
origem (Instagram com etiqueta da bio, Instagram/social sem etiqueta, Facebook, Google/busca, Direto, Outros) e
compara os últimos 7 dias com os 7 anteriores e com a linha de base de 16 a 28/11 (média por dia).
Conta: visitas (sessões distintas), visitantes únicos e cliques para o Mercado Livre (tipo = clique).
Exclui: campanhas pagas (bf_26_entrada, teste_11a13_11, meio paid/cpc) e testes (teste_rastreio*, origem teste, 127.0.0.1).
Rajada (autorizado pelo dono via C, 07/12): sessão com 4+ cliques ao ML em 15 min conta só 1 clique; o PDF mostra bruto e descontado.
Horário: criado_em está em UTC; Brasília = -3 h.
Saída: 0- Pendencias\4_Relatorio_Ativ_Claude_no_Blog\LEITURA_ORGANICO_DD_MM_AAAA_HHhMM.pdf (+ .csv); 1 versão,
antigas vão para old_bkp.
Uso: python -X utf8 "D:\Projeto_Blog_Comprenolink\Programas_Diversos_Py\LEITURA_RASTREADOR_ORGANICO.py" [--titulo "Leitura 1"] [--sem-baixar]
"""
import argparse
import csv
import datetime as dt
import glob
import importlib.util
import json
import os
import shutil
from collections import defaultdict

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

BASE = r"D:\Projeto_Blog_Comprenolink"
PASTA_REL = os.path.join(BASE, r"0- Pendencias\4_Relatorio_Ativ_Claude_no_Blog")
PASTA_ACESSOS = os.path.join(BASE, r"Relatorios_Diarios_Anuncios\dados_acessos")
PROG_ACESSOS = os.path.join(BASE, r"Relatorios_Diarios_Anuncios\programas_fontes_python\3_relatorio_acessos_anuncios.py")
LINHA_BASE = os.path.join(PASTA_REL, "LINHA_BASE_ORGANICO_16_28_11.csv")
DIAS_BASE = 13  # 16 a 28/11
PAGAS = {"bf_26_entrada", "teste_11a13_11"}
TESTES = ("teste_rastreio",)  # prefixo: pega teste_rastreio_07_12 etc.
RAJADA_N, RAJADA_MIN = 4, 15  # 4+ cliques da mesma sessão em 15 min = rajada
ORDEM = ["Instagram (bio)", "Instagram (ManyChat)", "Pinterest","Instagram/social (sem etiqueta)", "Facebook", "Google/busca", "Direto", "Outros"]


def baixar(dias=45):
    try:
        spec = importlib.util.spec_from_file_location("relatorio_acessos", PROG_ACESSOS)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        with open(mod.CONFIG, encoding="utf-8") as fh:
            cfg = json.load(fh)
        cfg.setdefault("site", mod.SITE_PADRAO)
        return mod.salvar_copia(mod.baixar_dados(cfg, dias)), None
    except (Exception, SystemExit) as e:
        return None, f"não consegui baixar agora ({e}); usei o arquivo mais novo da pasta"


def origem(l):
    o, m, c = (l.get("origem") or "").lower(), (l.get("meio") or "").lower(), (l.get("campanha") or "").lower()
    r, a = (l.get("referencia") or "").lower(), (l.get("app") or "").lower()
    tudo = " ".join((o, m, r, a))
    if m == "manychat":  # ManyChat "Comente BLOG" (desde 04/12, ordem do dono via C 03/12)
        return "Instagram (ManyChat)"
    if o == "pinterest" or "pinterest" in tudo or "pin.it" in r:  # Pins a partir de 14/12
        return "Pinterest"
    if m == "bio" or c == "organico_reels":
        return "Instagram (bio)"
    if "instagram" in tudo or o in ("ig", "social") or m == "social" or "threads" in tudo:
        return "Instagram/social (sem etiqueta)"
    if "facebook" in tudo or o in ("fb", "meta") or "fb." in r:
        return "Facebook"
    if any(x in tudo for x in ("google", "bing", "yahoo", "duckduckgo", "busca", "organic")):
        return "Google/busca"
    if not (o or m or c or r or a):
        return "Direto"
    return "Outros"


def ler(caminho):
    linhas = []
    with open(caminho, encoding="utf-8-sig", newline="") as f:
        for l in csv.DictReader(f, delimiter=";"):
            c, m = (l.get("campanha") or "").lower(), (l.get("meio") or "").lower()
            if c in PAGAS or m in ("paid", "cpc", "ppc") or c.startswith(TESTES) or (l.get("origem") or "").lower() == "teste" or "127.0.0.1" in (l.get("referencia") or ""):
                continue
            l["_t"] = dt.datetime.strptime(l["criado_em"], "%Y-%m-%d %H:%M:%S") - dt.timedelta(hours=3)
            l["_o"] = origem(l)
            linhas.append(l)
    marcar_rajadas(linhas)
    return linhas


def marcar_rajadas(linhas):
    """Sessão com RAJADA_N+ cliques em RAJADA_MIN min: só o 1º clique conta (os demais ficam com _rajada=True)."""
    por_sessao = defaultdict(list)
    for l in linhas:
        l["_rajada"] = False
        if l.get("tipo") == "clique":
            por_sessao[l.get("sessao")].append(l)
    janela = dt.timedelta(minutes=RAJADA_MIN)
    for cl in por_sessao.values():
        cl.sort(key=lambda x: x["_t"])
        if any(cl[i + RAJADA_N - 1]["_t"] - cl[i]["_t"] <= janela for i in range(len(cl) - RAJADA_N + 1)):
            for x in cl[1:]:
                x["_rajada"] = True


def somar(linhas, ini, fim):
    s = defaultdict(lambda: [set(), set(), 0, 0])
    for l in linhas:
        if ini <= l["_t"] < fim:
            x = s[l["_o"]]
            x[0].add(l.get("sessao")); x[1].add(l.get("visitante"))
            if l.get("tipo") == "clique":
                x[3] += 1
                if not l.get("_rajada"):
                    x[2] += 1
    return {k: (len(v[0]), len(v[1]), v[2], v[3]) for k, v in s.items()}


def base_por_dia():
    b = defaultdict(lambda: [0, 0])
    if os.path.exists(LINHA_BASE):
        with open(LINHA_BASE, encoding="utf-8-sig") as f:
            for l in csv.DictReader(f, delimiter=";"):
                o = l["origem"].replace("Instagram (sem etiqueta)", "Instagram/social (sem etiqueta)")
                b[o][0] += int(l["visitas"]); b[o][1] += int(l["cliques_ml"])
    return b


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--titulo", default="Leitura do orgânico")
    ap.add_argument("--sem-baixar", action="store_true")
    a = ap.parse_args()
    agora = dt.datetime.now()
    aviso = None
    caminho = None
    if not a.sem_baixar:
        caminho, aviso = baixar()
    if not caminho:
        caminho = max(glob.glob(os.path.join(PASTA_ACESSOS, "acessos_*.csv")), key=os.path.getmtime)
    linhas = ler(caminho)
    hoje0 = agora.replace(hour=0, minute=0, second=0, microsecond=0)
    fim = agora
    ini7 = hoje0 - dt.timedelta(days=6)          # últimos 7 dias, contando hoje
    ini14 = ini7 - dt.timedelta(days=7)
    organico_ini = dt.datetime(2026, 11, 29)
    u7, a7 = somar(linhas, ini7, fim), somar(linhas, ini14, ini7)
    desde = somar(linhas, organico_ini, fim)
    dias_desde = max((agora - organico_ini).total_seconds() / 86400, 0.01)
    base = base_por_dia()

    tab = [["Origem", "Visitas 7d", "Cliques ML 7d", "Cliques ML 7d ant.", "Base/dia (cliques)", "Desde 29/11: visitas / cliques"]]
    tot = [0, 0, 0, 0.0, 0, 0]
    bruto7 = bruto_desde = 0
    linhas_csv = []
    for o in ORDEM:
        v7, _, c7, b7 = u7.get(o, (0, 0, 0, 0)); _, _, ca, _ = a7.get(o, (0, 0, 0, 0))
        bruto7 += b7
        bd = base.get(o, [0, 0])[1] / DIAS_BASE
        vd, _, cd, bd_ = desde.get(o, (0, 0, 0, 0))
        bruto_desde += bd_
        tab.append([o, v7, c7, ca, f"{bd:.2f}", f"{vd} / {cd}"])
        linhas_csv.append([o, v7, c7, ca, f"{bd:.2f}", vd, cd])
        for i, val in enumerate((v7, c7, ca, bd, vd, cd)):
            tot[i] += val
    tab.append(["TOTAL", tot[0], tot[1], tot[2], f"{tot[3]:.2f}", f"{tot[4]} / {tot[5]}"])
    cliques_dia_atual = tot[5] / dias_desde
    tendencia = "SUBINDO" if tot[1] > tot[2] else ("IGUAL" if tot[1] == tot[2] else "CAINDO")
    if dias_desde < 7:  # regra do dono (30/11): menos de 7 dias de orgânico = marco zero, não tendência
        tendencia = f"MARCO ZERO (só {dias_desde:.0f} dia(s) de orgânico; ainda não é tendência)"
    bio_v, _, bio_c, _ = u7.get("Instagram (bio)", (0, 0, 0, 0))
    sess_raj = {l.get("sessao") for l in linhas if l.get("_rajada") and l["_t"] >= ini7}
    txt_raj = (f"Cliques BRUTOS nos 7 dias: {bruto7} (desde 29/11: {bruto_desde}); DESCONTADOS de rajada: {tot[1]} "
               f"(desde 29/11: {tot[5]}). Sessões com rajada nos 7 dias: {len(sess_raj)}.")

    os.makedirs(os.path.join(PASTA_REL, "old_bkp"), exist_ok=True)
    for x in glob.glob(os.path.join(PASTA_REL, "LEITURA_ORGANICO_*.*")):
        try:
            shutil.move(x, os.path.join(PASTA_REL, "old_bkp", os.path.basename(x)))
        except PermissionError:
            print("ATENCAO: arquivo travado:", os.path.basename(x))
    nome = f"LEITURA_ORGANICO_{agora:%d_%m_%Y_%Hh%M}"
    with open(os.path.join(PASTA_REL, nome + ".csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["origem", "visitas_7d", "cliques_ml_7d", "cliques_ml_7d_anteriores", "base_cliques_por_dia", "visitas_desde_29_11", "cliques_desde_29_11"])
        w.writerows(linhas_csv)

    s = getSampleStyleSheet()
    p = ParagraphStyle("p", parent=s["BodyText"], fontSize=9.5, leading=13)
    h1 = ParagraphStyle("h1", parent=s["Title"], fontSize=15)
    h2 = ParagraphStyle("h2", parent=s["Heading2"], fontSize=11.5)
    cb = ParagraphStyle("cb", parent=p, fontSize=8.5, textColor=colors.white)
    c = ParagraphStyle("c", parent=p, fontSize=8.5, leading=11)
    doc = SimpleDocTemplate(os.path.join(PASTA_REL, nome + ".pdf"), pagesize=A4, leftMargin=1.4 * cm, rightMargin=1.4 * cm,
                            topMargin=1.3 * cm, bottomMargin=1.3 * cm, title=a.titulo)
    dados = [[Paragraph(str(x), cb) for x in tab[0]]] + [[Paragraph(str(x), c) for x in r] for r in tab[1:]]
    t = Table(dados, colWidths=[4.6 * cm, 2.1 * cm, 2.3 * cm, 2.6 * cm, 2.6 * cm, 3.8 * cm], repeatRows=1)
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1f2937")), ("GRID", (0, 0), (-1, -1), 0.4, colors.grey),
                           ("BACKGROUND", (0, -1), (-1, -1), colors.HexColor("#e5e7eb")), ("VALIGN", (0, 0), (-1, -1), "MIDDLE")]))
    e = [Paragraph(f"{a.titulo} do rastreador do blog (orgânico, sem anúncio pago)", h1),
         Paragraph(f"Gerada em {agora:%d/%m/%Y às %H:%M}. Para que serve: saber se o orgânico (Reels, bio, busca) está trazendo "
                   f"cliques para o Mercado Livre, comparando com a semana anterior e com a linha de base de 16 a 28/11.", p),
         Spacer(1, 6), Paragraph("Cliques para o Mercado Livre por origem", h2), t, Spacer(1, 8),
         Paragraph("Conclusão", h2),
         Paragraph(f"Últimos 7 dias ({ini7:%d/%m} a {agora:%d/%m}): {tot[0]} visitas e {tot[1]} cliques para o ML; nos 7 dias anteriores, "
                   f"{tot[2]} cliques. Tendência: <b>{tendencia}</b>. Desde o início do orgânico (29/11): {tot[4]} visitas e {tot[5]} cliques "
                   f"(~{cliques_dia_atual:.1f} cliques/dia) contra {tot[3]:.2f} cliques/dia na linha de base. "
                   f"Link da bio (etiquetado) nos 7 dias: {bio_v} visitas e {bio_c} cliques.", p),
         Paragraph(txt_raj, p),
         Paragraph("Pontos de atenção", h2),
         Paragraph("• O orgânico começou em 29/11. Leitura com menos de 7 dias de orgânico é MARCO ZERO (ponto de partida), não "
                   "tendência; a tendência sai da comparação das leituras de 07/12 e 14/12 com este marco.", p),
         Paragraph("• Regra: só dado e fonte (rastreador do blog, arquivo citado abaixo); o que o dado não mostra fica como "
                   "\"não sei\". Qualquer proposta de mudança passa pela conversa C e pelo \"de acordo\" do dono.", p),
         Paragraph("• Excluídos: campanhas pagas (bf_26_entrada, teste_11a13_11, meio paid/cpc) e testes (teste_rastreio*, origem teste, 127.0.0.1). "
                   "Rajada: sessão com 4 ou mais cliques ao ML em 15 minutos conta só 1 clique (dados brutos não são apagados). "
                   "Os 7 dias anteriores ainda incluem dias com o anúncio pago ligado (o tráfego dele foi excluído, mas pode ter "
                   "gerado visitas diretas depois).", p),
         Paragraph("• Clique para o ML não é venda: a venda aparece no ML Afiliados com 1 a 2 dias de atraso e é paga em cerca de 60 dias.", p)]
    if aviso:
        e.append(Paragraph("• Download: " + aviso, p))
    e.append(Paragraph(f"Arquivo lido: {os.path.basename(caminho)}", p))
    doc.build(e)
    print("PDF:", os.path.join(PASTA_REL, nome + ".pdf"))
    print(f"RESUMO: 7d {tot[0]} visitas / {tot[1]} cliques ML (7d ant. {tot[2]}, {tendencia}); desde 29/11 {tot[4]} visitas / "
          f"{tot[5]} cliques (~{cliques_dia_atual:.1f}/dia x base {tot[3]:.2f}/dia); brutos 7d {bruto7} / desde {bruto_desde}; sessoes rajada 7d {len(sess_raj)}; bio {bio_v} visitas / {bio_c} cliques")
    for r in linhas_csv:
        print(" ", r)


if __name__ == "__main__":
    main()
