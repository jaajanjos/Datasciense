# -*- coding: utf-8 -*-
"""
Atualiza o "Painel de  Controle de Acesso.xlsx" (pasta Relatorios_Diarios_Anuncios).

Lê TODOS os relatorio_acessos_anuncios_*.html da pasta (cada um vira um "quadro"),
usa o mais recente para campanhas/produtos/visitantes/perfil, lê as vendas exportadas
do ML Afiliados em D:\\Projeto_Blog_Comprenolink\\Relatorios_Diarios_Anuncios\\vendas_afiliados (CSV/XLSX) e remonta o painel
com fórmulas e gráficos.

O que você digitar na planilha é preservado ao atualizar:
  - Quadros  > coluna "Observação"
  - Visitantes > coluna "Ignorar (S/N)"  (marque S nos seus acessos/testes)
  - Vendas   > linhas com Fonte = "manual"
  - Metas    > valores da coluna B
  - Painel   > texto da "Análise do especialista"

Uso:  python 4_atualizar_painel_controle.py  [pasta_relatorios]
"""
import csv
import json
import glob
import html
import os
import re
import shutil
import sys
import tempfile
from datetime import datetime, timedelta

from openpyxl import Workbook, load_workbook
from openpyxl.chart import BarChart, DoughnutChart, LineChart, Reference
from openpyxl.chart.label import DataLabelList
from openpyxl.comments import Comment
from openpyxl.formatting.rule import CellIsRule, DataBarRule, FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.pagebreak import Break
from openpyxl.worksheet.table import Table, TableStyleInfo

RELAT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # Relatorios_Diarios_Anuncios
BASE = os.path.dirname(RELAT)  # D:/Projeto_Blog_Comprenolink
PASTA = sys.argv[1] if len(sys.argv) > 1 else RELAT
PASTA_VENDAS = os.environ.get("PAINEL_PASTA_VENDAS") or os.path.join(RELAT, "vendas_afiliados")
ARQ = os.path.join(PASTA, "Painel de  Controle de Acesso.xlsx")
PASTA_BACKUP = os.path.join(PASTA, "_backup_painel")
PASTA_STATUS = os.path.join(PASTA, "anuncios_status")  # gerado por 6_verificar_anuncios.py
PASTA_HIST_HTML = os.path.join(PASTA, "_historico_relatorios")  # cópia de todo relatório já lido
HIST_VENDAS = os.path.join(PASTA, "vendas_historico", "historico_vendas.csv")  # 1 linha por pedido, nunca duplica
HIST_QUADROS = os.path.join(PASTA, "historico_consolidado", "historico_quadros.csv")  # métricas de 1 relatório por dia
COLS_QUADROS = ["dia", "arquivo", "gerado", "ao_vivo", "visitas", "visitantes", "vindas_link", "cliques", "possiveis",
                "aprovadas", "pendentes", "outras_paginas"]
COLS_HIST_VENDAS = ["pedido", "data", "produto", "loja", "campanha", "status", "estado_ml", "qtd", "valor",
                    "comissao", "fonte", "primeira_vez", "atualizado_em"]

# ---------------------------------------------------------------- estilo
FONTE = "Arial"
AZUL = "1F4E79"
AZUL_CLARO = "DBE7F3"
CINZA = "F2F2F2"
F_TIT = Font(name=FONTE, size=18, bold=True, color=AZUL)
F_SUB = Font(name=FONTE, size=9, color="666666")
F_H = Font(name=FONTE, size=10, bold=True, color="FFFFFF")
F_N = Font(name=FONTE, size=10)
F_B = Font(name=FONTE, size=10, bold=True)
F_SEC = Font(name=FONTE, size=12, bold=True, color=AZUL)
F_INPUT = Font(name=FONTE, size=10, color="0000FF")
FILL_H = PatternFill("solid", fgColor=AZUL)
FILL_KPI = PatternFill("solid", fgColor=AZUL_CLARO)
FILL_INPUT = PatternFill("solid", fgColor="FFFF00")
FILL_NOTA = PatternFill("solid", fgColor="FFF4CC")
FILL_OK = PatternFill("solid", fgColor="E2F0D9")
FILL_RUIM = PatternFill("solid", fgColor="F8D7DA")
LINHA = Side(style="thin", color="B0B0B0")
BORDA = Border(left=LINHA, right=LINHA, top=LINHA, bottom=LINHA)
CENTRO = Alignment(horizontal="center", vertical="center", wrap_text=True)
QUEBRA = Alignment(vertical="top", wrap_text=True)


# ---------------------------------------------------------------- leitura dos HTML
def limpa(s):
    s = re.sub(r"<br\s*/?>", " | ", s or "")
    s = html.unescape(re.sub(r"<[^>]+>", "", s))
    return re.sub(r"\s+", " ", s).strip()


def num(s):
    s = limpa(s).replace(".", "").replace(",", ".").replace("%", "").strip()
    try:
        return float(s) if "." in s else int(s)
    except ValueError:
        return None


def partes(celula):
    """'botao_home<br><small>botao_rodape</small>' -> ['botao_home', 'botao_rodape']"""
    return [limpa(p) for p in re.split(r"<br\s*/?>", celula)]


def cards(t):
    """{titulo_h2_sem_emoji: html_do_card}"""
    out = {}
    pedacos = re.split(r'<div class="card', t)
    for p in pedacos[1:]:
        m = re.search(r"<h2>(.*?)</h2>", p, re.S)
        if m:
            titulo = re.sub(r"^[^\wÀ-ÿ]+", "", limpa(m.group(1)))
            out[titulo] = p
    return out


def linhas_tabela(card_html):
    m = re.search(r"<table>(.*?)</table>", card_html, re.S)
    if not m:
        return []
    linhas = []
    for tr in re.findall(r"<tr>(.*?)</tr>", m.group(1), re.S):
        tds = re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)
        if tds:
            linhas.append(tds)
    return linhas


def barras(card_html):
    return [(limpa(r), num(v)) for r, v in
            re.findall(r'<span class="rot">(.*?)</span>.*?<span class="val">(\d+)', card_html, re.S)]


def data_curta(txt, ano_ref, data_ref):
    """'22/10 01:08' -> datetime (ano inferido pela data do relatório)."""
    m = re.match(r"(\d{2})/(\d{2})(?:\s+(\d{2}):(\d{2}))?", txt or "")
    if not m:
        return None
    d, mes = int(m.group(1)), int(m.group(2))
    h, mi = int(m.group(3) or 0), int(m.group(4) or 0)
    dt = datetime(ano_ref, mes, d, h, mi)
    if dt - data_ref > timedelta(days=60):  # virada de ano
        dt = dt.replace(year=ano_ref - 1)
    return dt


def ler_relatorio(caminho):
    t = open(caminho, encoding="utf-8").read()
    local = "<!--horario:brasilia-->" in t  # 24/12/2026: relatórios novos já vêm no horário de Brasília
    t = t.replace("<!--horario:brasilia-->", "")
    m = re.search(r"gerado em:</strong>\s*(\d{2}/\d{2}/\d{4}) às (\d{2}:\d{2})", t)
    gerado = datetime.strptime(m.group(1) + " " + m.group(2), "%d/%m/%Y %H:%M")
    kpi = {}
    for v, l in re.findall(r'<div class="v">(.*?)</div><div class="l">(.*?)</div>', t, re.S):
        kpi[limpa(l)] = num(v)

    def k(prefixo):
        for rot, val in kpi.items():
            if prefixo.lower() in rot.lower():
                return val
        return None

    m = re.search(r"(\d+) acessos de outras páginas", t)
    q = {
        "arquivo": os.path.basename(caminho),
        "gerado": gerado,
        "ao_vivo": k("Acessando agora") or 0,
        "visitas": k("Visitas (páginas vistas)") or 0,
        "visitantes": k("Visitantes únicos") or 0,
        "vindas_link": k("Visitas vindas de anúncio") or 0,
        "cliques": k("Cliques em link de afiliado") or 0,
        "possiveis": k("Possíveis compras") or 0,
        "aprovadas": k("Vendas APROVADAS"),
        "pendentes": k("Vendas pendentes"),
        "outras_paginas": int(m.group(1)) if m else None,
    }
    c = cards(t)

    def card(prefixo):
        for tit, h in c.items():
            if tit.lower().startswith(prefixo.lower()):
                return h
        return ""

    campanhas = []
    for tds in linhas_tabela(card("Desempenho por anúncio")):
        camp = partes(tds[2]) + [""]
        campanhas.append({
            "tipo": limpa(tds[0]), "canal": limpa(tds[1]), "campanha": camp[0], "conteudo": camp[1],
            "visitas": num(tds[3]) or 0, "visitantes": num(tds[4]) or 0, "cliques": num(tds[5]) or 0,
            "possiveis": num(tds[7]) or 0, "aprovadas": num(tds[8]) or 0, "comissao": num(tds[9]) or 0})

    produtos = [{"produto": limpa(tds[1]), "cliques": num(tds[2]) or 0, "origens": limpa(tds[3])}
                for tds in linhas_tabela(card("Produtos mais clicados"))]

    possiveis_ids = {limpa(tds[0]) for tds in linhas_tabela(card("Possíveis compras"))}

    visitantes = []
    for tds in linhas_tabela(card("Visitantes")):
        origem = partes(tds[3]) + [""]
        aparelho = partes(tds[4]) + [""]
        vid = limpa(tds[0]).replace(" online", "").split()[0]
        visitantes.append({
            "id": vid, "ultimo": data_curta(limpa(tds[1]), gerado.year, gerado),
            "primeiro": data_curta(limpa(tds[2]), gerado.year, gerado),
            "canal": origem[0], "origem": origem[1], "aparelho": aparelho[0], "sistema": aparelho[1],
            "visitas": num(tds[5]) or 0, "cliques": num(tds[6]) or 0, "produtos": limpa(tds[7]),
            "intencao": limpa(tds[8]).replace("🔥", "").strip(), "possivel": "S" if vid in possiveis_ids else ""})

    if local:  # o restante do painel soma o fuso às datas dos visitantes: devolve ao UTC para não somar duas vezes
        for v in visitantes:
            for k in ("ultimo", "primeiro"):
                if v[k]:
                    v[k] += timedelta(hours=3)

    dias, horas = [], []
    for rot, v in re.findall(r'<div class="col" title="([^":]+): (\d+)"', t):
        if rot.endswith("h"):
            horas.append((int(rot[:-1]), int(v)))
        else:
            dias.append((data_curta(rot, gerado.year, gerado), int(v)))

    perfil = {nome: barras(card(nome)) for nome in ("Dispositivo", "Sistema", "Canal", "De onde vêm", "Aberto dentro")}
    return {"q": q, "campanhas": campanhas, "produtos": produtos, "visitantes": visitantes,
            "dias": dias, "horas": horas, "perfil": perfil}


# ---------------------------------------------------------------- vendas do ML Afiliados
def _col(cab, *chaves, usados=()):
    """Índice da 1ª coluna que contém a chave (chaves em ordem de prioridade), ignorando as já usadas."""
    for ch in chaves:
        for i, c in enumerate(cab):
            if i not in usados and ch in (c or "").strip().lower():
                return i
    return None


def _valor(v):
    if v is None or v == "":
        return None
    if isinstance(v, (int, float)):
        return float(v)
    s = str(v).replace("R$", "").strip()
    if "," in s:
        s = s.replace(".", "").replace(",", ".")
    try:
        return float(s)
    except ValueError:
        return None


def _data(v):
    if isinstance(v, datetime):
        return v
    for fmt in ("%d/%m/%Y %H:%M:%S", "%d/%m/%Y %H:%M", "%d/%m/%Y", "%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%d"):
        try:
            return datetime.strptime(str(v).strip()[:19], fmt)
        except ValueError:
            pass
    return None


def ler_vendas():
    vendas, avisos = [], []
    for caminho in sorted(glob.glob(os.path.join(PASTA_VENDAS, "*"))):
        ext = os.path.splitext(caminho)[1].lower()
        try:
            if ext == ".csv":
                bruto = open(caminho, encoding="utf-8-sig", errors="replace").read()
                sep = ";" if bruto.count(";") > bruto.count(",") else ","
                linhas = list(csv.reader(bruto.splitlines(), delimiter=sep))
            elif ext in (".xlsx", ".xlsm"):
                ws = load_workbook(caminho, read_only=True, data_only=True).active
                linhas = [list(r) for r in ws.iter_rows(values_only=True)]
            else:
                continue
        except Exception as e:  # arquivo aberto/corrompido: segue sem ele
            avisos.append(f"{os.path.basename(caminho)}: {e}")
            continue
        if not linhas:
            continue
        cab = [str(c or "") for c in linhas[0]]
        usados = set()

        def achar(*chaves):
            i = _col(cab, *chaves, usados=usados)
            if i is not None:
                usados.add(i)
            return i
        i_com = achar("comiss", "taxa de venda", "sua taxa", "ganho", "earning")
        i_pedido = achar("pedido", "ordem", "order", "nº da venda", "n° da venda", "id da venda", "venda #", "#")
        i_data = achar("data", "fecha", "date")
        i_status = achar("status", "estado", "situação")
        i_prod = achar("produto", "título", "titulo", "item", "anúncio")
        i_loja = achar("loja", "vendedor", "seller")
        i_qtd = achar("quantidade", "unidades", "qtd")
        i_camp = achar("campanha", "etiqueta", "sub_id", "origem", "tag")
        i_valor = achar("valor", "preço", "preco", "total", "venda")
        if i_data is None or (i_com is None and i_valor is None):
            avisos.append(f"{os.path.basename(caminho)}: colunas de data/comissão não reconhecidas ({', '.join(cab[:8])})")
            continue
        for r in linhas[1:]:
            if not r or all(c in (None, "") for c in r):
                continue
            pega = lambda i: r[i] if i is not None and i < len(r) else None
            estado = str(pega(i_status) or "")
            vendas.append({"pedido": re.sub(r"[^0-9A-Za-z]", "", str(pega(i_pedido) or "")),
                           "data": _data(pega(i_data)), "produto": pega(i_prod) or "", "loja": pega(i_loja) or "",
                           "campanha": pega(i_camp) or "", "status": normalizar_status(estado), "estado_ml": estado,
                           "qtd": _valor(pega(i_qtd)), "valor": _valor(pega(i_valor)),
                           "comissao": _valor(pega(i_com)), "fonte": os.path.basename(caminho)})
    return vendas, avisos


def normalizar_status(estado):
    """Estado do ML Afiliados -> Aprovada / Pendente / Cancelada (o original fica em 'Estado no ML')."""
    e = (estado or "").lower()
    if any(k in e for k in ("cancel", "não efetiv", "nao efetiv", "devolv", "estorn", "recus", "reembols")):
        return "Cancelada"
    if any(k in e for k in ("aprov", "pago", "paga", "liberad", "confirm", "efetivad", "disponív", "disponiv")):
        return "Aprovada"
    return "Pendente"  # em revisão, pendente, aguardando, em análise...


def consolidar_vendas(novas):
    """Junta as vendas exportadas ao histórico permanente (1 linha por pedido; a importação mais nova
    atualiza estado, valor e comissão). Vendas sem nº de pedido usam data+produto+valor como chave."""
    os.makedirs(os.path.dirname(HIST_VENDAS), exist_ok=True)
    hist = {}
    if os.path.exists(HIST_VENDAS):
        for r in csv.DictReader(open(HIST_VENDAS, encoding="utf-8-sig"), delimiter=";"):
            hist[r["pedido"]] = r
    agora = datetime.now().strftime("%Y-%m-%d %H:%M")
    for v in novas:
        chave = v["pedido"] or f'SEM-{v["data"]:%Y%m%d%H%M}-{str(v["produto"])[:20]}-{v["valor"]}' if v["data"] else v["pedido"]
        if not chave:
            continue
        linha = {"pedido": chave, "data": v["data"].strftime("%Y-%m-%d %H:%M") if v["data"] else "",
                 "produto": v["produto"], "loja": v["loja"], "campanha": v["campanha"], "status": v["status"],
                 "estado_ml": v["estado_ml"], "qtd": v["qtd"] if v["qtd"] is not None else "",
                 "valor": v["valor"] if v["valor"] is not None else "",
                 "comissao": v["comissao"] if v["comissao"] is not None else "", "fonte": v["fonte"],
                 "primeira_vez": hist.get(chave, {}).get("primeira_vez") or agora, "atualizado_em": agora}
        antigo = hist.get(chave)
        if antigo and all(str(antigo.get(k, "")) == str(linha[k]) for k in ("status", "estado_ml", "valor", "comissao")):
            continue  # nada mudou
        hist[chave] = linha
    with open(HIST_VENDAS, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=COLS_HIST_VENDAS, delimiter=";", extrasaction="ignore")
        w.writeheader()
        w.writerows(sorted(hist.values(), key=lambda r: r["data"]))
    saida = []
    for r in hist.values():
        saida.append({"pedido": r["pedido"], "data": _data(r["data"]), "produto": r["produto"], "loja": r["loja"],
                      "campanha": r["campanha"], "status": r["status"], "estado_ml": r["estado_ml"],
                      "qtd": _valor(r["qtd"]), "valor": _valor(r["valor"]), "comissao": _valor(r["comissao"]),
                      "fonte": r["fonte"], "atualizado_em": _data(r["atualizado_em"])})
    return saida


import unicodedata

PALAVRAS_VAZIAS = {"com", "para", "sem", "por", "cor", "the", "and", "kit", "uma", "dos", "das", "que", "mais",
                   "melhor", "vendido", "produto", "novo", "original", "unidade", "unidades"}


def _tokens(texto):
    t = unicodedata.normalize("NFKD", str(texto or "").lower())
    t = "".join(c for c in t if not unicodedata.combining(c))
    t = re.sub(r"^\s*\d+\.", " ", t)
    t = re.sub(r"\([^)]*\)", " ", t)  # "(categoria ...)" não é nome do produto
    partes = [w for w in re.split(r"[^a-z0-9]+", t) if w]
    palavras = {w for w in partes if len(w) >= 3 and w not in PALAVRAS_VAZIAS}
    juntas = {a + b for a, b in zip(partes, partes[1:]) if len(a + b) >= 6}  # micro + ondas = microondas
    return palavras, juntas


def semelhanca(produto_vendido, produto_clicado):
    """Parte das palavras do produto vendido que aparecem no produto clicado (0 a 1)."""
    pa, _ = _tokens(produto_vendido)
    pb, jb = _tokens(produto_clicado)
    return len(pa & (pb | jb)) / len(pa) if pa and pb else 0.0


def atribuir_vendas(visitantes, vendas, fuso_h, janela_dias, ignorar):
    """Liga cada venda ao visitante do blog que clicou no MESMO produto entre o 1º acesso e a compra
    (até janela_dias antes). Devolve {visitante: venda} e {pedido: visitante}. Visitantes marcados como
    teste (Ignorar = S) ficam de fora."""
    por_visitante, por_pedido = {}, {}
    for v in sorted(vendas, key=lambda x: x["data"] or datetime.min):
        if not v.get("data"):
            continue
        dia_venda = v["data"].date()
        candidatos = []
        for vis in visitantes:
            if str(ignorar.get(vis["id"], "")).upper() == "S" or not vis.get("produtos") or not vis.get("ultimo"):
                continue
            primeiro = ((vis.get("primeiro") or vis["ultimo"]) + timedelta(hours=fuso_h)).date()
            ultimo = (vis["ultimo"] + timedelta(hours=fuso_h)).date()
            if not (primeiro <= dia_venda <= ultimo + timedelta(days=janela_dias)):
                continue
            nota = max(semelhanca(v["produto"], p) for p in str(vis["produtos"]).split(";"))
            if nota >= 0.5:
                candidatos.append((nota, ultimo, vis["id"]))
        if candidatos:
            _, _, vid = max(candidatos)
            por_visitante.setdefault(vid, v)
            por_pedido[v.get("pedido") or id(v)] = vid
    return por_visitante, por_pedido


RESUMO_ML_COLS = ["Data da consulta", "Período", "Cliques totais", "Compradores", "Ordens estimadas",
                  "Produtos estimados", "Vendas brutas (R$)", "Vendas não efetivadas", "Vendas estimadas (R$)",
                  "Ganho estimado (R$)", "Parceria do ML (R$)", "Parceria do vendedor (R$)", "Nº de vendas na lista",
                  "Observação"]
RESUMO_ML_INICIAL = [[datetime(2026, 10, 27), "Últimos 180 dias", 116, 2, 12, 12, 1166.84, 7, 793.90, 172.00, 91.18,
                      80.82, 19, "Lançado do print do painel ML Afiliados (atualizado até 27/out)."]]


# ---------------------------------------------------------------- situação dos anúncios no ML
def caminho_status():
    """Histórico das verificações já com as trocas publicadas DEPOIS da última verificação (pedido do dono,
    10/12/2026: anúncio já trocado não pode aparecer como fora do ar). Sem troca nova, devolve o arquivo original;
    com troca nova, devolve uma cópia temporária em que o link novo aparece como Ativo. O original não muda."""
    original = os.path.join(PASTA_STATUS, "historico_status_anuncios.csv")
    trocas_csv = os.path.join(PASTA, "atualiza_automatica_py_anuncios", "historico_substituicoes.csv")
    if not os.path.exists(original) or not os.path.exists(trocas_csv):
        return original
    with open(original, encoding="utf-8-sig", newline="") as arq:
        leitor = csv.DictReader(arq, delimiter=";")
        campos, linhas = leitor.fieldnames, list(leitor)
    if not linhas:
        return original
    ultima = max(r["verificado_em"] for r in linhas)
    with open(trocas_csv, encoding="utf-8-sig", newline="") as arq:
        trocas = [x for x in csv.DictReader(arq, delimiter=";")
                  if x["modo"] == "real" and x["resultado"].startswith("publicado") and x["data"] > ultima]
    if not trocas:
        return original
    bloco = {r["link_afiliado"]: dict(r) for r in linhas if r["verificado_em"] == ultima}
    quando, feitas = max(x["data"] for x in trocas), 0
    for x in sorted(trocas, key=lambda x: x["data"]):
        velha = bloco.pop(x["link_antigo"], None)
        if velha is None:
            continue
        preco = re.search(r"[\d.]+(?:,\d+)?", x.get("preco") or "")
        nova = dict(velha)
        nova.update(nome_no_blog=x["nome_novo"], titulo_card=x["nome_novo"], titulo_ml=x["nome_novo"],
                    link_afiliado=x["link_novo"], url_anuncio=x["link_novo"], status="Ativo", aviso_ml="",
                    motivo_provavel="", acao_sugerida="", anuncio_mlb=(x.get("anuncio_mlb") or "").split(" ")[0],
                    catalogo_mlb="", catalogo_no_blog="", url_final="",
                    preco_ml=preco.group(0).replace(".", "").replace(",", ".") if preco else "")
        bloco[x["link_novo"]] = nova
        feitas += 1
    if not feitas:
        return original
    for r in bloco.values():
        r["verificado_em"] = quando
    ajustado = os.path.join(tempfile.gettempdir(), "comprenolink_status_com_trocas.csv")
    with open(ajustado, "w", encoding="utf-8-sig", newline="") as arq:
        w = csv.DictWriter(arq, fieldnames=campos, delimiter=";")
        w.writeheader()
        w.writerows(linhas + list(bloco.values()))
    print(f"  {feitas} anúncio(s) já trocado(s) depois da última verificação: saem da lista de fora do ar.")
    return ajustado


def ler_status_anuncios():
    """(última verificação, histórico completo) a partir de anuncios_status\\historico_status_anuncios.csv."""
    caminho = caminho_status()
    if not os.path.exists(caminho):
        return [], []
    linhas = list(csv.DictReader(open(caminho, encoding="utf-8-sig"), delimiter=";"))
    for r in linhas:
        r["_dt"] = _data(r.get("verificado_em"))
        r["_item"] = int(r["item"]) if str(r.get("item", "")).isdigit() else 0
    linhas = [r for r in linhas if r["_dt"]]
    if not linhas:
        return [], []
    datas = sorted({r["_dt"] for r in linhas})
    ultima = [r for r in linhas if r["_dt"] == datas[-1]]
    # compara pelo link de afiliado: o nº do item muda quando o guia é reordenado
    anterior = {r.get("link_afiliado") or r["_item"]: r["status"]
                for r in linhas if len(datas) > 1 and r["_dt"] == datas[-2]}
    for r in ultima:
        r["_anterior"] = anterior.get(r.get("link_afiliado") or r["_item"], "")
    # itens que estavam na verificação anterior e saíram do guia
    atuais = {r.get("link_afiliado") for r in ultima}
    saiu = [r for r in linhas if len(datas) > 1 and r["_dt"] == datas[-2] and r.get("link_afiliado") not in atuais]
    for r in saiu:
        r["_saiu_do_guia"] = True
    # problemas primeiro, depois pela ordem do guia
    ultima.sort(key=lambda r: (r["status"] == "Ativo", r["_item"]))
    return ultima, linhas


# ---------------------------------------------------------------- o que o usuário digitou
METAS_PADRAO = [
    ("Fuso horário dos eventos do blog (horas em relação ao UTC)", -3, "0",
     "Os relatórios mostram os horários dos visitantes em UTC. -3 = horário de Brasília."),
    ("Meta de taxa de clique (visitantes que clicam ÷ visitantes reais)", 0.10, "0%",
     "Referência de mercado aproximada para blogs de afiliado: 5% a 15%."),
    ("Meta de conversão no Mercado Livre (vendas ÷ cliques)", 0.02, "0.0%",
     "Referência aproximada: 1% a 5% dos cliques viram compra."),
    ("Comissão média estimada por venda (R$)", 10.0, '"R$" #,##0.00',
     "Valor HIPOTÉTICO para projeções. Troque pela média real assim que houver vendas."),
    ("Meta de visitantes reais por semana", 100, "0", "Defina conforme sua divulgação."),
    ("Data da Black Friday", datetime(2026, 11, 27), "dd/mm/yyyy", "Black Friday 2026."),
    ("Percentual mínimo de celular esperado em tráfego real", 0.5, "0%",
     "Tráfego vindo de TikTok/Instagram/WhatsApp costuma ser 80% a 90% celular."),
    ("Janela de atribuição: dias entre o clique no blog e a compra", 7, "0",
     "Uma venda registrada vira 'compra confirmada' do visitante que clicou no mesmo produto até N dias antes."),
    ("Limpeza: manter PDFs do painel dos últimos N dias (1 por dia)", 3, "0",
     "Os mais antigos vão para a Lixeira depois de cada atualização bem-sucedida."),
    ("Limpeza: manter relatórios HTML dos últimos N dias", 3, "0",
     "Só sai da pasta o relatório cujas métricas já estão em historico_consolidado\\historico_quadros.csv."),
    ("Limpeza: manter backups da planilha (últimos N)", 5, "0", "Cópias em _backup_painel."),
    ("Limpeza: manter verificações de anúncios avulsas (últimas N)", 3, "0",
     "O histórico completo continua em anuncios_status\\historico_status_anuncios.csv."),
    ("Limpeza: manter cópias brutas de acessos dos últimos N dias", 3, "0",
     "Pasta Relatorios_Diarios_Anuncios\\dados_acessos; cada cópia já contém os últimos 30 dias."),
]

ANALISE_22_10 = [
    ("Conclusão da performance (22/10/2026)",
     "As correções de 21/10 funcionaram tecnicamente: a home leva visitas ao guia, o endereço novo recebe os acessos "
     "e os cliques nos links meli.la são registrados. Porém a conversão real ainda não pode ser medida: quase todo o "
     "tráfego é de teste (computador Windows, horário das correções), nenhuma das 7 campanhas de divulgação recebeu "
     "visita e não há vendas importadas. O gargalo é falta de visitantes reais, não a página."),
    ("Ponto de atenção 1", "Marque seus acessos/testes na aba Visitantes (Ignorar = S) e não clique nos próprios links de afiliado."),
    ("Ponto de atenção 2", "Publique os vídeos do TikTok e o link na bio com os links UTM já gerados: tráfego externo real = 0."),
    ("Ponto de atenção 3", "Links internos da home (utm_source=site) aparecem como 'Divulgação'; o painel os classifica como Interno."),
    ("Ponto de atenção 4", "A tabela 'Escolha rápida' recebe a maior parte dos cliques, mas o rastreio não grava qual produto foi clicado."),
    ("Ponto de atenção 5", "Exporte as vendas do ML Afiliados para D:\\Projeto_Blog_Comprenolink\\Relatorios_Diarios_Anuncios\\vendas_afiliados para medir a conversão real."),
]


ANALISE_23_10A = [
    ("Conclusão da performance (23/10/2026)",
     "O rastreio funciona, mas ainda não há público real: o tráfego é de testes, nenhuma campanha externa recebeu visita "
     "e não há vendas importadas, então a conversão real ainda não pode ser medida. Na verificação de 23/10, 20 dos 23 "
     "anúncios do guia estão ativos no ML e 3 estão fora do ar: Fone JBL Tune 720BT (item 1, pausado), Capinha + "
     "película Moto G56 (item 18, pausado) e Motorola Moto G24 (item 16, removido: o link leva a um perfil vazio)."),
    ("Ponto de atenção 1", "Trocar os links dos itens 1, 16 e 18 por anúncios ativos do mesmo produto (catálogos MLB47526985, "
                           "MLB45887282 e MLB72985040) no painel ML Afiliados. O item 1 é o 'Mais Vendido' e já recebeu cliques."),
    ("Ponto de atenção 2", "Publicar os vídeos do TikTok e o link na bio: tráfego externo real = 0."),
    ("Ponto de atenção 3", "Marcar seus acessos/testes na aba Visitantes (Ignorar = S) e não clicar nos próprios links de afiliado."),
    ("Ponto de atenção 4", "Rodar o ATUALIZAR_PAINEL.bat pelo menos 1 vez por dia: anúncios de terceiros podem ser pausados a qualquer momento."),
    ("Ponto de atenção 5", "Exportar as vendas do ML Afiliados para D:\\Projeto_Blog_Comprenolink\\Relatorios_Diarios_Anuncios\\vendas_afiliados para medir a conversão real."),
]


ANALISE_23_10B = [
    ("Conclusão da performance (23/10/2026)",
     "Até o relatório de 23/10 00:07 o guia soma 91 visitas e 30 cliques, mas quase tudo ainda é teste: 6 dos 8 visitantes "
     "são computadores Windows com muitas recargas e as 16 visitas 'de outro site' vêm de 127.0.0.1 (o painel local do "
     "blog). Surgiu a 1ª visita de campanha real — vídeo TikTok 01 (fones JBL × QCY) —, ainda sem clique, e o único "
     "visitante com cara de público real é #57bsbc (Android, 3 visitas, 2 cliques). Sem vendas importadas, a conversão real "
     "ainda não é mensurável. No ML, 20 dos 23 anúncios do guia estão ativos e 3 estão fora do ar."),
    ("Ponto de atenção 1", "URGENTE: o vídeo TikTok 01 compara JBL × QCY e o anúncio do JBL (item 1, MLB7142410630) está "
                           "PAUSADO. Troque o link do item 1 por um anúncio ativo do catálogo MLB47526985 antes de divulgar mais."),
    ("Ponto de atenção 2", "Troque também o item 16 (Motorola Moto G24, catálogo MLB45887282: o link leva a um perfil vazio) e "
                           "o item 18 (Capinha + película Moto G56, anúncio MLB6928013958 pausado, catálogo MLB72985040)."),
    ("Ponto de atenção 3", "Marque Ignorar = S na aba Visitantes em #idawt7, #196e9e, #d9fbrh, #s5vfvo, #na0uel (127.0.0.1) e "
                           "#acao01 para ver só o público real."),
    ("Ponto de atenção 4", "Publique os outros vídeos e o link na bio, e rode o ATUALIZAR_PAINEL.bat 1 vez por dia: anúncios "
                           "de terceiros podem ser pausados a qualquer momento."),
    ("Ponto de atenção 5", "Exporte as vendas do ML Afiliados para D:\\Projeto_Blog_Comprenolink\\Relatorios_Diarios_Anuncios\\vendas_afiliados para medir a conversão real."),
]


ANALISE_23_10C = [
    ("Conclusão da performance (23/10/2026)",
     "Até o relatório de 23/10 09:54 (1 relatório por dia) o guia soma 93 visitas e 32 cliques, mas quase tudo ainda é "
     "teste: 6 dos 8 visitantes são computadores Windows com muitas recargas e as 16 visitas 'de outro site' vêm de "
     "127.0.0.1 (o painel local do blog). Surgiu a 1ª visita de campanha real — vídeo TikTok 01 (fones JBL × QCY) —, "
     "ainda sem clique, e o único visitante com cara de público real é #57bsbc (Android, 5 visitas, 4 cliques). Sem vendas "
     "importadas, a conversão real ainda não é mensurável. No ML, 20 dos 23 anúncios do guia estão ativos e 3 estão fora do "
     "ar; o JBL pausado já recebeu 5 cliques do blog (comissão perdida)."),
    ("Ponto de atenção 1", "URGENTE: o vídeo TikTok 01 compara JBL × QCY e o anúncio do JBL (item 1, MLB7142410630) está "
                           "PAUSADO. Troque o link do item 1 por um anúncio ativo do catálogo MLB47526985 antes de divulgar mais."),
    ("Ponto de atenção 2", "Troque também o item 16 (Motorola Moto G24, catálogo MLB45887282: o link leva a um perfil vazio) e "
                           "o item 18 (Capinha + película Moto G56, anúncio MLB6928013958 pausado, catálogo MLB72985040)."),
    ("Ponto de atenção 3", "Marque Ignorar = S na aba Visitantes em #idawt7, #196e9e, #d9fbrh, #s5vfvo, #na0uel (127.0.0.1) e "
                           "#acao01 para ver só o público real."),
    ("Ponto de atenção 4", "Publique os outros vídeos e o link na bio, e rode o ATUALIZAR_PAINEL.bat 1 vez por dia: anúncios "
                           "de terceiros podem ser pausados a qualquer momento."),
    ("Ponto de atenção 5", "Exporte as vendas do ML Afiliados para D:\\Projeto_Blog_Comprenolink\\Relatorios_Diarios_Anuncios\\vendas_afiliados para medir a conversão real."),
]


ANALISE_23_10D = [
    ("Conclusão da performance (23/10/2026)",
     "Com os 6 acessos de teste excluídos (Ignorar = S), o público REAL até 23/10 09:54 é de 2 visitantes, 6 visitas, "
     "4 cliques no ML e 1 possível compra: #57bsbc (celular Android, chegou pelo botão da home, 5 visitas, 4 cliques na "
     "Escolha rápida e na Soundbar) e #2oo3cg (1 visita, sem clique). 83% das visitas reais são de celular, o perfil "
     "esperado. A amostra ainda é pequena demais para medir taxa de clique ou conversão (são precisos cerca de 500 "
     "visitantes reais por venda), e não há vendas importadas. No ML, 20 dos 23 anúncios estão ativos e 3 estão fora do ar."),
    ("Ponto de atenção 1", "URGENTE: o vídeo TikTok 01 compara JBL × QCY e o anúncio do JBL (item 1, MLB7142410630) está "
                           "PAUSADO. Troque o link do item 1 por um anúncio ativo do catálogo MLB47526985 antes de divulgar mais."),
    ("Ponto de atenção 2", "Troque também o item 16 (Motorola Moto G24, catálogo MLB45887282: o link leva a um perfil vazio) e "
                           "o item 18 (Capinha + película Moto G56, anúncio MLB6928013958 pausado, catálogo MLB72985040)."),
    ("Ponto de atenção 3", "FEITO em 23/10: 6 acessos de teste marcados como Ignorar = S. Ao testar o blog de novo, marque o "
                           "novo código de visitante (coluna Sugestão = provável teste) para os números reais não se misturarem."),
    ("Ponto de atenção 4", "Publique os outros vídeos e o link na bio: só 1 visita veio de campanha externa até agora. Rode o "
                           "ATUALIZAR_PAINEL.bat 1 vez por dia (anúncios de terceiros podem ser pausados a qualquer momento)."),
    ("Ponto de atenção 5", "Exporte as vendas do ML Afiliados para D:\\Projeto_Blog_Comprenolink\\Relatorios_Diarios_Anuncios\\vendas_afiliados para medir a conversão real."),
]


ANALISE_23_10E = [
    ("Conclusão da performance (23/10/2026 11:15)",
     "Correção dos anúncios: 21 dos 22 anúncios do guia estão ATIVOS no ML (eram 20 de 23). O JBL Tune 720BT pausado saiu e "
     "entrou o JBL Tune 730 (MLB7145506670, ativo); a capinha Moto G56 pausada saiu do guia; entrou um novo Moto G24 "
     "(MLB4695447973, ativo). Cliques em anúncios fora do ar: 0. Público real inalterado: 2 visitantes, 6 visitas, 4 cliques "
     "e 1 possível compra (#57bsbc, celular). As 10 visitas novas até 11:15 vieram de #idawt7 e #d9fbrh, já marcados como "
     "teste, então não entram nos números reais. Conversão real ainda não mensurável (amostra pequena, sem vendas importadas)."),
    ("Ponto de atenção 1", "Ainda fora do ar: item 15 'Motorola Moto G24' com o link antigo (meli.la/2S7fqLf, catálogo MLB45887282), "
                           "que leva a um perfil vazio. Como o novo Moto G24 já está no item 22, remova o item 15 do guia."),
    ("Ponto de atenção 2", "O vídeo TikTok 01 (JBL × QCY) já pode ser divulgado: o JBL do guia agora é o Tune 730, ativo. "
                           "Confira se o vídeo/legenda fala do 720BT e ajuste se precisar."),
    ("Ponto de atenção 3", "Testes já marcados (Ignorar = S) continuam excluídos automaticamente. Só um código NOVO de "
                           "visitante precisa ser marcado (veja a coluna Sugestão da aba Visitantes)."),
    ("Ponto de atenção 4", "Publique os outros vídeos e o link na bio: só 1 visita veio de campanha externa até agora."),
    ("Ponto de atenção 5", "Exporte as vendas do ML Afiliados para D:\\Projeto_Blog_Comprenolink\\Relatorios_Diarios_Anuncios\\vendas_afiliados para medir a conversão real."),
]


ANALISE_27_10A = [
    ("Conclusão da performance (27/10/2026)",
     "PRIMEIRA VENDA COM CARA DE BLOG: em 26/10 o ML registrou a venda da Tampa para Micro-ondas (pedido 2000019174798702, "
     "R$ 21,49, comissão R$ 2,29, em revisão). É o item 26 do guia e, no mesmo dia, o visitante real #9wlc9t (celular) "
     "clicou nele no blog. Público real até 27/10 08:33 (6 testes excluídos): 7 visitantes, 57 visitas, 18 cliques no ML, "
     "81% celular, e a 1ª visita de busca orgânica (Yahoo). No painel oficial do ML Afiliados (180 dias, todos os links): "
     "116 cliques, 12 ordens, 2 compradores, R$ 172,00 de ganho estimado, 7 vendas não efetivadas. Guia com 165 produtos, "
     "161 ativos no ML."),
    ("Ponto de atenção 1", "Exportar a lista de vendas do ML Afiliados (19 vendas) para D:\\Projeto_Blog_Comprenolink\\Relatorios_Diarios_Anuncios\\vendas_afiliados: só "
                           "1 está no histórico. Com a lista completa o painel mostra o que foi aprovado, pendente e cancelado."),
    ("Ponto de atenção 2", "4 anúncios fora do ar: itens 43 Garrafa Térmica 900 ml (pausado), 50 Lixeira Inteligente 16 L "
                           "(removido), 64 Kit 4 Ursinhos Natalinos (pausado, produto de Natal!) e 85 Sérum Vitamina C para Olhos "
                           "(pausado). Troque os links."),
    ("Ponto de atenção 3", "Marcar Ignorar = S no #vrs1yk (computador, 9 visitas, 0 cliques: sugestão 'provável teste') se for seu."),
    ("Ponto de atenção 4", "A venda ainda está EM REVISÃO: a comissão de R$ 2,29 só conta quando o ML aprovar. Compare na "
                           "próxima exportação."),
    ("Ponto de atenção 5", "Faltam 31 dias para a Black Friday: a cozinha/casa (copo térmico, potes, tampa) é o que mais recebe "
                           "cliques reais; destaque esses itens na seção de ofertas."),
]


ANALISE_27_10B = [
    ("Conclusão da performance (27/10/2026)",
     "1ª VENDA DO BLOG CONFIRMADA: a Tampa para Micro-ondas (item 26 do guia, pedido 2000019174798702, R$ 21,49, "
     "comissão R$ 2,29, em revisão) foi comprada em 26/10 por um conhecido que entrou pelo blog. Isso prova que o caminho "
     "inteiro funciona (guia → clique → compra → comissão), mas ainda não é venda de público desconhecido. Público real até "
     "27/10 08:33 (6 testes excluídos): 7 visitantes, 57 visitas, 18 cliques no ML, 81% celular, e a 1ª visita de busca "
     "orgânica (Yahoo). Painel oficial do ML Afiliados (180 dias, todos os links): 116 cliques, 12 ordens, 2 compradores, "
     "R$ 172,00 de ganho estimado. Guia com 165 produtos, 161 ativos no ML."),
    ("Ponto de atenção 1", "A 1ª venda veio de um conhecido: o próximo marco é a 1ª venda de um visitante desconhecido "
                           "(TikTok, Instagram, WhatsApp ou busca). Continue divulgando os links UTM."),
    ("Ponto de atenção 2", "Exportar a lista de vendas do ML Afiliados (19 vendas) para D:\\Projeto_Blog_Comprenolink\\Relatorios_Diarios_Anuncios\\vendas_afiliados: só "
                           "1 está no histórico."),
    ("Ponto de atenção 3", "4 anúncios fora do ar: itens 43 Garrafa Térmica 900 ml (pausado), 50 Lixeira Inteligente 16 L "
                           "(removido), 64 Kit 4 Ursinhos Natalinos (pausado, produto de Natal!) e 85 Sérum Vitamina C para Olhos "
                           "(pausado). Troque os links."),
    ("Ponto de atenção 4", "Pedir a conhecidos para comprar ajuda no começo, mas não compre você mesmo pelos seus links: compra "
                           "própria é proibida nas regras do programa de afiliados."),
    ("Ponto de atenção 5", "A venda ainda está EM REVISÃO: a comissão de R$ 2,29 só conta quando o ML aprovar. Faltam 31 dias para "
                           "a Black Friday: destaque cozinha/casa (copo térmico, potes, tampa), que mais recebem cliques reais."),
]


ANALISE_PADRAO = [
    ("Conclusão da performance (27/10/2026)",
     "1ª VENDA ORGÂNICA DO BLOG CONFIRMADA: em 26/10 uma pessoa procurando na internet encontrou o guia por conta própria, "
     "clicou na Tampa para Micro-ondas (item 26) e comprou no ML (pedido 2000019174798702, R$ 21,49, comissão R$ 2,29, em "
     "revisão). Só depois ela comentou que tinha comprado, sem saber que o blog era seu: é venda de público real, sem "
     "indicação. O caminho busca → guia → clique → compra → comissão está provado. Público real até 27/10 08:33 (6 testes "
     "excluídos): 7 visitantes, 57 visitas, 18 cliques no ML, 81% celular, e visitas vindas de busca (Yahoo). Painel oficial "
     "do ML Afiliados (180 dias, todos os links): 116 cliques, 12 ordens, 2 compradores, R$ 172,00 de ganho estimado."),
    ("Ponto de atenção 1", "A busca orgânica já traz comprador: vale reforçar o SEO do guia (títulos e descrições dos produtos "
                           "de cozinha/casa, que é onde está a venda e os cliques reais)."),
    ("Ponto de atenção 2", "Exportar a lista de vendas do ML Afiliados (19 vendas) para D:\\Projeto_Blog_Comprenolink\\Relatorios_Diarios_Anuncios\\vendas_afiliados: só "
                           "1 está no histórico. Com a lista completa, o painel liga cada venda ao visitante que clicou."),
    ("Ponto de atenção 3", "4 anúncios fora do ar: itens 43 Garrafa Térmica 900 ml (pausado), 50 Lixeira Inteligente 16 L "
                           "(removido), 64 Kit 4 Ursinhos Natalinos (pausado, produto de Natal!) e 85 Sérum Vitamina C para Olhos "
                           "(pausado). Troque os links."),
    ("Ponto de atenção 4", "A venda ainda está EM REVISÃO (entrega prevista para 28/10): a comissão de R$ 2,29 só conta "
                           "quando o ML aprovar. Na próxima exportação o estado muda sozinho no painel."),
    ("Ponto de atenção 5", "Faltam 31 dias para a Black Friday: destaque cozinha/casa (copo térmico, potes, tampa), que mais "
                           "recebem cliques reais e já geraram a 1ª venda."),
]


# 26/12 (dono): quadros partem da estrutura nova dos anúncios, de 24/12/2026
INICIO_ESTRUTURA = "2026-12-24"

ANALISE_26_12 = [
    ("Conclusão da performance (26/12/2026)",
     "Estrutura nova no ar: 108 anúncios, 108 ativos (verificação de 26/12 10:10). Desde 24/12 houve 1 troca: item 47 "
     "(andador). Últimos 30 dias: 114 visitas, 25 visitantes reais, 39 cliques no ML e 7 visitas de divulgação externa. "
     "Vendas no histórico (última exportação 14/12): 22, sendo 5 aprovadas (R$ 27,30 de comissão) e 10 em revisão."),
    ("Ponto de atenção 1", "Regra do dono: mudou o anúncio, gerar o novo, ajustar blog, Instagram e Facebook e excluir o antigo. "
                           "Item 47 concluído em 26/12: Reel antigo excluído no Instagram e no Facebook."),
    ("Ponto de atenção 2", "Exportar as vendas do ML Afiliados: a última exportação é de 14/12."),
    ("Ponto de atenção 3", "Taxa de clique de 36% é alta para público real: conferir acessos de teste e marcar Ignorar = S."),
    ("Ponto de atenção 4", "64% dos cliques vêm da tabela Escolha rápida sem o nome do produto."),
    ("Ponto de atenção 5", "Só 7 visitas externas em 30 dias: acompanhar os Reels agendados de 28 a 30/12 e de 04 a 08/01."),
]


def ler_preservados():
    p = {"obs": {}, "ignorar": {}, "vendas_manuais": [], "metas": {}, "analise": None, "resumo_ml": None}
    if not os.path.exists(ARQ):
        return p
    try:
        wb = load_workbook(ARQ, data_only=False)
    except Exception:
        return p
    if "Quadros" in wb.sheetnames:
        ws = wb["Quadros"]
        cab = [c.value for c in ws[1]]
        if "Arquivo" in cab and "Observação" in cab:
            ia, io = cab.index("Arquivo"), cab.index("Observação")
            for r in ws.iter_rows(min_row=2, values_only=True):
                if r[ia] and r[io]:
                    p["obs"][r[ia]] = r[io]
    if "Visitantes" in wb.sheetnames:
        ws = wb["Visitantes"]
        cab = [c.value for c in ws[1]]
        if "Visitante" in cab and "Ignorar (S/N)" in cab:
            ii, ig = cab.index("Visitante"), cab.index("Ignorar (S/N)")
            for r in ws.iter_rows(min_row=2, values_only=True):
                if r[ii] and r[ig]:
                    p["ignorar"][r[ii]] = r[ig]
    if "Vendas" in wb.sheetnames:
        ws = wb["Vendas"]
        novo = ws.cell(1, 2).value == "Nº do pedido"
        for r in ws.iter_rows(min_row=2, values_only=True):
            if novo and len(r) >= 12 and str(r[11] or "").strip().lower().startswith("manual") and any(r[:10]):
                p["vendas_manuais"].append({"data": _data(r[0]) if not isinstance(r[0], datetime) else r[0],
                                            "pedido": re.sub(r"[^0-9A-Za-z]", "", str(r[1] or "")), "produto": r[2] or "",
                                            "loja": r[3] or "", "campanha": r[4] or "", "status": normalizar_status(str(r[6] or r[5] or "")) if r[6] else (r[5] or "Pendente"),
                                            "estado_ml": r[6] or "", "qtd": r[7], "valor": r[8], "comissao": r[9],
                                            "fonte": "manual"})
            elif not novo and len(r) >= 7 and str(r[6] or "").strip().lower() == "manual" and any(r[:6]):
                p["vendas_manuais"].append({"data": r[0], "pedido": "", "produto": r[1], "loja": "", "campanha": r[2],
                                            "status": r[3], "estado_ml": r[3], "qtd": None, "valor": r[4],
                                            "comissao": r[5], "fonte": "manual"})
    if "Resumo_ML" in wb.sheetnames:
        linhas = [list(r[:len(RESUMO_ML_COLS)]) for r in wb["Resumo_ML"].iter_rows(min_row=2, values_only=True)
                  if r and r[0] is not None and r[0] != "" and not str(r[0]).startswith("Como")]
        p["resumo_ml"] = linhas or None
    if "Metas" in wb.sheetnames:
        ws = wb["Metas"]
        for r in ws.iter_rows(min_row=4, values_only=True):
            if r[0] and r[1] is not None:
                p["metas"][r[0]] = r[1]
    if "Painel" in wb.sheetnames:
        ws = wb["Painel"]
        for row in ws.iter_rows():
            for c in row:
                if c.value == "ANÁLISE DO ESPECIALISTA (texto editável)":
                    itens = []
                    for i in range(1, 12):
                        rot = ws.cell(c.row + i, 2).value
                        txt = ws.cell(c.row + i, 4).value
                        if not rot or str(rot).strip().upper() == "GRÁFICOS":
                            break
                        itens.append((rot, txt or ""))
                    p["analise"] = itens or None
                    antigas = [[tuple(x) for x in v] for v in (ANALISE_22_10, ANALISE_23_10A, ANALISE_23_10B, ANALISE_23_10C, ANALISE_23_10D, ANALISE_23_10E,
                                                     ANALISE_27_10A, ANALISE_27_10B)]
                    if p["analise"] and [tuple(x) for x in p["analise"]] in antigas:
                        p["analise"] = None  # texto padrão antigo, nunca editado: usa o novo
                    if p["analise"] and ("(27/10/2026)" in str(p["analise"][0][0]) or any("falta excluir o Reel antigo" in str(t) for _, t in p["analise"])):
                        p["analise"] = None  # 26/12 (dono): análise de 27/10 substituída pela da estrutura nova
    return p


# ---------------------------------------------------------------- ajudantes de escrita
def cabecalho(ws, colunas, larguras, linha=1, congelar=True):
    for i, (nome, larg) in enumerate(zip(colunas, larguras), start=1):
        c = ws.cell(linha, i, nome)
        c.font, c.fill, c.alignment, c.border = F_H, FILL_H, CENTRO, BORDA
        ws.column_dimensions[get_column_letter(i)].width = larg
    ws.row_dimensions[linha].height = 30
    if congelar:
        ws.freeze_panes = ws.cell(linha + 1, 1)


def corpo(ws, l1, l2, ncol, formatos=None):
    for r in range(l1, l2 + 1):
        for ci in range(1, ncol + 1):
            c = ws.cell(r, ci)
            c.font = c.font if c.font.color and c.font.color.rgb == "FF0000FF" else F_N
            c.border = BORDA
            if formatos and formatos.get(ci):
                c.number_format = formatos[ci]


def tabela(ws, nome, ncol, nlin):
    ref = f"A1:{get_column_letter(ncol)}{max(nlin, 2)}"
    t = Table(displayName=nome, ref=ref)
    t.tableStyleInfo = TableStyleInfo(name="TableStyleLight9", showRowStripes=True)
    ws.add_table(t)


def entrada(c, valor=None):
    if valor is not None:
        c.value = valor
    c.font, c.fill, c.border = F_INPUT, FILL_INPUT, BORDA


def grafico(ch, titulo, larg=16.5, alt=7.5):
    ch.title = titulo
    ch.width, ch.height = larg, alt
    for eixo in (getattr(ch, "x_axis", None), getattr(ch, "y_axis", None)):
        if eixo is not None:
            eixo.delete = False
            eixo.txPr = None
    if hasattr(ch, "varyColors") and not isinstance(ch, DoughnutChart):
        ch.varyColors = False
    for s in getattr(ch, "series", []):
        if isinstance(ch, LineChart):
            s.smooth = False
    for sub in getattr(ch, "_charts", []):
        if sub is not ch and isinstance(sub, LineChart):
            sub.varyColors = False
            for s in sub.series:
                s.smooth = False
    if ch.dataLabels is not None:
        for campo in ("showSerName", "showCatName", "showLegendKey"):
            setattr(ch.dataLabels, campo, False)
    if ch.legend is not None:
        ch.legend.position = "b"
        ch.legend.overlay = False
    if getattr(ch, "type", None) == "bar" and getattr(ch.x_axis.scaling, "orientation", "") == "maxMin":
        ch.y_axis.crosses = "max"  # eixo de valores embaixo quando as categorias estão invertidas
    return ch


# ---------------------------------------------------------------- montagem
def marcar_trocas(info):
    """Usa o histórico das trocas publicadas para mostrar em 'Já substituídos' o anúncio que realmente entrou."""
    arq_trocas = os.path.join(PASTA, "atualiza_automatica_py_anuncios", "historico_substituicoes.csv")
    if not info or not os.path.exists(arq_trocas):
        return info
    with open(arq_trocas, encoding="utf-8-sig", newline="") as arq:
        trocas = {x["link_antigo"]: x for x in csv.DictReader(arq, delimiter=";")
                  if x["modo"] == "real" and x["resultado"].startswith("publicado")}
    for reg in info["fora"]:
        x = trocas.get(reg["link"])
        if not x:
            continue
        preco = re.search(r"[\d.]+(?:,\d+)?", x.get("preco") or "")
        reg["item_novo"] = x["item"]
        reg["hoje"] = ("trocado", f"Substituído no guia (item {x['item']})")
        reg["novo"] = {"nome": x["nome_novo"], "titulo": x["nome_novo"], "link": x["link_novo"], "url": x["link_novo"],
                       "anuncio": (x.get("anuncio_mlb") or "").split(" ")[0],
                       "preco": float(preco.group(0).replace(".", "").replace(",", ".")) if preco else None}
    info["trocados"] = [r for r in info["fora"] if r["hoje"][0] == "trocado"]
    info["pendentes"] = [r for r in info["fora"] if r["hoje"][0] == "fora"]
    return info


def situacao_substituicao():
    """Mesma análise do quadro 'Substituição' do relatório HTML (3_relatorio_acessos_anuncios.py)."""
    import importlib
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    try:
        rel = importlib.import_module("3_relatorio_acessos_anuncios")
        rel.HIST_STATUS = caminho_status()
        return rel, marcar_trocas(rel.situacao_anuncios())
    except Exception as e:  # o painel continua sem o quadro
        print(f"  Aviso: quadro de substituição não montado ({e})")
        return None, None


def quadro_substituicao(ws, r):
    """Quadro 'SUBSTITUIÇÃO DOS ANÚNCIOS FORA DO AR' (requisitos + pendentes + já substituídos). Devolve a próxima linha."""
    rel, info = situacao_substituicao()
    if not info:
        return r
    info["trocados"] = [x for x in info["trocados"] if x["desde"][:10] >= INICIO_ESTRUTURA]
    F_P = Font(name=FONTE, size=8)
    F_LINK = Font(name=FONTE, size=8, color="0563C1", underline="single")

    def linha(r, blocos, valores, cab=False, altura=None):
        for (c1, c2), v in zip(blocos, valores):
            if c2 > c1:
                ws.merge_cells(start_row=r, start_column=c1, end_row=r, end_column=c2)
            link = None
            if isinstance(v, tuple):
                v, link = v
            c = ws.cell(r, c1, v)
            if cab:
                c.font, c.fill, c.alignment = F_H, FILL_H, CENTRO
            else:
                c.font, c.alignment = (F_LINK if link else F_P), QUEBRA
                if link:
                    c.hyperlink = link
            for cc in range(c1, c2 + 1):
                ws.cell(r, cc).border = BORDA
        if altura:
            ws.row_dimensions[r].height = altura

    def brl(v):
        return f"R$ {v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".") if v else "—"

    ws.cell(r, 2, f"SUBSTITUIÇÃO DOS ANÚNCIOS FORA DO AR (108 anúncios, desde 24/12/2026 · verificação de "
                  f"{datetime.strptime(info['ultima'], '%Y-%m-%d %H:%M'):%d/%m/%Y %H:%M})").font = F_SEC
    r += 1
    ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=17)
    ws.cell(r, 2, "Requisitos do substituto — siga a ordem; vale sempre o de MELHOR POLÍTICA DE VENDA:").font = F_B
    for i, req in enumerate(rel.REQUISITOS_SUBSTITUTO, start=1):
        r += 1
        ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=17)
        c = ws.cell(r, 2, f"{i}. {limpa(req)}")
        c.font, c.alignment, c.fill = F_P, QUEBRA, FILL_NOTA
        ws.row_dimensions[r].height = 24 if len(c.value) > 140 else 14

    r += 2
    ws.cell(r, 2, "Precisam de substituto").font = F_B
    r += 1
    blocos = [(2, 2), (3, 6), (7, 8), (9, 11), (12, 14), (15, 17)]
    linha(r, blocos, ["Item", "Anúncio fora do ar", "Preço antes / faixa aceita", "1º · Mesmo produto, outros vendedores",
                      "Buscar o mesmo tipo de produto", "Como trocar"], cab=True)
    if not info["pendentes"]:
        r += 1
        ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=17)
        ws.cell(r, 2, "✔ Nenhum anúncio precisa de substituto agora.").font = F_N
    for x in info["pendentes"]:
        r += 1
        faixa = (f"{brl(x['preco'])}\naceitar {brl(x['preco'] * (1 - rel.FAIXA_PRECO))} a "
                 f"{brl(x['preco'] * (1 + rel.FAIXA_PRECO))}") if x["preco"] else "preço não disponível"
        catalogo = ((f"Abrir ofertas do catálogo {x['catalogo']}", f"https://www.mercadolivre.com.br/p/{x['catalogo']}/s")
                    if x["catalogo"] else "sem código de catálogo — use a busca")
        busca = (f"Buscar: {rel.slug_busca(x['titulo'] or x['nome']).replace('-', ' ')}",
                 f"https://lista.mercadolivre.com.br/{rel.slug_busca(x['titulo'] or x['nome'])}")
        nome = x["nome"] if len(x["nome"]) <= 70 else x["nome"][:67].rstrip() + "…"
        linha(r, blocos, [int(x["item"]) if str(x["item"]).isdigit() else x["item"],
                          f"{nome}\n{x['categoria']}\n{x['status'].upper()} desde "
                          f"{datetime.strptime(x['desde'], '%Y-%m-%d %H:%M'):%d/%m %H:%M}",
                          faixa, catalogo, busca,
                          f"Escolher pelos requisitos → gerar o meli.la no ML Afiliados → trocar no item {x['item']} "
                          "do guia → rodar o relatório de novo."], altura=52)
        ws.cell(r, 3).font = Font(name=FONTE, size=8, color="C00000")

    r += 2
    ws.cell(r, 2, "Já substituídos").font = F_B
    r += 1
    blocos = [(2, 2), (3, 7), (8, 12), (13, 14), (15, 16), (17, 17)]
    linha(r, blocos, ["Item", "Saiu (fora do ar)", "Entrou (substituto)", "Preço novo / antes", "Fora do ar desde",
                      "Situação"], cab=True)
    if not info["trocados"]:
        r += 1
        ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=17)
        ws.cell(r, 2, "Nenhuma substituição registrada no período.").font = F_N
    for x in info["trocados"]:
        r += 1
        novo = x["novo"]
        curto = lambda s: s if len(s) <= 70 else s[:67].rstrip() + "…"
        linha(r, blocos, [f"{x['item']} → {x['item_novo']}",
                          f"{curto(x['nome'])}\n{x['status']} · {x['anuncio'] or 'sem nº'}",
                          (f"{curto(novo['nome'])}\n{novo['anuncio']}", novo["url"]) if novo["url"]
                          else f"{curto(novo['nome'])}\n{novo['anuncio']}",
                          f"{brl(novo['preco'])}\nantes {brl(x['preco'])}",
                          f"{datetime.strptime(x['desde'], '%Y-%m-%d %H:%M'):%d/%m/%Y}", "Ativo"], altura=34)
        ws.cell(r, 17).font = Font(name=FONTE, size=8, bold=True, color="00A650")
    r += 1
    ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=17)
    ws.cell(r, 2, "“Já substituídos” é identificado automaticamente: link que entrou no guia depois que o antigo caiu, "
                  "da mesma categoria e com o nome mais parecido. O link de afiliado é sempre gerado por você no "
                  "ML Afiliados.").font = F_SUB
    return r + 2


# ---------------------------------------------------------------- origem e data das visitas (dados brutos do rastreador)
ORDEM_CLASSE = ["Externo (divulgação)", "Anúncio pago", "Interno (botões do site)", "Direto / sem origem", "Teste"]


def _classe_origem(o, camp, cont, meio):
    txt = (camp + cont).lower()
    if o in ("localhost", "127.0.0.1", "teste") or "teste_rastreio" in txt:
        return "Teste"
    if meio == "paid":
        return "Anúncio pago"
    if o == "site":
        return "Interno (botões do site)"
    if o == "":
        return "Direto / sem origem"
    return "Externo (divulgação)"


def _rotulo_origem(o, meio, cont):
    base = {"w": "WhatsApp (link l.wl.co)", "ig": "Instagram", "instagram": "Instagram", "whatsapp": "WhatsApp",
            "facebook": "Facebook", "tiktok": "TikTok", "yahoo": "Yahoo (busca)", "site": "Site (botões da home)",
            "": "Direto / sem origem"}.get(o, o.capitalize())
    detalhe = {"stories": "Stories", "canal": "Canal", "perfil": "perfil", "dm": "Direct", "video": "vídeo",
               "paid": "anúncio pago"}.get(meio, meio)
    if cont == "link_in_bio":
        detalhe = "link da bio"
    return f"{base} · {detalhe}" if detalhe else base


def ler_origens(fuso_h):
    """De onde vieram as visitas e os cliques no ML e em que dia, direto do último acessos_*.csv (1 visita = 1 sessão;
    o clique herda a origem da sessão dele; dia no fuso de Brasília).
    Devolve (lista de grupos, índice (origem bruta, campanha, conteúdo) -> (primeiro, último))."""
    arqs = sorted(glob.glob(os.path.join(RELAT, "dados_acessos", "acessos_*.csv")))
    if not arqs:
        return [], {}
    with open(arqs[-1], encoding="utf-8-sig") as fh:
        linhas = list(csv.DictReader(fh, delimiter=";"))

    def quando(r):
        try:
            return datetime.strptime(r["criado_em"][:19], "%Y-%m-%d %H:%M:%S") + timedelta(hours=fuso_h)
        except (ValueError, KeyError):
            return None

    def chave(r):
        return ((r.get("origem") or "").strip().lower(), (r.get("campanha") or "").strip(),
                (r.get("conteudo") or "").strip(), (r.get("meio") or "").strip().lower())
    grupos, sessao_chave = {}, {}
    for r in linhas:
        if r.get("tipo") != "visita":
            continue
        t = quando(r)
        if t is None:
            continue
        k = chave(r)
        g = grupos.setdefault(k, {"sess": set(), "dias": {}, "cl": set(), "cl_dias": {}})
        sess = r.get("sessao") or r.get("id")
        g["sess"].add(sess)
        g["dias"].setdefault(t.date(), set()).add(sess)
        sessao_chave.setdefault(r.get("sessao") or "", k)
    for r in linhas:  # cliques no ML: origem = a da sessão onde ocorreram
        if r.get("tipo") != "clique":
            continue
        t = quando(r)
        k = sessao_chave.get(r.get("sessao") or "") or chave(r)
        if t is None or _classe_origem(k[0], k[1], k[2], k[3]) == "Teste":
            continue
        g = grupos.setdefault(k, {"sess": set(), "dias": {}, "cl": set(), "cl_dias": {}})
        g["cl"].add(r["id"])
        g["cl_dias"].setdefault(t.date(), set()).add(r["id"])
    lista, indice = [], {}
    for (o, camp, cont, meio), g in grupos.items():
        corte = datetime.now().date() - timedelta(days=30)
        dias_tudo = sorted((d, len(sv)) for d, sv in g["dias"].items())
        dias_cl_tudo = sorted((d, len(sv)) for d, sv in g["cl_dias"].items())
        antigas = sum(n for d, n in dias_tudo if d < corte)  # acima de 30 dias: só o total
        antigas_cl = sum(n for d, n in dias_cl_tudo if d < corte)
        dias = [(d, n) for d, n in dias_tudo if d >= corte]
        dias_cl = [(d, n) for d, n in dias_cl_tudo if d >= corte]
        todos = [d for d, _ in dias_tudo] + [d for d, _ in dias_cl_tudo]
        if not todos:
            continue
        lista.append({"classe": _classe_origem(o, camp, cont, meio), "origem": _rotulo_origem(o, meio, cont),
                      "campanha": camp or "—", "conteudo": cont or "—", "visitas": len(g["sess"]),
                      "primeiro": dias_tudo[0][0] if dias_tudo else None, "ultimo": dias_tudo[-1][0] if dias_tudo else None,
                      "dias": dias, "antigas": antigas,
                      "cliques": len(g["cl"]), "primeiro_cl": dias_cl_tudo[0][0] if dias_cl_tudo else None,
                      "ultimo_cl": dias_cl_tudo[-1][0] if dias_cl_tudo else None, "dias_cl": dias_cl, "antigas_cl": antigas_cl})
        indice[(o, camp, cont)] = (min(todos), max(todos))
    lista.sort(key=lambda x: (ORDEM_CLASSE.index(x["classe"]), x["primeiro"] or datetime.max.date(), -x["visitas"], x["origem"]))
    return lista, indice


def visitas_acumuladas_distintas():
    """Total de visitas (1 visita = 1 sessão DISTINTA) desde o início do rastreador. NUNCA DIMINUI:
    junta as sessões de TODOS os acessos_*.csv (cada cópia pode cobrir um período diferente: 30 dias ou o histórico inteiro)
    e, por garantia, guarda o maior valor já visto em dados_acessos/_acumulado_visitas.json (o total não pode cair).
    Ignora sessões que só têm eventos de teste local."""
    pasta = os.path.join(RELAT, "dados_acessos")
    sess = set()
    for arq in glob.glob(os.path.join(pasta, "acessos_*.csv")):
        try:
            with open(arq, encoding="utf-8-sig") as fh:
                for r in csv.DictReader(fh, delimiter=";"):
                    if r.get("tipo") != "visita":
                        continue
                    if _classe_origem((r.get("origem") or "").strip().lower(), (r.get("campanha") or "").strip(),
                                      (r.get("conteudo") or "").strip(), (r.get("meio") or "").strip().lower()) == "Teste":
                        continue
                    sess.add(r.get("sessao") or r.get("id"))
        except OSError:
            continue
    estado = os.path.join(pasta, "_acumulado_visitas.json")
    anterior = 0
    try:
        with open(estado, encoding="utf-8") as fh:
            anterior = int(json.load(fh).get("max", 0))
    except (OSError, ValueError):
        pass
    total = max(len(sess), anterior)
    try:
        with open(estado, "w", encoding="utf-8") as fh:
            json.dump({"max": total, "atualizado": datetime.now().strftime("%Y-%m-%d %H:%M")}, fh)
    except OSError:
        pass
    return total


def visitas_por_hora_24h():
    """Ritmo de visitas: sessões distintas das últimas 24 h dos dados (a partir da visita mais recente do acessos_*.csv mais
    novo) ÷ 24. Nunca é negativo. Ignora sessões de teste local."""
    arqs = sorted(glob.glob(os.path.join(RELAT, "dados_acessos", "acessos_*.csv")))
    if not arqs:
        return 0.0
    tempos = {}
    with open(arqs[-1], encoding="utf-8-sig") as fh:
        for r in csv.DictReader(fh, delimiter=";"):
            if r.get("tipo") != "visita":
                continue
            if _classe_origem((r.get("origem") or "").strip().lower(), (r.get("campanha") or "").strip(),
                              (r.get("conteudo") or "").strip(), (r.get("meio") or "").strip().lower()) == "Teste":
                continue
            try:
                t = datetime.strptime(r["criado_em"][:19], "%Y-%m-%d %H:%M:%S")
            except (ValueError, KeyError):
                continue
            k = r.get("sessao") or r.get("id")
            tempos[k] = min(tempos.get(k, t), t)
    if not tempos:
        return 0.0
    fim = max(tempos.values())
    n = sum(1 for t in tempos.values() if t >= fim - timedelta(hours=24))
    return round(n / 24.0, 1)


def _datas_origem(indice, canal, camp, cont):
    """Primeiro e último dia de uma linha da aba Campanhas (casa pelo começo do conteúdo, que o relatório pode cortar)."""
    canal = (canal or "").strip().lower()
    camp = "" if camp in (None, "—") else str(camp).strip()
    cont = "" if cont in (None, "—") else str(cont).strip()
    achados = [v for (o, c, ct), v in indice.items()
               if o == canal and c == camp and (ct == cont or (cont and (ct.startswith(cont) or cont.startswith(ct))))]
    if not achados:
        return None, None
    return min(a[0] for a in achados), max(a[1] for a in achados)


def _dias_texto(dias, antigas=0):
    """Dias dos últimos 30 dias, um a um; o que passou de 30 dias entra como um total só."""
    t = "; ".join(f"{d:%d/%m} ({n})" for d, n in dias)
    if antigas:
        t = (t + "; " if t else "") + f"acima de 30 dias: {antigas} no total"
    return t


def ler_pinterest():
    """Números lidos no próprio Pinterest (dados_pinterest\\pinterest_numeros.csv): vale a leitura mais nova de cada Pin."""
    caminho = os.path.join(RELAT, "dados_pinterest", "pinterest_numeros.csv")
    pins = {}
    if not os.path.exists(caminho):
        return []
    with open(caminho, encoding="utf-8-sig") as fh:
        for r in csv.DictReader(fh, delimiter=";"):
            try:
                quando = datetime.strptime(r["colhido_em"], "%d/%m/%Y %H:%M")
                item = int(r["item"])
                linha = {"item": item, "titulo": r["titulo"], "quando": quando, "visualizacoes": int(r["visualizacoes"]),
                         "salvos": int(r["salvos"]), "cliques": int(r["cliques"])}
            except (ValueError, KeyError, TypeError):
                continue
            if item not in pins or quando >= pins[item]["quando"]:
                pins[item] = linha
    return list(pins.values())


def quadro_score(wb, ignorar, fuso_h):
    """22/12/2026 (dono): 1ª página do PDF = todos os anúncios do blog com o score por mês (até 12 meses).
    Score = visitas que clicaram no anúncio para vê-lo no Mercado Livre (1 por sessão por mês; testes fora)."""
    norm = lambda t: re.sub(r"\W+", " ", re.sub(r"^\s*\d+\s*\.", "", (t or "").split(" · ")[0].split("⭐")[0])).strip().lower()
    ref = lambda u: (re.search(r"[?&]ref=([^&]{20,})", u or "") or [None, None])[1]
    arq_hist = os.path.join(RELAT, "dados_acessos", "_score_cliques.json")
    try:
        with open(arq_hist, encoding="utf-8") as f:
            cliques = json.load(f)
    except (OSError, ValueError):
        cliques = {}
    arqs = glob.glob(os.path.join(RELAT, "**", "acessos_*.csv"), recursive=True)
    for a in sorted(arqs):
        with open(a, encoding="utf-8-sig") as f:
            for r in csv.DictReader(f, delimiter=";"):
                if r.get("tipo") != "clique" or (r.get("origem") or "").lower() == "teste":
                    continue
                try:
                    t = datetime.strptime(r["criado_em"][:19], "%Y-%m-%d %H:%M:%S") + timedelta(hours=fuso_h)
                except (ValueError, KeyError):
                    continue
                cliques[r["id"]] = [f"{t:%Y-%m}", r.get("sessao") or r["id"], r.get("visitante") or "",
                                    r.get("link") or "", r.get("produto") or ""]
    with open(arq_hist, "w", encoding="utf-8") as f:
        json.dump(cliques, f, ensure_ascii=False)
    status = sorted(glob.glob(os.path.join(RELAT, "anuncios_status", "status_anuncios_*.csv")))
    if not status:
        return
    with open(status[-1], encoding="utf-8-sig") as f:
        ads = list(csv.DictReader(f, delimiter=";"))
    por_link = {a["link_afiliado"]: i for i, a in enumerate(ads)}
    por_nome = {}
    por_ref = {ref(a["link_afiliado"]): i for i, a in enumerate(ads) if ref(a["link_afiliado"])}
    for i, a in enumerate(ads):
        for c in ("titulo_ml", "titulo_card", "nome_no_blog"):
            if norm(a.get(c)):
                por_nome.setdefault(norm(a[c]), i)
    hoje = datetime.now()
    todos = [f"{(hoje.year * 12 + hoje.month - 1 - k) // 12}-{(hoje.year * 12 + hoje.month - 1 - k) % 12 + 1:02d}"
             for k in range(11, -1, -1)]
    primeiro = min((c[0] for c in cliques.values()), default=todos[-1])
    meses = [m for m in todos if m >= primeiro]
    score, fora = [{} for _ in ads], set()
    for mes, sess, visitante, link, produto in cliques.values():
        if mes not in meses or str(ignorar.get(visitante, "")).upper() == "S":
            continue
        i = por_link.get(link, por_nome.get(norm(produto)))
        if i is None and ref(link):   # link longo gravado cortado pelo rastreador
            i = por_ref.get(ref(link), next((v for k, v in por_ref.items() if k.startswith(ref(link))), None))
        if i is None:
            fora.add((mes, sess, link))
        else:
            score[i].setdefault(mes, set()).add(sess)
    linhas = [[int(a["item"]), a["nome_no_blog"].split(" · ")[0]] + [len(score[i].get(m, ())) for m in meses]
              for i, a in enumerate(ads)]
    for l in linhas:
        l.append(sum(l[2:]))
    linhas.sort(key=lambda l: (-l[-1], l[0]))
    nomes = "Jan Fev Mar Abr Mai Jun Jul Ago Set Out Nov Dez".split()
    cols = ["Posição", "Item", "Anúncio"] + [f"{nomes[int(m[5:]) - 1]}/{m[2:4]}" for m in meses] + ["Total"]
    ws = wb.create_sheet("Score_Anuncios", 0)
    ws["A1"], ws["A1"].font = f"Score de visitas por anúncio — atualizado em {hoje:%d/%m/%Y %H:%M}", F_SEC
    com = sum(1 for l in linhas if l[-1])
    ws["A2"] = (f"{len(linhas)} anúncios no blog · {com} com visita · {len(linhas) - com} sem visita · "
                f"{sum(l[-1] for l in linhas)} visitas no total · {len(fora)} em anúncios que já saíram do blog")
    ws["A3"] = "Score = quantas visitas abriram o anúncio pelo blog (1 por visita no mês; testes não contam). Até 12 meses."
    ws["A2"].font = ws["A3"].font = F_SUB
    cabecalho(ws, cols, [8, 6, 62] + [9] * len(meses) + [9], linha=4, congelar=False)
    for k, l in enumerate(linhas, start=1):
        for c, v in enumerate([k] + l, start=1):
            cel = ws.cell(4 + k, c, v)
            cel.font, cel.border = F_N, BORDA
            if c != 3:
                cel.alignment = Alignment(horizontal="center")
    ws.freeze_panes = "A5"
    ws.print_title_rows = "4:4"
    ws.page_setup.paperSize, ws.page_setup.orientation = 9, "portrait"
    ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_margins.left = ws.page_margins.right = 0.3
    ws.oddFooter.center.text = "Score por anúncio - página &P"
    print(f"  Score por anúncio: {len(linhas)} anúncios, {com} com visita, meses {meses[0]} a {meses[-1]}")


def _programa_relatorio():
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "relatorio_acessos", os.path.join(os.path.dirname(os.path.abspath(__file__)), "3_relatorio_acessos_anuncios.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def baixar_acessos_agora():
    """Baixa os acessos do blog (só leitura) para o painel não usar dados velhos. Sem internet, segue com a última cópia."""
    try:
        r3 = _programa_relatorio()
        with open(r3.CONFIG, encoding="utf-8") as f:
            cfg = json.load(f)
        cfg.setdefault("site", r3.SITE_PADRAO)
        r3.salvar_copia(r3.baixar_dados(cfg, 30))
        print("  Acessos do blog baixados agora.")
    except (Exception, SystemExit) as e:
        print("  ! não foi possível baixar os acessos agora; uso a última cópia ->", e)


def quadro_visitas_30_dias(wb, fuso_h):
    """24/12/2026 (dono): 1ª parte do PDF = Facebook e Instagram nos últimos 30 dias, um dia por linha, hoje em cima.
    Visitas = páginas vistas; visitantes = aparelho/navegador; cliques = para o Mercado Livre; testes fora."""
    canal = _programa_relatorio().canal
    eventos = {}
    for a in sorted(glob.glob(os.path.join(RELAT, "dados_acessos", "acessos_*.csv"))):
        with open(a, encoding="utf-8-sig") as f:
            for r in csv.DictReader(f, delimiter=";"):
                eventos[r["id"]] = r
    redes = ("facebook", "instagram")
    hoje = datetime.now().date()
    dias = [hoje - timedelta(days=i) for i in range(30)]
    conta = {(d, c): [0, set(), 0] for d in dias for c in redes}
    total = {c: [0, set(), 0] for c in redes}
    ultimo = None
    for r in eventos.values():
        try:
            t = datetime.strptime(r["criado_em"][:19], "%Y-%m-%d %H:%M:%S") + timedelta(hours=fuso_h)
        except (ValueError, KeyError):
            continue
        ultimo = max(ultimo or t, t)
        c = canal(r)
        if (t.date(), c) not in conta:
            continue
        for x in (conta[(t.date(), c)], total[c]):
            if r.get("tipo") == "visita":
                x[0] += 1
                x[1].add(r.get("visitante") or r.get("id"))
            elif r.get("tipo") == "clique":
                x[2] += 1
    ws = wb.create_sheet("Visitas_30_Dias", 0)
    for letra, larg in zip("ABCDEFG", (18, 11, 13, 14, 11, 13, 14)):
        ws.column_dimensions[letra].width = larg
    ws["A1"], ws["A1"].font = "FACEBOOK E INSTAGRAM · últimos 30 dias", Font(name=FONTE, size=16, bold=True, color=AZUL)
    ws["A2"] = (f"Montado em {datetime.now():%d/%m/%Y %H:%M} (Brasília). "
                + (f"Último acesso registrado: {ultimo:%d/%m %H:%M}." if ultimo else "Sem dados de acesso."))
    ws["A3"] = "Visitas = páginas vistas · Visitantes = aparelho/navegador (não são pessoas) · Cliques = para o Mercado Livre."
    ws["A2"].font = ws["A3"].font = Font(name=FONTE, size=9, color="595959")

    def linha(n, valores, fundo=None, negrito=False, cor="000000"):
        for ci, v in enumerate(valores, start=1):
            cel = ws.cell(n, ci, v)
            cel.border, cel.alignment = BORDA, CENTRO
            cel.font = Font(name=FONTE, size=10, bold=negrito, color=cor)
            if fundo:
                cel.fill = fundo
        ws.row_dimensions[n].height = 17

    linha(4, ["Dia", "Facebook", "", "", "Instagram", "", ""], FILL_H, True, "FFFFFF")
    linha(5, ["", "Visitas", "Visitantes", "Cliques ML", "Visitas", "Visitantes", "Cliques ML"], FILL_H, True, "FFFFFF")
    for faixa in ("A4:A5", "B4:D4", "E4:G4"):
        ws.merge_cells(faixa)
    semana = "Seg Ter Qua Qui Sex Sáb Dom".split()
    for n, d in enumerate(dias, start=6):
        vals = [f"{semana[d.weekday()]} {d:%d/%m}" + (" (hoje)" if d == hoje else "")]
        for c in redes:
            x = conta[(d, c)]
            vals += [x[0], len(x[1]), x[2]]
        linha(n, vals, FILL_KPI if d == hoje else None, d == hoje)
    vals = ["TOTAL 30 dias"]
    for c in redes:
        vals += [total[c][0], len(total[c][1]), total[c][2]]
    linha(36, vals, FILL_KPI, True)
    ws["A37"] = "No total, cada aparelho conta uma vez nos 30 dias (por isso não é a soma dos dias)."
    ws["A37"].font = Font(name=FONTE, size=9, color="595959")
    ws.print_area = "A1:G37"
    ws.page_setup.paperSize, ws.page_setup.orientation = 9, "portrait"
    ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 1
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_options.horizontalCentered = True
    ws.page_margins.left = ws.page_margins.right = 0.3
    print("  Quadro Facebook/Instagram (30 dias): " + " · ".join(
        f"{c} {total[c][0]} visitas, {total[c][2]} cliques" for c in redes))


def montar(rels, vendas, preservado, avisos, anuncios=None, hist_anuncios=None):
    ult = rels[-1]
    metas = {nome: preservado["metas"].get(nome, val) for nome, val, _, _ in METAS_PADRAO}
    janela = int(metas.get("Janela de atribuição: dias entre o clique no blog e a compra") or 7)
    fuso_h = float(metas.get("Fuso horário dos eventos do blog (horas em relação ao UTC)") or -3)
    for v in ult["visitantes"]:  # eventos de diagnóstico (origem "teste") nunca contam como público
        if str(v.get("canal", "")).lower() == "teste":
            preservado["ignorar"].setdefault(v["id"], "S")
    compra_de, visitante_do_pedido = atribuir_vendas(ult["visitantes"], vendas, fuso_h, janela, preservado["ignorar"])
    baixar_acessos_agora()
    origens, indice_origens = ler_origens(fuso_h)
    wb = Workbook()
    wb.remove(wb.active)
    painel = wb.create_sheet("Painel")

    # ---------- Metas (entradas do usuário)
    ws = wb.create_sheet("Metas")
    ws["A1"], ws["A1"].font = "Metas e premissas (células amarelas com texto azul = você pode alterar)", F_SEC
    ws["A2"], ws["A2"].font = "Os valores aqui alimentam as projeções e os alertas do Painel. São preservados ao atualizar.", F_SUB
    cabecalho(ws, ["Item", "Valor", "Nota / fonte"], [62, 16, 80], linha=3, congelar=False)
    nome_meta = {}
    for i, (nome, val, fmt, nota) in enumerate(METAS_PADRAO, start=4):
        ws.cell(i, 1, nome).font = F_N
        c = ws.cell(i, 2)
        entrada(c, metas[nome])
        c.number_format = fmt
        ws.cell(i, 3, nota).font = F_SUB
        for ci in (1, 3):
            ws.cell(i, ci).border = BORDA
        nome_meta[nome] = f"Metas!$B${i}"
    M_FUSO, M_CTR, M_CONV, M_COM, M_SEMANA, M_BF, M_CEL = [nome_meta[n] for n, *_ in METAS_PADRAO[:7]]

    # ---------- Quadros (1 linha por relatório HTML)
    ws = wb.create_sheet("Quadros")
    col = ["Nº", "Arquivo", "Data/hora", "Rótulo", "Ao vivo", "Visitas", "Visitantes", "Vindas de link",
           "Cliques", "Possíveis compras", "Vendas aprovadas", "Vendas pendentes", "Outras páginas",
           "Δ Visitas", "Δ Cliques", "Horas desde anterior", "Visitas por hora", "Cliques por visita",
           "Cliques por visitante", "Observação"]
    cabecalho(ws, col, [5, 42, 16, 12, 8, 8, 10, 10, 8, 10, 10, 10, 10, 9, 9, 11, 10, 10, 11, 40])
    for i, rel in enumerate(rels, start=2):
        q = rel["q"]
        valores = [i - 1, q["arquivo"], q["gerado"], q["gerado"].strftime("%d/%m %H:%M"), q["ao_vivo"], q["visitas"],
                   q["visitantes"], q["vindas_link"], q["cliques"], q["possiveis"], q["aprovadas"], q["pendentes"],
                   q["outras_paginas"]]
        for ci, v in enumerate(valores, start=1):
            ws.cell(i, ci, v)
        if i == 2:
            for ci in (14, 15, 16, 17):
                ws.cell(i, ci, None)
        else:
            ws.cell(i, 14, f"=F{i}-F{i-1}")
            ws.cell(i, 15, f"=I{i}-I{i-1}")
            ws.cell(i, 16, f"=(C{i}-C{i-1})*24")
            ws.cell(i, 17, f"=IFERROR(N{i}/P{i},0)")
        ws.cell(i, 18, f"=IFERROR(I{i}/F{i},0)")
        ws.cell(i, 19, f"=IFERROR(I{i}/G{i},0)")
        entrada(ws.cell(i, 20), preservado["obs"].get(q["arquivo"]))
    nq = len(rels) + 1
    corpo(ws, 2, nq, len(col), {3: "dd/mm/yyyy hh:mm", 16: "0.0", 17: "0.0", 18: "0%", 19: "0.0"})
    tabela(ws, "tbQuadros", len(col), nq)
    ws.conditional_formatting.add(f"Q2:Q{nq}", DataBarRule(start_type="min", end_type="max", color="5B9BD5"))

    # ---------- Campanhas (último relatório)
    ws = wb.create_sheet("Campanhas")
    col = ["Tipo", "Canal", "Campanha", "Conteúdo", "Rótulo", "Visitas", "Visitantes", "Cliques", "Taxa de clique",
           "Possíveis compras", "Vendas aprovadas", "Comissão aprovada", "Classificação", "Primeiro dia", "Último dia"]
    cabecalho(ws, col, [26, 10, 20, 20, 30, 8, 10, 8, 11, 11, 11, 12, 14, 12, 12])
    for i, c in enumerate(ult["campanhas"], start=2):
        rot = c["canal"] + (" · " + c["conteudo"] if c["conteudo"] and c["conteudo"] != "—" else "")
        for ci, v in enumerate([c["tipo"], c["canal"], c["campanha"], c["conteudo"], rot, c["visitas"],
                                c["visitantes"], c["cliques"]], start=1):
            ws.cell(i, ci, v)
        ws.cell(i, 9, f"=IFERROR(H{i}/F{i},0)")
        ws.cell(i, 10, c["possiveis"])
        ws.cell(i, 11, c["aprovadas"])
        ws.cell(i, 12, c["comissao"])
        ws.cell(i, 13, f'=IF(B{i}="direto","Direto",IF(B{i}="site","Interno",'
                       f'IF(OR(ISNUMBER(SEARCH("teste",C{i}&D{i})),ISNUMBER(SEARCH("127.0.0.1",B{i})),'
                       f'ISNUMBER(SEARCH("localhost",B{i}))),"Teste","Externo")))')
        d1, d2 = _datas_origem(indice_origens, c["canal"], c["campanha"], c["conteudo"])
        ws.cell(i, 14, d1)
        ws.cell(i, 15, d2)
    nc = len(ult["campanhas"]) + 1
    corpo(ws, 2, nc, len(col), {9: "0%", 12: '"R$" #,##0.00', 14: "dd/mm/yyyy", 15: "dd/mm/yyyy"})
    tabela(ws, "tbCampanhas", len(col), nc)
    ws.conditional_formatting.add(f"H2:H{nc}", DataBarRule(start_type="num", start_value=0, end_type="max", color="F4B183"))
    ws.cell(nc + 2, 1, "Classificação: Interno = botões da própria home (utm_source=site); Teste = campanha com 'teste' ou vinda de 127.0.0.1/localhost (painel local); "
                       "Externo = divulgação real (TikTok, Instagram, WhatsApp...); Direto = sem etiqueta.").font = F_SUB

    # ---------- Produtos
    # ---------- Origem_Visitas: de onde vieram as visitas e em que dia (dados brutos do rastreador)
    ws = wb.create_sheet("Origem_Visitas")
    col = ["Classe", "Origem", "Campanha", "Conteúdo", "Visitas", "Primeiro dia", "Último dia", "Dias com visita (nº de visitas)",
           "Cliques no ML", "Primeiro clique", "Último clique", "Dias com clique (nº de cliques)"]
    cabecalho(ws, col, [24, 30, 18, 44, 8, 12, 12, 60, 10, 12, 12, 50])
    for i, g in enumerate(origens, start=2):
        for ci, v in enumerate([g["classe"], g["origem"], g["campanha"], g["conteudo"], g["visitas"], g["primeiro"],
                                g["ultimo"], _dias_texto(g["dias"], g["antigas"]), g["cliques"], g["primeiro_cl"], g["ultimo_cl"],
                                _dias_texto(g["dias_cl"], g["antigas_cl"])], start=1):
            ws.cell(i, ci, v)
    no = max(len(origens), 1) + 1
    corpo(ws, 2, no, len(col), {6: "dd/mm/yyyy", 7: "dd/mm/yyyy", 10: "dd/mm/yyyy", 11: "dd/mm/yyyy"})
    tabela(ws, "tbOrigens", len(col), no)
    ws.cell(no + 2, 1, "1 visita = 1 sessão, contada nos dados brutos do rastreador (acessos_*.csv mais recente); dia no fuso de Brasília. "
                       "Inclui origens sem etiqueta UTM (ex.: Facebook, link da bio). Teste = acessos do painel local.").font = F_SUB

    ws = wb.create_sheet("Visitas_por_Dia")
    col = ["Dia", "Classe", "Origem", "Campanha", "Conteúdo", "Visitas", "Cliques no ML"]
    cabecalho(ws, col, [12, 24, 30, 18, 44, 8, 12])
    por_dia = {}
    for g in origens:
        for d, n in g["dias"]:
            por_dia.setdefault((d, g["classe"], g["origem"], g["campanha"], g["conteudo"]), [0, 0])[0] += n
        for d, n in g["dias_cl"]:
            por_dia.setdefault((d, g["classe"], g["origem"], g["campanha"], g["conteudo"]), [0, 0])[1] += n
    linhas_dia = [(*k, v[0], v[1]) for k, v in por_dia.items()]
    linhas_dia.sort(key=lambda x: (x[0], ORDEM_CLASSE.index(x[1]), -x[5]))  # cronológico: do mais antigo ao mais novo
    for g in origens:  # acima de 30 dias: só o total
        if g["antigas"] or g["antigas_cl"]:
            linhas_dia.append(("Acima de 30 dias", g["classe"], g["origem"], g["campanha"], g["conteudo"], g["antigas"], g["antigas_cl"]))
    for i, lin_d in enumerate(linhas_dia, start=2):
        for ci, v in enumerate(lin_d, start=1):
            ws.cell(i, ci, v)
    nv = max(len(linhas_dia), 1) + 1
    corpo(ws, 2, nv, len(col), {1: "dd/mm/yyyy"})  # linhas "Acima de 30 dias" ficam como texto
    tabela(ws, "tbVisitasDia", len(col), nv)

    ws = wb.create_sheet("Produtos")
    col = ["#", "Produto", "Cliques", "% dos cliques", "Principais origens"]
    cabecalho(ws, col, [5, 70, 9, 12, 45])
    for i, p in enumerate(ult["produtos"], start=2):
        ws.cell(i, 1, i - 1)
        ws.cell(i, 2, p["produto"])
        ws.cell(i, 3, p["cliques"])
        ws.cell(i, 4, f"=IFERROR(C{i}/SUM($C$2:$C${len(ult['produtos']) + 1}),0)")
        ws.cell(i, 5, p["origens"])
    npd = len(ult["produtos"]) + 1
    corpo(ws, 2, npd, len(col), {4: "0%"})
    tabela(ws, "tbProdutos", len(col), npd)
    ws.conditional_formatting.add(f"C2:C{npd}", DataBarRule(start_type="num", start_value=0, end_type="max", color="A9D18E"))

    # ---------- Anúncios (situação no Mercado Livre)
    anuncios, hist_anuncios = anuncios or [], hist_anuncios or []
    ws = wb.create_sheet("Anuncios")
    col = ["Item", "Nome no blog", "Descrição do anúncio", "Situação", "Nº do anúncio (MLB)", "Catálogo (MLB)",
           "Aviso do ML", "Motivo provável", "Ação sugerida", "Preço no ML (R$)", "Cliques no blog",
           "Situação anterior", "Mudou?", "Verificado em", "Link do anúncio", "Link de afiliado"]
    cabecalho(ws, col, [6, 30, 55, 20, 17, 15, 40, 45, 45, 13, 10, 18, 9, 16, 40, 30])
    for i, a in enumerate(anuncios, start=2):
        catalogo = a.get("catalogo_mlb") or a.get("catalogo_no_blog") or ""
        valores = [a["_item"], a.get("nome_no_blog", ""), a.get("titulo_ml") or a.get("titulo_card", ""), a["status"],
                   a.get("anuncio_mlb", ""), catalogo, a.get("aviso_ml", ""), a.get("motivo_provavel", ""),
                   a.get("acao_sugerida", ""), _valor(a.get("preco_ml"))]
        for ci, v in enumerate(valores, start=1):
            ws.cell(i, ci, v)
        pb, pc = f"Produtos!$B$2:$B${npd}", f"Produtos!$C$2:$C${npd}"
        ws.cell(i, 11, f'=IF(B{i}="",0,SUMPRODUCT({pc},--((ISNUMBER(SEARCH(B{i},{pb}))'
                       f'+(LEFT({pb},25)=LEFT(C{i},25))*(LEN(C{i})>=25))>0)))')
        ws.cell(i, 12, a.get("_anterior", ""))
        ws.cell(i, 13, f'=IF(L{i}="","novo",IF(L{i}=D{i},"","MUDOU"))')
        ws.cell(i, 14, a["_dt"])
        for ci, chave in ((15, "url_anuncio"), (16, "link_afiliado")):
            url = a.get(chave, "")
            c = ws.cell(i, ci, url)
            if url:
                c.hyperlink = url
    na = max(len(anuncios) + 1, 2)
    corpo(ws, 2, na, len(col), {10: '"R$" #,##0.00', 14: "dd/mm/yyyy hh:mm"})
    for r in range(2, na + 1):
        for ci in (3, 7, 8, 9):
            ws.cell(r, ci).alignment = QUEBRA
        for ci in (15, 16):
            ws.cell(r, ci).font = Font(name=FONTE, size=9, color="0563C1", underline="single")
    tabela(ws, "tbAnuncios", len(col), na)
    faixa = f"D2:D{na}"
    ws.conditional_formatting.add(faixa, CellIsRule(operator="equal", formula=['"Ativo"'], fill=FILL_OK))
    ws.conditional_formatting.add(faixa, CellIsRule(operator="equal", formula=['"Pausado"'],
                                                    fill=PatternFill("solid", fgColor="FCE4D6")))
    ws.conditional_formatting.add(faixa, FormulaRule(formula=['AND(D2<>"",D2<>"Ativo",D2<>"Pausado")'], fill=FILL_RUIM))
    ws.conditional_formatting.add(f"M2:M{na}", CellIsRule(operator="equal", formula=['"MUDOU"'], fill=FILL_RUIM,
                                                          font=Font(bold=True)))
    ws.cell(na + 2, 1, "Situação lida na página pública do link de afiliado (6_verificar_anuncios.py). O Mercado Livre não "
                       "mostra publicamente o motivo de um anúncio ser pausado ou retirado; a coluna Motivo provável é uma "
                       "estimativa. Problemas aparecem primeiro.").font = F_SUB
    if not anuncios:
        ws.cell(2, 2, "Ainda não há verificação: rode o ATUALIZAR_PAINEL.bat (etapa de verificação dos anúncios).").font = F_SUB

    ws = wb.create_sheet("Anuncios_Hist")
    col = ["Verificado em", "Item", "Nome no blog", "Situação", "Nº do anúncio (MLB)", "Aviso do ML"]
    cabecalho(ws, col, [16, 6, 40, 22, 18, 60])
    hist = sorted(hist_anuncios, key=lambda r: (r["_dt"], r["_item"]), reverse=True)
    for i, a in enumerate(hist, start=2):
        for ci, v in enumerate([a["_dt"], a["_item"], a.get("nome_no_blog", ""), a["status"], a.get("anuncio_mlb", ""),
                                a.get("aviso_ml", "")], start=1):
            ws.cell(i, ci, v)
    nh = max(len(hist) + 1, 2)
    corpo(ws, 2, nh, len(col), {1: "dd/mm/yyyy hh:mm"})
    tabela(ws, "tbAnunciosHist", len(col), nh)
    ws.conditional_formatting.add(f"D2:D{nh}", FormulaRule(formula=['AND(D2<>"",D2<>"Ativo")'], fill=FILL_RUIM))

    # ---------- Visitantes
    ws = wb.create_sheet("Visitantes")
    col = ["Visitante", "Último acesso (UTC)", "1º acesso (UTC)", "Último acesso (Brasília)", "Canal", "Origem",
           "Aparelho", "Sistema", "Visitas", "Cliques", "Produtos clicados", "Intenção", "Possível compra",
           "Sugestão", "Ignorar (S/N)", "Situação da compra", "Pedido atribuído"]
    cabecalho(ws, col, [11, 16, 16, 18, 9, 20, 12, 18, 8, 8, 60, 9, 10, 16, 11, 30, 18])
    hoje = datetime.now().date()
    for i, v in enumerate(ult["visitantes"], start=2):
        for ci, x in enumerate([v["id"], v["ultimo"], v["primeiro"]], start=1):
            ws.cell(i, ci, x)
        ws.cell(i, 4, f"=IF(B{i}=\"\",\"\",B{i}+{M_FUSO}/24)")
        for ci, x in enumerate([v["canal"], v["origem"], v["aparelho"], v["sistema"], v["visitas"], v["cliques"],
                                v["produtos"], v["intencao"], v["possivel"]], start=5):
            ws.cell(i, ci, x)
        ws.cell(i, 14, f'=IF(AND(G{i}="computador",I{i}>=3),"provável teste",IF(ISNUMBER(SEARCH("teste",F{i})),"teste",""))')
        entrada(ws.cell(i, 15), preservado["ignorar"].get(v["id"]))
        venda = compra_de.get(v["id"])
        if str(preservado["ignorar"].get(v["id"], "")).upper() == "S":
            situacao = ""
        elif venda:
            situacao = ("✖ Compra cancelada" if venda["status"] == "Cancelada" else
                        "✔ Compra confirmada" + (" (aprovada)" if venda["status"] == "Aprovada" else " (em revisão)"))
            ws.cell(i, 17, venda.get("pedido") or "sem nº")
        elif v["possivel"] == "S" and v["ultimo"]:
            prazo = (v["ultimo"] + timedelta(hours=fuso_h)).date() + timedelta(days=janela)
            situacao = (f"⏳ Aguardando venda até {prazo:%d/%m}" if hoje <= prazo
                        else "✖ Não converteu (pelas vendas importadas)")
        else:
            situacao = ""
        ws.cell(i, 16, situacao)
    nv = len(ult["visitantes"]) + 1
    corpo(ws, 2, nv, len(col), {2: "dd/mm/yyyy hh:mm", 3: "dd/mm/yyyy hh:mm", 4: "dd/mm/yyyy hh:mm"})
    tabela(ws, "tbVisitantes", len(col), nv)
    ws.conditional_formatting.add(f"A2:Q{nv}", FormulaRule(formula=[f'$O2="S"'], font=Font(color="999999", italic=True)))
    ws.conditional_formatting.add(f"P2:P{nv}", FormulaRule(formula=['LEFT($P2,1)="✔"'], fill=FILL_OK))
    ws.conditional_formatting.add(f"P2:P{nv}", FormulaRule(formula=['LEFT($P2,1)="⏳"'], fill=FILL_NOTA))
    ws.conditional_formatting.add(f"P2:P{nv}", FormulaRule(formula=['LEFT($P2,1)="✖"'], fill=FILL_RUIM))
    ws.cell(nv + 2, 1, "Coluna 'Ignorar (S/N)': digite S nos acessos seus ou de teste. O Painel passa a calcular "
                       "visitantes, cliques e possíveis compras REAIS sem eles. O valor é mantido ao atualizar.").font = F_SUB
    ws.cell(nv + 3, 1, f"Situação da compra: quando uma venda registrada (aba Vendas) é de um produto que o visitante clicou "
                       f"entre o 1º acesso e até {janela} dias antes da compra, ele vira '✔ Compra confirmada'. Possível "
                       f"compra sem venda: '⏳ Aguardando' até o prazo e depois '✖ Não converteu'. Prazo: aba Metas.").font = F_SUB

    # ---------- Diário e Perfil
    ws = wb.create_sheet("Diario")
    cabecalho(ws, ["Data", "Visitas", "Média móvel 7 dias", "Acumulado"], [12, 9, 18, 11])
    for i, (d, v) in enumerate(ult["dias"], start=2):
        ws.cell(i, 1, d)
        ws.cell(i, 2, v)
        ws.cell(i, 3, f"=AVERAGE(B{max(2, i - 6)}:B{i})")
        ws.cell(i, 4, f"=SUM($B$2:B{i})")
    nd = len(ult["dias"]) + 1
    corpo(ws, 2, nd, 4, {1: "dd/mm/yyyy", 3: "0.0"})
    tabela(ws, "tbDiario", 4, nd)
    ws.cell(nd + 2, 1, "Dias conforme o relatório mais recente (o gerador agrupa em UTC: visitas após 21h de Brasília "
                       "caem no dia seguinte).").font = F_SUB

    ws = wb.create_sheet("Perfil")
    blocos = [("Dispositivo", "Dispositivo"), ("Sistema", "Sistema"), ("Canal", "Canal"), ("De onde vêm", "Tipo de origem"),
              ("Horário", "Hora (UTC)")]
    pos = {}
    coluna = 1
    for chave, rotulo in blocos:
        dados = ult["horas"] if chave == "Horário" else ult["perfil"].get(chave, [])
        if chave == "Horário":
            hora_col = coluna
        for ci, (nome, larg) in enumerate([(rotulo, 18), ("Visitas", 9)]):
            c = ws.cell(1, coluna + ci, nome)
            c.font, c.fill, c.alignment, c.border = F_H, FILL_H, CENTRO, BORDA
            ws.column_dimensions[get_column_letter(coluna + ci)].width = larg
        for r, (nome, v) in enumerate(dados, start=2):
            ws.cell(r, coluna, nome).border = BORDA
            ws.cell(r, coluna + 1, v).border = BORDA
        if chave == "Horário":
            ws.cell(1, coluna + 2, "Hora (Brasília)").font = F_H
            ws.cell(1, coluna + 2).fill, ws.cell(1, coluna + 2).border = FILL_H, BORDA
            ws.column_dimensions[get_column_letter(coluna + 2)].width = 14
            for r in range(2, len(dados) + 2):
                ws.cell(r, coluna + 2, f"=MOD({get_column_letter(coluna)}{r}+{M_FUSO},24)&\"h\"").border = BORDA
        pos[chave] = (coluna, len(dados) + 1)
        coluna += 4 if chave == "Horário" else 3
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.font = F_N

    # ---------- Vendas
    ws = wb.create_sheet("Vendas")
    col = ["Data", "Nº do pedido", "Produto", "Loja", "Campanha / origem", "Status", "Estado no ML", "Qtd",
           "Valor da venda (R$)", "Comissão (R$)", "% comissão", "Fonte", "Atualizado em", "Visitante do blog"]
    cabecalho(ws, col, [16, 20, 46, 18, 18, 11, 16, 6, 15, 13, 11, 22, 16, 22])
    pedidos = {v["pedido"] for v in vendas if v.get("pedido")}
    manuais = [v for v in preservado["vendas_manuais"] if not v.get("pedido") or v["pedido"] not in pedidos]
    todas = sorted(vendas + manuais, key=lambda v: (v["data"] is None, v["data"] or datetime.min), reverse=True)
    for i, v in enumerate(todas, start=2):
        valores = [v["data"], v.get("pedido", ""), v["produto"], v.get("loja", ""), v["campanha"], v["status"],
                   v.get("estado_ml", ""), v.get("qtd"), v["valor"], v["comissao"]]
        for ci, x in enumerate(valores, start=1):
            ws.cell(i, ci, x)
        ws.cell(i, 11, f'=IFERROR(J{i}/I{i},"")')
        ws.cell(i, 12, v["fonte"])
        ws.cell(i, 13, v.get("atualizado_em"))
        ws.cell(i, 14, visitante_do_pedido.get(v.get("pedido") or id(v), "não identificado no blog"))
    nvd = max(len(todas) + 1, 2)
    linhas_livres = nvd + 30
    corpo(ws, 2, linhas_livres, len(col), {1: "dd/mm/yyyy", 9: '"R$" #,##0.00', 10: '"R$" #,##0.00', 11: "0%",
                                           13: "dd/mm/yyyy hh:mm"})
    ws.conditional_formatting.add(f"N2:N{linhas_livres}", FormulaRule(formula=['LEFT($N2,1)="#"'], fill=FILL_OK))
    tabela(ws, "tbVendas", len(col), nvd)
    st = f"F2:F{linhas_livres}"
    ws.conditional_formatting.add(st, CellIsRule(operator="equal", formula=['"Aprovada"'], fill=FILL_OK))
    ws.conditional_formatting.add(st, CellIsRule(operator="equal", formula=['"Pendente"'], fill=FILL_NOTA))
    ws.conditional_formatting.add(st, CellIsRule(operator="equal", formula=['"Cancelada"'], fill=FILL_RUIM))
    ws.cell(1, 16, "Como preencher").font = F_SEC
    ajuda = ["1. No painel ML Afiliados > Vendas, exporte o relatório (CSV ou Excel) e salve em",
             "   D:\\Projeto_Blog_Comprenolink\\Relatorios_Diarios_Anuncios\\vendas_afiliados. Ao atualizar, as vendas entram aqui sozinhas.",
             "2. Histórico permanente: Relatorios_Diarios_Anuncios\\vendas_historico\\historico_vendas.csv",
             "   (1 linha por nº do pedido; exportar de novo só ATUALIZA o estado, nunca duplica).",
             "3. Para lançar à mão: linha nova com Fonte = manual (é preservada). Se depois a",
             "   exportação trouxer o mesmo nº do pedido, vale a exportação.",
             "Status: Aprovada, Pendente (em revisão) ou Cancelada (não efetivada)."]
    ajuda.append("Visitante do blog: o painel liga a venda ao visitante que clicou no mesmo produto (aba Visitantes).")
    for i, txt in enumerate(ajuda, start=2):
        ws.cell(i, 16, txt).font = F_SUB
    ws.column_dimensions["P"].width = 80
    if avisos:
        ws.cell(11, 16, "Arquivos não lidos: " + " | ".join(avisos)).font = Font(name=FONTE, size=9, color="C00000")
    V = "Vendas!$A$2:$A$5000"
    VS, VC, VV = "Vendas!$F$2:$F$5000", "Vendas!$J$2:$J$5000", "Vendas!$I$2:$I$5000"

    # ---------- Resumo oficial do ML Afiliados (digitado do painel do ML; preservado)
    ws = wb.create_sheet("Resumo_ML")
    cabecalho(ws, RESUMO_ML_COLS, [14, 16, 10, 11, 10, 10, 14, 11, 14, 13, 13, 14, 11, 50])
    resumo = preservado.get("resumo_ml") or RESUMO_ML_INICIAL
    for i, linha in enumerate(resumo, start=2):
        for ci, x in enumerate(linha, start=1):
            entrada(ws.cell(i, ci), x)
    nr = len(resumo) + 1
    corpo(ws, 2, nr + 20, len(RESUMO_ML_COLS), {1: "dd/mm/yyyy", 7: '"R$" #,##0.00', 9: '"R$" #,##0.00',
                                               10: '"R$" #,##0.00', 11: '"R$" #,##0.00', 12: '"R$" #,##0.00'})
    for r in range(2, nr + 1):
        for ci in range(1, len(RESUMO_ML_COLS) + 1):
            ws.cell(r, ci).font, ws.cell(r, ci).fill = F_INPUT, FILL_INPUT
    ws.cell(nr + 22, 1, "Como usar: a cada consulta ao painel ML Afiliados, acrescente uma linha com os totais da tela "
                        "(o Painel usa a última linha). São os números OFICIAIS do ML: incluem vendas de todos os seus "
                        "links (blog, TikTok, WhatsApp...), não só do blog.").font = F_SUB
    RM = lambda col: f"INDEX(Resumo_ML!${col}$1:${col}$500,COUNTA(Resumo_ML!$A$1:$A${nr + 20}))"

    # ---------- Calc (apoio dos gráficos)
    ws = wb.create_sheet("Calc")
    ws["A1"], ws["A1"].font = "Cálculos de apoio dos gráficos e KPIs (não editar)", F_SEC
    ult_q = f"Quadros!$A$2:$A${nq}"
    L = f"COUNT({ult_q})+1"  # linha do último quadro

    def ultimo(col_letra, deslocamento=0):
        return f"INDEX(Quadros!${col_letra}:${col_letra},{L}-{deslocamento})"

    V_IDS, V_CLI, V_POS, V_IGN, V_VIS = (f"Visitantes!$A$2:$A${nv}", f"Visitantes!$J$2:$J${nv}",
                                         f"Visitantes!$M$2:$M${nv}", f"Visitantes!$O$2:$O${nv}",
                                         f"Visitantes!$I$2:$I${nv}")
    calc = [
        ("Visitas (último quadro)", f"={ultimo('F')}", "0"),
        ("Visitantes únicos", f"={ultimo('G')}", "0"),
        ("Cliques em link de afiliado", f"={ultimo('I')}", "0"),
        ("Possíveis compras (relatório)", f"={ultimo('J')}", "0"),
        ("Visitantes marcados para ignorar", f'=COUNTIF({V_IGN},"S")', "0"),
        ("Visitantes reais", f"=COUNTA({V_IDS})-B6", "0"),
        ("Visitantes reais que clicaram", f'=COUNTIFS({V_CLI},">0",{V_IGN},"<>S")', "0"),
        ("Cliques reais", f'=SUMIFS({V_CLI},{V_IGN},"<>S")', "0"),
        ("Possíveis compras reais", f'=COUNTIFS({V_POS},"S",{V_IGN},"<>S")', "0"),
        ("Visitas reais", f'=SUMIFS({V_VIS},{V_IGN},"<>S")', "0"),
        ("Taxa de clique real (visitantes)", "=IFERROR(B8/B7,0)", "0%"),
        ("Vendas aprovadas", f'=COUNTIFS({VS},"Aprovad*")', "0"),
        ("Vendas pendentes", f'=COUNTIFS({VS},"Pendente*")', "0"),
        ("Comissão aprovada (R$)", f'=SUMIFS({VC},{VS},"Aprovad*")', '"R$" #,##0.00'),
        ("Valor vendido aprovado (R$)", f'=SUMIFS({VV},{VS},"Aprovad*")', '"R$" #,##0.00'),
        ("Conversão real (vendas ÷ cliques reais)", "=IFERROR(B13/B9,0)", "0.0%"),
        ("Visitas de divulgação externa", f'=SUMIFS(Campanhas!$F$2:$F${nc},Campanhas!$M$2:$M${nc},"Externo")', "0"),
        ("Visitas internas (botões da home)", f'=SUMIFS(Campanhas!$F$2:$F${nc},Campanhas!$M$2:$M${nc},"Interno")', "0"),
        ("Visitas diretas", f'=SUMIFS(Campanhas!$F$2:$F${nc},Campanhas!$M$2:$M${nc},"Direto")', "0"),
        ("% celular",  # só visitantes reais (sem os marcados Ignorar = S)
         f'=IFERROR(SUMIFS({V_VIS},Visitantes!$G$2:$G${nv},"celular",{V_IGN},"<>S")/B11,0)', "0%"),
        ("% cliques sem nome de produto (Escolha rápida)",
         f'=IFERROR(SUMIFS(Produtos!$C$2:$C${npd},Produtos!$B$2:$B${npd},"Escolha rápida*")/SUM(Produtos!$C$2:$C${npd}),0)', "0%"),
        ("Δ visitas desde o quadro anterior", f"=IF({L}>2,{ultimo('F')}-{ultimo('F', 1)},0)", "+0;-0;0"),
        ("Visitas por hora (último intervalo)", f"=IF({L}>2,{ultimo('Q')},0)", "0.0"),
        ("Data do último quadro", f"={ultimo('C')}", "dd/mm/yyyy hh:mm"),
        ("Dias até a Black Friday", f"=MAX(0,INT({M_BF}-TODAY()))", "0"),
        ("Vendas estimadas (cliques reais × meta de conversão)", f"=B9*{M_CONV}", "0.0"),
        ("Comissão estimada (R$)", f"=B27*{M_COM}", '"R$" #,##0.00'),
        ("Visitantes reais necessários p/ 1 venda", f"=IFERROR(1/({M_CTR}*{M_CONV}),0)", "0"),
        ("Total de quadros", f"=COUNT({ult_q})", "0"),
        ("Anúncios ativos", f'=COUNTIF(Anuncios!$D$2:$D${na},"Ativo")', "0"),
        ("Anúncios pausados", f'=COUNTIF(Anuncios!$D$2:$D${na},"Pausado")', "0"),
        ("Anúncios removidos / indisponíveis", f'=COUNTIF(Anuncios!$D$2:$D${na},"Removido*")', "0"),
        ("Anúncios com outro problema (link, não verificado)", "=B35-B31-B32-B33", "0"),
        ("Total de anúncios verificados", f"=COUNT(Anuncios!$A$2:$A${na})", "0"),
        ("% anúncios ativos", "=IFERROR(B31/B35,0)", "0%"),
        ("Cliques do blog em anúncios fora do ar", f'=SUMIFS(Anuncios!$K$2:$K${na},Anuncios!$D$2:$D${na},"<>Ativo")', "0"),
        ("Anúncios que mudaram de situação", f'=COUNTIF(Anuncios!$M$2:$M${na},"MUDOU")', "0"),
        ("Última verificação dos anúncios", f"=IF(COUNT(Anuncios!$N$2:$N${na})=0,0,MAX(Anuncios!$N$2:$N${na}))", "dd/mm hh:mm"),
        ("Anúncios fora do ar", "=B35-B31", "0"),
        ("ML: cliques totais", f"={RM('C')}", "0"),
        ("ML: compradores", f"={RM('D')}", "0"),
        ("ML: ordens estimadas", f"={RM('E')}", "0"),
        ("ML: vendas brutas (R$)", f"={RM('G')}", '"R$" #,##0.00'),
        ("ML: vendas não efetivadas", f"={RM('H')}", "0"),
        ("ML: vendas estimadas (R$)", f"={RM('I')}", '"R$" #,##0.00'),
        ("ML: ganho estimado (R$)", f"={RM('J')}", '"R$" #,##0.00'),
        ("ML: data da consulta", f"={RM('A')}", "dd/mm/yyyy"),
        ("ML: ganho por clique (R$)", "=IFERROR(B47/B41,0)", '"R$" #,##0.00'),
        ("ML: vendas na lista do ML", f"={RM('M')}", "0"),
        ("Vendas registradas no painel", f"=COUNTA({V})", "0"),
        ("Vendas pendentes / em revisão (R$ comissão)", f'=SUMIFS({VC},{VS},"Pendente*")', '"R$" #,##0.00'),
        ("Cliques do blog ÷ cliques no ML", "=IFERROR(B4/B41,0)", "0%"),
        ("Compras confirmadas pelo blog", f'=COUNTIF(Visitantes!$P$2:$P${nv},"✔*")', "0"),
        ("Possíveis compras aguardando venda", f'=COUNTIF(Visitantes!$P$2:$P${nv},"⏳*")', "0"),
        ("Possíveis compras que não converteram", f'=COUNTIF(Visitantes!$P$2:$P${nv},"✖ Não*")', "0"),
        ("Acerto da estimativa de possível compra", "=IFERROR(B54/(B54+B56),0)", "0%"),
        ("Vendas atribuídas ao blog", f'=COUNTIF(Vendas!$N$2:$N$5000,"#*")', "0"),
        ("Comissão das vendas do blog (R$)", f'=SUMIFS({VC},Vendas!$N$2:$N$5000,"#*",{VS},"<>Cancelada")', '"R$" #,##0.00'),
    ]
    for i, (rot, f, fmt) in enumerate(calc, start=2):
        ws.cell(i, 1, rot).font = F_N
        c = ws.cell(i, 2, f)
        c.font, c.number_format = F_N, fmt
    ws.column_dimensions["A"].width = 52
    ws.column_dimensions["B"].width = 16
    C = {rot: f"Calc!$B${i}" for i, (rot, _, _) in enumerate(calc, start=2)}

    # funil
    ws["D1"], ws["D1"].font = "Funil (real, sem visitantes ignorados)", F_B
    funil = [("Visitas", "=B11"), ("Visitantes reais", "=B7"), ("Visitantes que clicaram", "=B8"),
             ("Cliques no ML", "=B9"), ("Possíveis compras", "=B10"), ("Compras confirmadas", "=B54"),
             ("Vendas aprovadas", "=B13")]
    for i, (rot, f) in enumerate(funil, start=2):
        ws.cell(i, 4, rot).font = F_N
        ws.cell(i, 5, f).font = F_N
    ws.column_dimensions["D"].width = 24
    # origem do tráfego classificada
    ws["G1"], ws["G1"].font = "Origem classificada", F_B
    for i, (rot, ref) in enumerate([("Externo (divulgação)", "=B18"), ("Interno (home)", "=B19"), ("Direto", "=B20"),
                                    ("Teste", f'=SUMIFS(Campanhas!$F$2:$F${nc},Campanhas!$M$2:$M${nc},"Teste")')], start=2):
        ws.cell(i, 7, rot).font = F_N
        ws.cell(i, 8, ref).font = F_N
    ws.column_dimensions["G"].width = 22
    # situação dos anúncios (gráfico)
    ws["P1"], ws["P1"].font = "Situação dos anúncios", F_B
    for i, (rot, ref) in enumerate([("Ativo", "=B31"), ("Pausado", "=B32"), ("Removido / indisponível", "=B33"),
                                    ("Outro problema", "=B34")], start=2):
        ws.cell(i, 16, rot).font = F_N
        ws.cell(i, 17, ref).font = F_N
    ws.column_dimensions["P"].width = 24
    # resultado por mês
    ws["J1"], ws["J1"].font = "Resultado por mês", F_B
    for ci, nome in enumerate(["Mês", "Início", "Fim", "Vendas aprovadas", "Comissão (R$)"], start=10):
        ws.cell(2, ci, nome).font = F_B
    ini = rels[0]["q"]["gerado"].replace(day=1, hour=0, minute=0)
    for k in range(6):
        r = 3 + k
        mes = (ini.month - 1 + k) % 12 + 1
        ano = ini.year + (ini.month - 1 + k) // 12
        d0 = datetime(ano, mes, 1)
        d1 = datetime(ano + (mes // 12), mes % 12 + 1, 1)
        ws.cell(r, 10, d0.strftime("%m/%Y"))
        ws.cell(r, 11, d0).number_format = "dd/mm/yyyy"
        ws.cell(r, 12, d1).number_format = "dd/mm/yyyy"
        ws.cell(r, 13, f'=COUNTIFS({V},">="&K{r},{V},"<"&L{r},{VS},"Aprovad*")')
        c = ws.cell(r, 14, f'=SUMIFS({VC},{V},">="&K{r},{V},"<"&L{r},{VS},"Aprovad*")')
        c.number_format = '"R$" #,##0.00'

    # ================================================================ PAINEL
    ws = painel
    ws.sheet_view.showGridLines = False
    for ci in range(1, 19):
        ws.column_dimensions[get_column_letter(ci)].width = 10.5
    ws.column_dimensions["A"].width = 2
    ws["B1"], ws["B1"].font = "PAINEL DE CONVERSÃO E PERFORMANCE · comprenolink.net", F_TIT
    ws["B2"] = (f"Guia: comprenolink.net/melhores-produtos-mercado-livre-2026/  ·  Último relatório: "
                f"{ult['q']['gerado']:%d/%m/%Y %H:%M}  ·  {len(rels)} quadros  ·  Painel montado em {datetime.now():%d/%m/%Y %H:%M}")
    ws["B2"].font = F_SUB

    def kpi(linha, col, rotulo, ref, fmt, nota=None):
        ws.merge_cells(start_row=linha, start_column=col, end_row=linha, end_column=col + 1)
        ws.merge_cells(start_row=linha + 1, start_column=col, end_row=linha + 2, end_column=col + 1)
        a = ws.cell(linha, col, rotulo)
        a.font, a.alignment, a.fill = Font(name=FONTE, size=8, bold=True, color=AZUL), CENTRO, FILL_KPI
        v = ws.cell(linha + 1, col, f"={ref}")
        v.font, v.alignment, v.fill, v.number_format = Font(name=FONTE, size=20, bold=True, color=AZUL), CENTRO, FILL_KPI, fmt
        for r in range(linha, linha + 3):
            for cc in (col, col + 1):
                ws.cell(r, cc).border = BORDA
                ws.cell(r, cc).fill = FILL_KPI
        if nota:
            a.comment = Comment(nota, "Painel")

    ws["B4"], ws["B4"].font = "TRÁFEGO E CLIQUES  (janela móvel de 30 dias, exceto \"Visitas acumuladas\" e \"Visitas/hora\")", F_SEC
    visitas_acum = visitas_acumuladas_distintas()  # TODAS as visitas desde o início, sessões distintas (nunca diminui)
    k1 = [("Visitas (30 dias)", C["Visitas (último quadro)"], "0",
           "Janela móvel de 30 dias: a cada dia o dia mais antigo sai da conta, por isso este número PODE DIMINUIR. O total que só cresce é o cartão 'Visitas acumuladas'."),
          ("Visitantes únicos", C["Visitantes únicos"], "0", None),
          ("Visitantes REAIS", C["Visitantes reais"], "0", "Únicos menos os marcados Ignorar = S na aba Visitantes."),
          ("Cliques no ML", C["Cliques em link de afiliado"], "0", None),
          ("Taxa de clique real", C["Taxa de clique real (visitantes)"], "0%", "Visitantes reais que clicaram ÷ visitantes reais."),
          ("Visitas externas", C["Visitas de divulgação externa"], "0", "TikTok/Instagram/WhatsApp etc. (sem botões internos e testes)."),
          ("Visitas acumuladas", f"={visitas_acum}", "0", "TODAS as visitas desde o início do rastreador (20/10), sem testes. Só aumenta; é o total que não diminui."),
          ("Visitas/hora", f"={visitas_por_hora_24h()}", "0.0", "Média das últimas 24 horas dos dados (sessões distintas ÷ 24). Não fica negativa.")]
    for i, (rot, ref, fmt, nota) in enumerate(k1):
        kpi(5, 2 + i * 2, rot, ref, fmt, nota)
    ws["B9"], ws["B9"].font = "CONVERSÃO E RESULTADO", F_SEC
    k2 = [("Possíveis compras", C["Possíveis compras reais"], "0", "Estimativa do relatório, só visitantes reais."),
          ("Vendas aprovadas", C["Vendas aprovadas"], "0", "Da aba Vendas (ML Afiliados)."),
          ("Vendas pendentes", C["Vendas pendentes"], "0", None),
          ("Comissão aprovada", C["Comissão aprovada (R$)"], '"R$" #,##0.00', None),
          ("Conversão real", C["Conversão real (vendas ÷ cliques reais)"], "0.0%", "Vendas aprovadas ÷ cliques reais."),
          ("Comissão estimada", C["Comissão estimada (R$)"], '"R$" #,##0.00', "Cliques reais × meta de conversão × comissão média (aba Metas)."),
          ("Compras do blog", C["Compras confirmadas pelo blog"], "0",
           "Possíveis compras confirmadas por uma venda registrada do mesmo produto (aba Visitantes)."),
          ("Dias p/ Black Friday", C["Dias até a Black Friday"], "0", None)]
    for i, (rot, ref, fmt, nota) in enumerate(k2):
        kpi(10, 2 + i * 2, rot, ref, fmt, nota)
    ws["B14"], ws["B14"].font = "RESULTADO OFICIAL NO ML AFILIADOS (todos os seus links; aba Resumo_ML)", F_SEC
    k_ml = [("Ganho estimado", C["ML: ganho estimado (R$)"], '"R$" #,##0.00', "Ganho estimado mostrado pelo painel ML Afiliados."),
            ("Vendas estimadas", C["ML: vendas estimadas (R$)"], '"R$" #,##0', None),
            ("Ordens", C["ML: ordens estimadas"], "0", None),
            ("Compradores", C["ML: compradores"], "0", None),
            ("Não efetivadas", C["ML: vendas não efetivadas"], "0", "Vendas que não se concretizaram (canceladas/devolvidas)."),
            ("Cliques no ML", C["ML: cliques totais"], "0", "Cliques em TODOS os seus links de afiliado (blog e redes)."),
            ("Ganho por clique", C["ML: ganho por clique (R$)"], '"R$" #,##0.00', None),
            ("Consulta ao ML", C["ML: data da consulta"], "dd/mm/yyyy", None)]
    for i, (rot, ref, fmt, nota) in enumerate(k_ml):
        kpi(15, 2 + i * 2, rot, ref, fmt, nota)
    ws.cell(16, 16).font = Font(name=FONTE, size=13, bold=True, color=AZUL)
    ws["B19"], ws["B19"].font = "ANÚNCIOS NO MERCADO LIVRE (situação dos links do guia)", F_SEC
    k3 = [("Anúncios ativos", C["Anúncios ativos"], "0", "Anúncios do guia que estão ativos no ML."),
          ("Pausados", C["Anúncios pausados"], "0", "O ML mostra 'Anúncio pausado' no link de afiliado."),
          ("Removidos", C["Anúncios removidos / indisponíveis"], "0", "O link não mostra mais o anúncio (finalizado/excluído)."),
          ("Outros problemas", C["Anúncios com outro problema (link, não verificado)"], "0",
           "Link quebrado, item sem link de afiliado ou ML pediu verificação."),
          ("% ativos", C["% anúncios ativos"], "0%", None),
          ("Cliques perdidos", C["Cliques do blog em anúncios fora do ar"], "0",
           "Cliques do blog (último relatório) em produtos cujo anúncio hoje está fora do ar."),
          ("Mudaram de situação", C["Anúncios que mudaram de situação"], "0", "Comparado com a verificação anterior."),
          ("Última verificação", C["Última verificação dos anúncios"], "dd/mm hh:mm", None)]
    for i, (rot, ref, fmt, nota) in enumerate(k3):
        kpi(20, 2 + i * 2, rot, ref, fmt, nota)
    ws.cell(21, 16).font = Font(name=FONTE, size=13, bold=True, color=AZUL)
    for r in (6, 7, 11, 12, 16, 17, 21, 22):
        ws.row_dimensions[r].height = 18

    # ---------- CONCLUSÃO AUTOMÁTICA + PONTOS DE ATENÇÃO
    ws["B24"], ws["B24"].font = "CONCLUSÃO DA PERFORMANCE (automática, recalcula a cada atualização)", F_SEC
    ext, vendas_ok, vreais = C["Visitas de divulgação externa"], C["Vendas aprovadas"], C["Visitantes reais"]
    ctr, conv = C["Taxa de clique real (visitantes)"], C["Conversão real (vendas ÷ cliques reais)"]
    conclusao = (
        f'=IF({vendas_ok}>0,"✔ RESULTADO: "&{vendas_ok}&" venda(s) aprovada(s), "&"R$ "&FIXED({C["Comissão aprovada (R$)"]},2)'
        f'&" de comissão e conversão real de "&FIXED(({conv})*100,1)&"%"&IF({conv}>={M_CONV}," — acima da meta."," — abaixo da meta de "&FIXED(({M_CONV})*100,1)&"%"&"."),'
        f'IF({ext}=0,"⚠ RASTREIO OK, SEM PÚBLICO: o blog registra visitas e cliques, mas não houve nenhuma visita de divulgação externa. '
        f'Os números atuais refletem testes e navegação interna; ainda não dá para medir conversão.",'
        f'IF({vreais}<{M_SEMANA},"◐ EM AQUECIMENTO: "&{vreais}&" visitantes reais e taxa de clique de "&ROUND(({ctr})*100,0)&"%"&'
        f'". Amostra pequena: são necessários cerca de "&ROUND({C["Visitantes reais necessários p/ 1 venda"]},0)&" visitantes reais por venda.",'
        f'"◑ TRÁFEGO SEM VENDA: "&{vreais}&" visitantes reais e "&{C["Cliques reais"]}&" cliques, mas nenhuma venda aprovada. '
        f'Importe o relatório do ML Afiliados ou revise produtos e preços.")))'
        f'&IF({C["Anúncios fora do ar"]}>0,"  |  ANÚNCIOS: "&{C["Anúncios fora do ar"]}&" de "&{C["Total de anúncios verificados"]}'
        f'&" anúncios do guia estão fora do ar no ML — veja a lista ANÚNCIOS FORA DO AR.",'
        f'IF({C["Total de anúncios verificados"]}>0,"  |  ANÚNCIOS: todos os "&{C["Total de anúncios verificados"]}&" estão ativos no ML.",""))'
        f'&IF({C["ML: ganho estimado (R$)"]}>0,"  |  ML AFILIADOS (oficial, todos os links): "&{C["ML: ordens estimadas"]}'
        f'&" ordens, "&{C["ML: compradores"]}&" comprador(es), R$ "&FIXED({C["ML: ganho estimado (R$)"]},2)&" de ganho estimado.","")')
    ws.merge_cells("B25:Q27")
    c = ws["B25"]
    c.value, c.font, c.alignment = conclusao, Font(name=FONTE, size=11, bold=True), QUEBRA
    for r in range(25, 28):
        for cc in range(2, 18):
            ws.cell(r, cc).fill, ws.cell(r, cc).border = FILL_NOTA, BORDA
    ws.conditional_formatting.add("B25", FormulaRule(formula=[f'LEFT($B$25,1)="✔"'], fill=FILL_OK))
    ws.conditional_formatting.add("B25", FormulaRule(formula=[f'LEFT($B$25,1)="⚠"'], fill=FILL_RUIM))

    ws["B29"], ws["B29"].font = "PONTOS DE ATENÇÃO (automáticos)", F_SEC
    fora, total_an = C["Anúncios fora do ar"], C["Total de anúncios verificados"]
    pc_ok, pc_esp, pc_nao = (C["Compras confirmadas pelo blog"], C["Possíveis compras aguardando venda"],
                             C["Possíveis compras que não converteram"])
    alertas = [
        f'=IF({pc_ok}+{pc_esp}+{pc_nao}=0,"",TRIM(IF({pc_ok}>0,"✔ "&{pc_ok}&" compra(s) do blog confirmada(s) por venda registrada'
        f' (R$ "&FIXED({C["Comissão das vendas do blog (R$)"]},2)&" de comissão). ","")&IF({pc_esp}>0,"⏳ "&{pc_esp}'
        f'&" possível(is) compra(s) aguardando a venda aparecer. ","")&IF({pc_nao}>0,"✖ "&{pc_nao}&" possível(is) compra(s) não '
        f'converteram (pelas vendas importadas).","")))',
        f'=IF({total_an}=0,"⚠ Situação dos anúncios ainda não verificada: rode o ATUALIZAR_PAINEL.bat.",'
        f'IF({fora}>0,"⚠ "&{fora}&" de "&{total_an}&" anúncios fora do ar: "&{C["Anúncios pausados"]}&" pausado(s), "'
        f'&{C["Anúncios removidos / indisponíveis"]}&" removido(s), "&{C["Anúncios com outro problema (link, não verificado)"]}'
        f'&" com outro problema. Troque os links (lista abaixo).","✔ Todos os "&{total_an}&" anúncios do guia estão ativos no ML."))',
        f'=TRIM(IF({C["Cliques do blog em anúncios fora do ar"]}>0,"⚠ "&{C["Cliques do blog em anúncios fora do ar"]}'
        f'&" clique(s) do blog foram para produtos cujo anúncio hoje está fora do ar: comissão perdida. ","")'
        f'&IF({C["Anúncios que mudaram de situação"]}>0,IF({C["Cliques do blog em anúncios fora do ar"]}>0,"","⚠ ")'
        f'&{C["Anúncios que mudaram de situação"]}&" anúncio(s) mudaram de situação desde a verificação anterior (coluna Mudou? da aba Anuncios).",""))',
        f'=IF({ext}=0,"⚠ Nenhuma visita de divulgação externa. Publique os vídeos/links UTM (TikTok, Instagram, WhatsApp).",'
        f'"✔ "&{ext}&" visitas vindas de divulgação externa.")',
        f'=IF({C["% celular"]}<{M_CEL},"⚠ Só "&ROUND(({C["% celular"]})*100,0)&"%"&" das visitas são de celular — perfil típico de testes no computador.",'
        f'"✔ "&ROUND(({C["% celular"]})*100,0)&"%"&" das visitas de celular (perfil de público real).")',
        f'=IF({C["Visitantes marcados para ignorar"]}=0,"⚠ Nenhum visitante marcado como teste: na aba Visitantes, digite S em Ignorar nos seus acessos ("&COUNTIF(Visitantes!$N$2:$N${nv},"*teste*")&" sugerido(s)).",'
        f'"✔ "&{C["Visitantes marcados para ignorar"]}&" acesso(s) de teste excluído(s) dos números reais.")',
        f'=IF({C["Vendas registradas no painel"]}<{C["ML: vendas na lista do ML"]},"⚠ O ML Afiliados lista "&{C["ML: vendas na lista do ML"]}'
        f'&" vendas, mas só "&{C["Vendas registradas no painel"]}&" estão no histórico: exporte o relatório de vendas para vendas_afiliados.",'
        f'IF({C["Vendas registradas no painel"]}=0,"⚠ Nenhuma venda registrada: exporte o relatório do ML Afiliados para vendas_afiliados.",'
        f'"✔ "&{C["Vendas registradas no painel"]}&" venda(s) no histórico: "&{vendas_ok}&" aprovada(s), "&{C["Vendas pendentes"]}'
        f'&" em revisão/pendente(s) (R$ "&FIXED({C["Vendas pendentes / em revisão (R$ comissão)"]},2)&" a confirmar)."))',
        f'=IF({vreais}=0,"ℹ Sem visitantes reais para medir a taxa de clique.",'
        f'IF({vreais}<10,"ℹ Taxa de clique de "&ROUND(({ctr})*100,0)&"%"&" com só "&{vreais}&" visitante(s) real(is): amostra pequena demais para avaliar (meta "&ROUND(({M_CTR})*100,0)&"%"&").",'
        f'IF({ctr}>=0.3,"⚠ Taxa de clique de "&ROUND(({ctr})*100,0)&"%"&" é alta demais para público real — provável teste.",'
        f'IF({ctr}>={M_CTR},"✔ Taxa de clique de "&ROUND(({ctr})*100,0)&"%"&" (meta "&ROUND(({M_CTR})*100,0)&"%"&").","⚠ Taxa de clique de "&ROUND(({ctr})*100,0)&"%"&" abaixo da meta de "&ROUND(({M_CTR})*100,0)&"%"&"."))))',
        f'=IF({C["% cliques sem nome de produto (Escolha rápida)"]}>0.3,"⚠ "&ROUND(({C["% cliques sem nome de produto (Escolha rápida)"]})*100,0)&"%"&" dos cliques vêm da tabela Escolha rápida sem o nome do produto.",'
        f'"✔ Cliques identificados por produto.")',
        f'=IF({C["Visitas por hora (último intervalo)"]}<1,"⚠ Ritmo de "&FIXED({C["Visitas por hora (último intervalo)"]},1)&" visita/hora desde o relatório anterior.",'
        f'"✔ Ritmo de "&FIXED({C["Visitas por hora (último intervalo)"]},1)&" visitas/hora.")',
        f'=IF({conv}>1,"⚠ Há mais vendas aprovadas do que cliques reais: parte das vendas veio de links meli.la fora do blog ou de visitantes marcados como teste.","")',
        f'=IF({C["Dias até a Black Friday"]}<=35,"⏰ Faltam "&{C["Dias até a Black Friday"]}&" dias para a Black Friday: prepare a seção de ofertas.","")',
    ]
    for i, f in enumerate(alertas):
        r = 30 + i
        ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=17)
        c = ws.cell(r, 2, f)
        c.font, c.alignment = F_N, Alignment(vertical="center")
        ws.cell(r, 2).border = BORDA
    faixa_al = f"B30:B{29 + len(alertas)}"
    ws.conditional_formatting.add(faixa_al, FormulaRule(formula=['LEFT(B30,1)="⚠"'], fill=FILL_RUIM))
    ws.conditional_formatting.add(faixa_al, FormulaRule(formula=['LEFT(B30,1)="✔"'], fill=FILL_OK))
    ws.conditional_formatting.add(faixa_al, FormulaRule(formula=['LEFT(B30,1)="⏰"'], fill=FILL_NOTA))
    ws.conditional_formatting.add(faixa_al, FormulaRule(formula=['LEFT(B30,1)="⏳"'], fill=FILL_NOTA))

    # ---------- lista dos anúncios fora do ar (número + descrição)
    r = 30 + len(alertas) + 1
    ws.cell(r, 2, "ANÚNCIOS FORA DO AR (número e descrição do anúncio)").font = F_SEC
    r += 1
    blocos_lista = [("Item", 2, 2), ("Nº do anúncio", 3, 4), ("Catálogo", 5, 5), ("Descrição do anúncio", 6, 10),
                    ("Situação", 11, 12), ("Aviso do ML / motivo provável", 13, 15), ("Ação sugerida", 16, 17)]
    for nome, c1, c2 in blocos_lista:
        if c2 > c1:
            ws.merge_cells(start_row=r, start_column=c1, end_row=r, end_column=c2)
        c = ws.cell(r, c1, nome)
        c.font, c.fill, c.alignment = F_H, FILL_H, CENTRO
        for cc in range(c1, c2 + 1):
            ws.cell(r, cc).border = BORDA
    problemas = [i for i, a in enumerate(anuncios, start=2) if a["status"] != "Ativo"]
    if not problemas:
        r += 1
        ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=17)
        ws.cell(r, 2, "✔ Nenhum anúncio fora do ar na última verificação." if anuncios
                else "Ainda não há verificação dos anúncios.").font = F_N
    for linha_an in problemas:
        r += 1
        refs = {2: f'=Anuncios!A{linha_an}', 3: f'=Anuncios!E{linha_an}&""', 5: f'=Anuncios!F{linha_an}&""',
                6: f'=Anuncios!B{linha_an}&" — "&Anuncios!C{linha_an}', 11: f'=Anuncios!D{linha_an}',
                13: f'=Anuncios!G{linha_an}&" · Provável: "&Anuncios!H{linha_an}', 16: f'=Anuncios!I{linha_an}'}
        for nome, c1, c2 in blocos_lista:
            if c2 > c1:
                ws.merge_cells(start_row=r, start_column=c1, end_row=r, end_column=c2)
            c = ws.cell(r, c1, refs[c1])
            c.font, c.alignment = Font(name=FONTE, size=8), QUEBRA
            for cc in range(c1, c2 + 1):
                ws.cell(r, cc).border = BORDA
        ws.cell(r, 11).font = Font(name=FONTE, size=9, bold=True, color="C00000")
        ws.row_dimensions[r].height = 72
    r += 2

    # ---------- substituição dos anúncios fora do ar (mesma análise do relatório HTML)
    r = quadro_substituicao(ws, r)

    # ---------- análise do especialista (editável, preservada)
    ws.cell(r, 2, "ANÁLISE DO ESPECIALISTA (texto editável)").font = F_SEC
    analise = preservado["analise"] or ANALISE_26_12
    # o aviso fixo de 27/10 sobre anúncios fora do ar não vale mais: a situação real sai no quadro automático acima
    analise = [(rot, txt) for rot, txt in analise if "anúncios fora do ar: itens 43" not in str(txt)]
    r += 1
    for rot, txt in analise:
        ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=3)
        ws.merge_cells(start_row=r, start_column=4, end_row=r, end_column=17)
        a = ws.cell(r, 2, rot)
        a.font, a.alignment, a.fill = F_B, QUEBRA, FILL_KPI
        b = ws.cell(r, 4, txt)
        b.font, b.alignment, b.fill = F_INPUT, QUEBRA, PatternFill("solid", fgColor="FFFDE7")
        ws.row_dimensions[r].height = 62 if len(txt or "") > 200 else 30
        for cc in range(2, 18):
            ws.cell(r, cc).border = BORDA
        r += 1

    # ---------- gráficos
    lin = r + 2
    ws.row_breaks.append(Break(id=lin - 2))  # página 1 = resumo; gráficos a partir da página 2
    ws.cell(lin - 1, 2, "GRÁFICOS").font = F_SEC

    g = LineChart()
    for col_n in (6, 7, 9, 10):  # visitas, visitantes, cliques, possíveis
        g.add_data(Reference(wb["Quadros"], min_col=col_n, min_row=1, max_row=nq), titles_from_data=True)
    g.set_categories(Reference(wb["Quadros"], min_col=4, min_row=2, max_row=nq))
    g.y_axis.title = "acumulado"
    for s in g.series:
        s.smooth = False
        s.marker.symbol = "circle"
    ws.add_chart(grafico(g, "Evolução quadro a quadro"), f"B{lin}")

    g = BarChart()
    g.type = "bar"
    g.add_data(Reference(wb["Calc"], min_col=5, min_row=2, max_row=8), titles_from_data=False)
    g.set_categories(Reference(wb["Calc"], min_col=4, min_row=2, max_row=8))
    g.legend = None
    g.dataLabels = DataLabelList()
    g.dataLabels.showVal = True
    g.y_axis.scaling.orientation = "minMax"
    g.x_axis.scaling.orientation = "maxMin"
    g.series[0].graphicalProperties.solidFill = "1F4E79"
    ws.add_chart(grafico(g, "Funil de conversão (real)"), f"J{lin}")
    g.legend = None

    lin += 16
    g = BarChart()
    g.type = "bar"
    g.add_data(Reference(wb["Campanhas"], min_col=6, min_row=1, max_row=nc), titles_from_data=True)
    g.add_data(Reference(wb["Campanhas"], min_col=8, min_row=1, max_row=nc), titles_from_data=True)
    g.set_categories(Reference(wb["Campanhas"], min_col=5, min_row=2, max_row=nc))
    g.x_axis.scaling.orientation = "maxMin"
    ws.add_chart(grafico(g, "Visitas e cliques por campanha"), f"B{lin}")

    g = DoughnutChart()
    g.add_data(Reference(wb["Calc"], min_col=8, min_row=2, max_row=5), titles_from_data=False)
    g.set_categories(Reference(wb["Calc"], min_col=7, min_row=2, max_row=5))
    g.dataLabels = DataLabelList()
    g.dataLabels.showPercent = True
    ws.add_chart(grafico(g, "Origem do tráfego (classificada)"), f"J{lin}")

    lin += 16
    ws.row_breaks.append(Break(id=lin - 2))
    g = BarChart()
    g.add_data(Reference(wb["Diario"], min_col=2, min_row=1, max_row=nd), titles_from_data=True)
    g.set_categories(Reference(wb["Diario"], min_col=1, min_row=2, max_row=nd))
    g.x_axis.number_format = "dd/mm"
    l2 = LineChart()
    l2.add_data(Reference(wb["Diario"], min_col=3, min_row=1, max_row=nd), titles_from_data=True)
    g += l2
    ws.add_chart(grafico(g, "Visitas por dia + média móvel 7 dias"), f"B{lin}")

    g = BarChart()
    g.type = "bar"
    g.add_data(Reference(wb["Produtos"], min_col=3, min_row=1, max_row=npd), titles_from_data=True)
    g.set_categories(Reference(wb["Produtos"], min_col=2, min_row=2, max_row=npd))
    g.x_axis.scaling.orientation = "maxMin"
    g.legend = None
    g.series[0].graphicalProperties.solidFill = "A9D18E"
    ws.add_chart(grafico(g, "Produtos mais clicados"), f"J{lin}")

    lin += 16
    hc, hn = pos["Horário"]
    g = BarChart()
    g.add_data(Reference(wb["Perfil"], min_col=hc + 1, min_row=1, max_row=hn), titles_from_data=True)
    g.set_categories(Reference(wb["Perfil"], min_col=hc + 2, min_row=2, max_row=hn))
    g.legend = None
    ws.add_chart(grafico(g, "Visitas por horário (Brasília)"), f"B{lin}")

    dc, dn = pos["Dispositivo"]
    g = DoughnutChart()
    g.add_data(Reference(wb["Perfil"], min_col=dc + 1, min_row=2, max_row=max(dn, 2)), titles_from_data=False)
    g.set_categories(Reference(wb["Perfil"], min_col=dc, min_row=2, max_row=max(dn, 2)))
    g.dataLabels = DataLabelList()
    g.dataLabels.showPercent = True
    ws.add_chart(grafico(g, "Dispositivo"), f"J{lin}")

    lin += 16
    g = BarChart()
    g.add_data(Reference(wb["Calc"], min_col=14, min_row=2, max_row=8), titles_from_data=True)
    g.set_categories(Reference(wb["Calc"], min_col=10, min_row=3, max_row=8))
    g.y_axis.numFmt = '"R$" #,##0'
    g.dataLabels = DataLabelList()
    g.dataLabels.showVal = True
    g.legend = None
    g.series[0].graphicalProperties.solidFill = "70AD47"
    ws.add_chart(grafico(g, "Comissão aprovada por mês (R$)"), f"B{lin}")

    g = DoughnutChart()
    g.add_data(Reference(wb["Calc"], min_col=17, min_row=2, max_row=5), titles_from_data=False)
    g.set_categories(Reference(wb["Calc"], min_col=16, min_row=2, max_row=5))
    g.dataLabels = DataLabelList()
    g.dataLabels.showVal = True
    ws.add_chart(grafico(g, "Situação dos anúncios no Mercado Livre"), f"J{lin}")
    from openpyxl.chart.series import DataPoint
    for idx, cor in enumerate(["70AD47", "ED7D31", "C00000", "A5A5A5"]):
        pt = DataPoint(idx=idx)
        pt.graphicalProperties.solidFill = cor
        g.series[0].dPt.append(pt)

    lin += 16
    g = LineChart()
    g.add_data(Reference(wb["Quadros"], min_col=17, min_row=1, max_row=nq), titles_from_data=True)
    g.set_categories(Reference(wb["Quadros"], min_col=4, min_row=2, max_row=nq))
    g.legend = None
    ws.add_chart(grafico(g, "Ritmo: visitas por hora entre relatórios"), f"B{lin}")
    # dados do Quadro_do_Dia: SÓ O ORGÂNICO (sem anúncio pago e sem teste), 14 dias, o DIA MAIS NOVO EM CIMA.
    # Os 3 quadros que ficavam no fim do Painel saíram em 10/12/2026 (pedido do dono): o Quadro_do_Dia já junta tudo.
    COLUNAS_ORIG = ["Instagram", "Facebook", "Pinterest", "Direto ou site", "Outros"]

    def coluna_origem(g):
        if g["classe"] in ("Anúncio pago", "Teste") or "sanitized" in g["origem"].lower():
            return None
        nome_o = g["origem"].lower()
        if nome_o.startswith("instagram"):
            return "Instagram"
        if nome_o.startswith("facebook"):
            return "Facebook"
        if "pinterest" in nome_o:
            return "Pinterest"
        if g["classe"] in ("Interno (botões do site)", "Direto / sem origem"):
            return "Direto ou site"
        return "Outros"

    hoje_d = datetime.now().date()
    dias_q = [hoje_d - timedelta(days=i) for i in range(14)]  # hoje primeiro
    vis_q = {d: dict.fromkeys(COLUNAS_ORIG, 0) for d in dias_q}
    cli_q = {d: dict.fromkeys(COLUNAS_ORIG, 0) for d in dias_q}
    for g in origens:
        col_o = coluna_origem(g)
        if col_o is None:
            continue
        for destino_q, campo in ((vis_q, "dias"), (cli_q, "dias_cl")):
            for d, n in g[campo]:
                if d in destino_q:
                    destino_q[d][col_o] += n

    ws.print_area = f"A1:R{lin + 16}"  # termina no último gráfico
    ws.page_setup.orientation = "portrait"
    ws.page_setup.paperSize = ws.PAPERSIZE_A4
    ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_options.horizontalCentered = True
    ws.page_margins.left = ws.page_margins.right = 0.3

    # ---------- Quadro_do_Dia: quadro único, 1ª página do PDF (pedido do dono em 10/12/2026)
    qd = wb.create_sheet("Quadro_do_Dia", 0)
    for letra, larg in zip("ABCDEFGHI", (19, 13, 13, 13, 13, 15, 11, 18, 36)):
        qd.column_dimensions[letra].width = larg
    qd["A1"], qd["A1"].font = "QUADRO DO DIA · comprenolink.net", Font(name=FONTE, size=20, bold=True, color=AZUL)
    qd["A2"] = (f"Só orgânico (sem anúncio pago). Últimos 14 dias, hoje em cima. "
                f"Montado em {datetime.now():%d/%m/%Y %H:%M}.")
    qd["A2"].font = Font(name=FONTE, size=11, color="595959")

    def linha_qd(n, valores, cabec=False, destaque=False, altura=24):
        for ci, v in enumerate(valores, start=1):
            cel = qd.cell(n, ci, v)
            cel.border, cel.alignment = BORDA, CENTRO
            cel.font = (Font(name=FONTE, size=12, bold=True, color="FFFFFF") if cabec
                        else Font(name=FONTE, size=13, bold=destaque or ci in (1, 2, 7)))
            if cabec:
                cel.fill = FILL_H
            elif destaque:
                cel.fill = FILL_KPI
        qd.row_dimensions[n].height = altura

    linha_qd(4, ["Dia", "Visitas no blog", "Vieram do Instagram", "Do Facebook", "Do Pinterest", "Direto ou pelo site",
                 "Outros", "Cliques para o Mercado Livre", "De onde veio o clique"], cabec=True, altura=36)
    n = 4
    for d in dias_q:
        n += 1
        origem_cl = ", ".join(f"{k} {v}" for k, v in sorted(cli_q[d].items(), key=lambda x: -x[1]) if v) or "sem clique"
        linha_qd(n, [f"{d:%d/%m}" + (" (hoje)" if d == hoje_d else ""), sum(vis_q[d].values())]
                 + [vis_q[d][k] for k in COLUNAS_ORIG] + [sum(cli_q[d].values()), origem_cl],
                 destaque=(d == hoje_d))
    n += 1
    tot_cli = {k: sum(cli_q[d][k] for d in dias_q) for k in COLUNAS_ORIG}
    linha_qd(n, ["TOTAL 14 dias", sum(sum(vis_q[d].values()) for d in dias_q)]
             + [sum(vis_q[d][k] for d in dias_q) for k in COLUNAS_ORIG]
             + [sum(tot_cli.values()),
                ", ".join(f"{k} {v}" for k, v in sorted(tot_cli.items(), key=lambda x: -x[1]) if v) or "sem clique"],
             destaque=True)
    # Pinterest completo (11/12/2026, pedido do dono): o que o Pinterest mostra + o que o rastreador do blog registrou
    pins = ler_pinterest()
    blog_pin = {}
    for g in origens:
        if "pinterest" in g["origem"].lower() and g["classe"] != "Teste":
            tot = blog_pin.setdefault(g["conteudo"], [0, 0])
            tot[0] += g["visitas"]
            tot[1] += g["cliques"]

    def linha_pin(n, valores, cabec=False, destaque=False, altura=20):
        for (c1, c2), v in zip(((1, 3), (4, 4), (5, 5), (6, 6), (7, 8), (9, 9)), valores):
            for ci in range(c1, c2 + 1):
                cel = qd.cell(n, ci)
                cel.border, cel.alignment = BORDA, CENTRO
                if cabec:
                    cel.fill = FILL_H
                elif destaque:
                    cel.fill = FILL_KPI
            cel = qd.cell(n, c1, v)
            cel.font = (Font(name=FONTE, size=11, bold=True, color="FFFFFF") if cabec
                        else Font(name=FONTE, size=12, bold=destaque))
            if c2 > c1:
                qd.merge_cells(start_row=n, start_column=c1, end_row=n, end_column=c2)
        qd.row_dimensions[n].height = altura

    n += 2
    qd.cell(n, 1, "PINTEREST · cada Pin publicado").font = Font(name=FONTE, size=15, bold=True, color=AZUL)
    n += 1
    lido = max((p["quando"] for p in pins), default=None)
    qd.cell(n, 1, (f"Números do Pinterest lidos em {lido:%d/%m/%Y %H:%M}. " if lido else "Sem leitura do Pinterest ainda. ")
            + "Visitas e cliques no blog vêm do rastreador (total acumulado).").font = Font(name=FONTE, size=11, color="595959")
    n += 1
    linha_pin(n, ["Pin (produto)", "Vezes visto", "Salvos", "Cliques no Pin", "Visitas no blog", "Cliques para o Mercado Livre"],
              cabec=True, altura=32)
    soma = [0, 0, 0, 0, 0]
    usados = set()
    for p in sorted(pins, key=lambda x: (-x["cliques"], -x["visualizacoes"], x["item"])):
        chave_pin = f"item{p['item']}"
        usados.add(chave_pin)
        v_blog, c_blog = blog_pin.get(chave_pin, (0, 0))
        valores = [p["visualizacoes"], p["salvos"], p["cliques"], v_blog, c_blog]
        soma = [a + b for a, b in zip(soma, valores)]
        n += 1
        linha_pin(n, [p["titulo"]] + valores)
    outros_v = sum(v[0] for k, v in blog_pin.items() if k not in usados)
    outros_c = sum(v[1] for k, v in blog_pin.items() if k not in usados)
    if outros_v or outros_c:
        n += 1
        linha_pin(n, ["Outras visitas vindas do Pinterest", "—", "—", "—", outros_v, outros_c])
        soma[3] += outros_v
        soma[4] += outros_c
    n += 1
    linha_pin(n, ["TOTAL Pinterest"] + soma, destaque=True)
    qd.print_area = f"A1:I{n}"
    qd.page_setup.orientation = "landscape"
    qd.page_setup.paperSize = qd.PAPERSIZE_A4
    qd.page_setup.fitToWidth, qd.page_setup.fitToHeight = 1, 1
    qd.sheet_properties.pageSetUpPr.fitToPage = True
    qd.print_options.horizontalCentered = True
    qd.page_margins.left = qd.page_margins.right = 0.3
    qd.page_margins.top = qd.page_margins.bottom = 0.4

    # ---------- Como usar
    ws = wb.create_sheet("Como usar")
    ws.column_dimensions["A"].width = 120
    texto = [
        ("COMO ATUALIZAR O PAINEL", F_SEC),
        ("1. Gere o relatório de acessos normalmente e salve o HTML (relatorio_acessos_anuncios_AAAA-MM-DD_HHhMM.html) nesta pasta.", F_N),
        ("2. Feche esta planilha no Excel e dê dois cliques em ATUALIZAR_PAINEL.bat (mesma pasta).", F_N),
        ("3. O painel usa 1 relatório por dia (o último do dia) e grava as métricas de cada dia em historico_consolidado\\historico_quadros.csv. "
         "Depois de cada atualização, o .bat manda para a Lixeira os PDFs, HTMLs, backups e verificações antigos (quantos manter: aba Metas).", F_N),
        ("4. Vendas: exporte o relatório de vendas/ganhos do ML Afiliados (CSV ou Excel) para D:\\Projeto_Blog_Comprenolink\\Relatorios_Diarios_Anuncios\\vendas_afiliados e atualize.", F_N),
        ("5. Anúncios: o .bat também abre o link de afiliado de cada produto do guia e registra se o anúncio está ativo, pausado ou "
         "removido (abas Anuncios e Anuncios_Hist). O ML não informa publicamente o motivo; o painel mostra o aviso do ML e uma causa provável.", F_N),
        ("", F_N),
        ("O QUE VOCÊ PODE EDITAR (preservado ao atualizar) — células amarelas/texto azul", F_SEC),
        ("• Metas: metas, fuso e comissão média usadas nas projeções e nos alertas.", F_N),
        ("• Visitantes › Ignorar (S/N): digite S nos seus acessos e testes para ver os números REAIS.", F_N),
        ("• Quadros › Observação: anote o que mudou no blog naquele momento (ex.: 'publiquei vídeo TikTok 01').", F_N),
        ("• Vendas: linhas digitadas com Fonte = manual.", F_N),
        ("• Painel › Análise do especialista: conclusão e pontos de atenção escritos à mão.", F_N),
        ("", F_N),
        ("ABAS", F_SEC),
        ("Painel = KPIs, conclusão automática, pontos de atenção e gráficos · Quadros = histórico de relatórios · Campanhas, Produtos, "
         "Visitantes, Diario, Perfil = detalhes do último relatório · Vendas = ML Afiliados · Calc = apoio dos gráficos · Metas = premissas.", F_N),
        ("", F_N),
        ("Backups automáticos de cada versão anterior ficam em Relatorios_Diarios_Anuncios\\_backup_painel (últimos 15).", F_SUB),
    ]
    for i, (t, f) in enumerate(texto, start=1):
        c = ws.cell(i, 1, t)
        c.font, c.alignment = f, Alignment(wrap_text=True, vertical="top")

    wb.calculation.fullCalcOnLoad = True
    quadro_score(wb, preservado["ignorar"], fuso_h)
    quadro_visitas_30_dias(wb, fuso_h)
    return wb


def backup():
    if not os.path.exists(ARQ):
        return
    os.makedirs(PASTA_BACKUP, exist_ok=True)
    destino = os.path.join(PASTA_BACKUP, datetime.now().strftime("Painel_%Y%m%d_%H%M%S.xlsx"))
    shutil.copy2(ARQ, destino)
    antigos = sorted(glob.glob(os.path.join(PASTA_BACKUP, "Painel_*.xlsx")))
    for a in antigos[:-15]:  # nada é apagado: vai para old_bkp
        os.makedirs(os.path.join(PASTA_BACKUP, "old_bkp"), exist_ok=True)
        os.replace(a, os.path.join(PASTA_BACKUP, "old_bkp", os.path.basename(a)))


def _dia_e_hora(caminho):
    m = re.search(r"(\d{4}-\d{2}-\d{2})_(\d{2})h(\d{2})", os.path.basename(caminho))
    return (m.group(1), m.group(2) + m.group(3)) if m else (None, None)


def arquivar_relatorios():
    """Guarda em _historico_relatorios uma cópia do ÚLTIMO relatório de cada dia (1 por dia).
    O histórico não se perde se a pasta principal for limpa; a pasta principal nunca é apagada."""
    os.makedirs(PASTA_HIST_HTML, exist_ok=True)
    for a in glob.glob(os.path.join(PASTA, "relatorio_acessos_anuncios_*.html")):
        destino = os.path.join(PASTA_HIST_HTML, os.path.basename(a))
        if not os.path.exists(destino) or os.path.getsize(destino) != os.path.getsize(a):
            shutil.copy2(a, destino)
    ultimo_do_dia = {}
    copias = glob.glob(os.path.join(PASTA_HIST_HTML, "relatorio_acessos_anuncios_*.html"))
    for a in copias:
        dia, hora = _dia_e_hora(a)
        if dia and (dia not in ultimo_do_dia or hora > _dia_e_hora(ultimo_do_dia[dia])[1]):
            ultimo_do_dia[dia] = a
    for a in copias:
        dia, _ = _dia_e_hora(a)
        if dia and ultimo_do_dia[dia] != a:
            os.remove(a)  # cópia mais antiga do mesmo dia (só dentro de _historico_relatorios)
    # o mesmo relatório pode estar nas duas pastas; a leitura descarta repetidos pela data de geração
    return sorted(glob.glob(os.path.join(PASTA, "relatorio_acessos_anuncios_*.html")) +
                  glob.glob(os.path.join(PASTA_HIST_HTML, "relatorio_acessos_anuncios_*.html")))


def consolidar_quadros(rels):
    """Grava as métricas de cada dia em historico_quadros.csv (1 linha por dia) e devolve a lista de quadros para
    o painel: todos os dias do CSV + o relatório mais novo completo (campanhas, produtos, visitantes...).
    Assim os HTML antigos podem ir para a Lixeira sem perder a evolução."""
    os.makedirs(os.path.dirname(HIST_QUADROS), exist_ok=True)
    dias = {}
    if os.path.exists(HIST_QUADROS):
        for r in csv.DictReader(open(HIST_QUADROS, encoding="utf-8-sig"), delimiter=";"):
            q = {k: r.get(k, "") for k in COLS_QUADROS}
            q["gerado"] = _data(q["gerado"])
            for k in ("ao_vivo", "visitas", "visitantes", "vindas_link", "cliques", "possiveis", "aprovadas",
                      "pendentes", "outras_paginas"):
                v = _valor(q[k])
                q[k] = int(v) if v is not None and float(v).is_integer() else v
            if q["gerado"]:
                dias[q["dia"]] = q
    for r in rels:
        q = r["q"]
        dia = q["gerado"].strftime("%Y-%m-%d")
        if dia not in dias or q["gerado"] >= dias[dia]["gerado"]:
            dias[dia] = dict(q, dia=dia)
    with open(HIST_QUADROS, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=COLS_QUADROS, delimiter=";", extrasaction="ignore")
        w.writeheader()
        for dia in sorted(dias):
            linha = dict(dias[dia])
            linha["gerado"] = linha["gerado"].strftime("%Y-%m-%d %H:%M")
            w.writerow({k: ("" if linha.get(k) is None else linha.get(k)) for k in COLS_QUADROS})
    completo = max(rels, key=lambda r: r["q"]["gerado"])
    quadros = [{"q": dias[d]} for d in sorted(dias)]
    quadros = [completo if x["q"]["gerado"] == completo["q"]["gerado"] else x for x in quadros]
    if quadros[-1] is not completo:  # o CSV tem dia mais novo do que qualquer HTML (não deveria acontecer)
        quadros.append(completo)
    return quadros


def main():
    arquivos = arquivar_relatorios()
    if not arquivos:
        print("Nenhum relatorio_acessos_anuncios_*.html encontrado em", PASTA, "nem em", PASTA_HIST_HTML)
        return 1
    rels, vistos = [], set()
    for a in arquivos:
        try:
            r = ler_relatorio(a)
        except Exception as e:
            print("  ! ignorado", os.path.basename(a), "->", e)
            continue
        if r["q"]["gerado"] in vistos:
            continue
        vistos.add(r["q"]["gerado"])
        rels.append(r)
    # 1 quadro por dia: fica o último relatório de cada dia (os relatórios são acumulados)
    por_dia = {}
    for r in rels:
        dia = r["q"]["gerado"].date()
        if dia not in por_dia or r["q"]["gerado"] > por_dia[dia]["q"]["gerado"]:
            por_dia[dia] = r
    rels = sorted(por_dia.values(), key=lambda r: r["q"]["gerado"])
    rels = consolidar_quadros(rels)
    vendas, avisos = ler_vendas()
    vendas = consolidar_vendas(vendas)
    preservado = ler_preservados()
    anuncios, hist_anuncios = ler_status_anuncios()
    wb = montar(rels, vendas, preservado, avisos, anuncios, hist_anuncios)
    backup()
    try:
        wb.save(ARQ)
    except PermissionError:
        print("\nNão consegui salvar: feche a planilha no Excel e rode de novo.")
        return 2
    print(f"Painel atualizado: {ARQ}")
    print(f"  {len(rels)} relatório(s) · último {rels[-1]['q']['gerado']:%d/%m/%Y %H:%M} · {len(vendas)} venda(s) no histórico"
          f" · {len(preservado['vendas_manuais'])} manual(is) · {len(anuncios)} anúncio(s) verificados"
          f" ({sum(a['status'] != 'Ativo' for a in anuncios)} fora do ar)")
    for a in avisos:
        print("  ! vendas:", a)
    return 0


if __name__ == "__main__":
    sys.exit(main())
