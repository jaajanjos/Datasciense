# -*- coding: utf-8 -*-
"""AVALIAÇÃO DAS MELHORIAS DO BLOG — ANTES (M0, 18/11) x DEPOIS (02 a 14/12), piloto M4.
Rodar:  python -X utf8 gerar_avaliacao_melhorias_blog.py
Saida: D:/Projeto_Blog_Comprenolink/0- Pendencias/1_Pendencias/AVALIACAO_MELHORIAS_BLOG_14_12_2026.pdf
Fonte: Relatorios_Diarios_Anuncios/dados_acessos/acessos_20261214_2036.csv (rastreador do blog), sem campanhas
teste_rastreio* e sem origem teste*. Só leitura; nada alterado no blog nem na conta de anúncios Meta.
"""
import csv
import os
import sys
from collections import defaultdict
from datetime import datetime

sys.path.insert(0, r"D:\Projeto_Blog_Comprenolink\0- Pendencias\5_Plano_turbinar_anuncio_instagram")
from gerar_pdf_plano_turbinar import (AZUL_C, CINZA, CLARO, ESCURO, LARANJA, LARANJA_C, S, VERDE,  # noqa: E402
                                      VERDE_C, VERMELHO, VERMELHO_C, tabela)
from reportlab.lib import colors  # noqa: E402
from reportlab.lib.pagesizes import A4  # noqa: E402
from reportlab.lib.units import cm  # noqa: E402
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle  # noqa: E402

AGORA = datetime.now()
PASTA_SAIDA = r"D:\Projeto_Blog_Comprenolink\0- Pendencias\1_Pendencias"
SAIDA = os.path.join(PASTA_SAIDA, "AVALIACAO_MELHORIAS_BLOG_14_12_2026.pdf")
CSV_ACESSOS = r"D:\Projeto_Blog_Comprenolink\Relatorios_Diarios_Anuncios\dados_acessos\acessos_20261214_2036.csv"
AZUL = colors.HexColor("#0369A1")
P = lambda t, e="p": Paragraph(t, S[e])  # noqa: E731

DATE_INI = datetime(2026, 12, 2)
DATE_FIM = datetime(2026, 12, 14, 23, 59, 59)
# 2 sessões (mesmo visitante cada), computador/Windows, que navegaram e clicaram em quase todas as páginas
# do site em intervalos de segundos (07/12 23:26-23:53 e 10/12 20:52-20:54) — padrão incompatível com leitura
# humana normal de conteúdo; tratadas à parte para não distorcer a leitura (ver OBS no PDF).
SESSOES_ATIPICAS = {"mxdwgr2hj0jset5k", "mxi1a2tc59ywr28g"}

# ---- linha de base M0 (18/11/2026), do BASELINE_MELHORIAS_BLOG_18_11_2026.md ----
BASE_PAGINAS = {  # pagina: (visitas, cliques)
    "/melhores-produtos-mercado-livre-2026/": (478, 70),
    "/tecnologia-e-informatica/": (286, 3),
    "/": (265, 0),
    "/black-friday/": (49, 0),
    "/5-2/": (33, 5),
    "/contato/": (29, 0),
    "/sobre/": (25, 0),
    "/ferramentas-e-utilidades/": (25, 3),
    "/casa-e-eletrodomesticos/": (18, 7),
    "/audio-e-tv/": (16, 0),
    "/casa-cama-e-decoracao/": (16, 1),
    "/esporte-e-fitness/": (15, 0),
    "/beleza-e-saude/": (14, 0),
    "/politica-de-privacidade/": (14, 0),
    "/presentes-de-natal/": (5, 0),
    "/bebe-e-maternidade/": (4, 1),
    "/moda-infantil-e-juvenil/": (2, 0),
}
BASE_TOTAL_V, BASE_TOTAL_C = 1294, 90
BASE_AD_V, BASE_AD_C = 260, 2  # instagram/paid, dentro do total acima


def is_teste(row):
    camp = (row["campanha"] or "").lower()
    org = (row["origem"] or "").lower()
    return camp.startswith("teste_rastreio") or org.startswith("teste")


def is_ad(row):
    return (row["origem"] or "").lower() == "instagram" and (row["meio"] or "").lower() == "paid"


def carregar_periodo():
    with open(CSV_ACESSOS, encoding="utf-8-sig") as f:
        linhas = list(csv.DictReader(f, delimiter=";"))
    periodo = []
    for r in linhas:
        try:
            dt = datetime.strptime(r["criado_em"], "%Y-%m-%d %H:%M:%S")
        except ValueError:
            continue
        if DATE_INI <= dt <= DATE_FIM and not is_teste(r):
            periodo.append(r)
    return periodo


def contagem_por_pagina(linhas):
    v, c = defaultdict(int), defaultdict(int)
    for r in linhas:
        if r["tipo"] == "visita":
            v[r["pagina"]] += 1
        elif r["tipo"] == "clique":
            c[r["pagina"]] += 1
    return v, c


def pct(c, v):
    return (c / v * 100) if v else 0.0


def fmt_pct(c, v):
    return f"{pct(c, v):.1f}%" if v else "—"


def main():
    periodo = carregar_periodo()
    ads = [r for r in periodo if is_ad(r)]
    organico = [r for r in periodo if not is_ad(r)]
    atipicas = [r for r in periodo if r["sessao"] in SESSOES_ATIPICAS]
    sem_atipica = [r for r in periodo if r["sessao"] not in SESSOES_ATIPICAS]

    v_bruto, c_bruto = contagem_por_pagina(periodo)
    v_lim, c_lim = contagem_por_pagina(sem_atipica)

    tv_bruto, tc_bruto = sum(v_bruto.values()), sum(c_bruto.values())
    tv_lim, tc_lim = sum(v_lim.values()), sum(c_lim.values())
    v_atip = sum(1 for r in atipicas if r["tipo"] == "visita")
    c_atip = sum(1 for r in atipicas if r["tipo"] == "clique")

    base_organico_v = BASE_TOTAL_V - BASE_AD_V
    base_organico_c = BASE_TOTAL_C - BASE_AD_C

    doc = SimpleDocTemplate(SAIDA, pagesize=A4, leftMargin=1.8 * cm, rightMargin=1.8 * cm,
                            topMargin=1.8 * cm, bottomMargin=1.6 * cm,
                            title="Avaliação das melhorias do blog — antes x depois", author="comprenolink.net")
    LARG = A4[0] - 3.6 * cm
    H = []

    H.append(Paragraph("Avaliação das melhorias do blog — antes x depois", S["h1"]))
    H.append(Paragraph(f"comprenolink.net · gerado em {AGORA:%d/%m/%Y} às {AGORA:%H:%M} · só leitura, "
                        "nada alterado no blog nem na conta de anúncios Meta", S["pq"]))
    H.append(Paragraph("Plano aprovado em 17/11/2026 (Planejamento_de_melhorias_blog_em_relação_concorrentes.pdf). "
                        "Linha de base M0: 18/11/2026. Melhorias M1, M2, M3, M6 e M7 aplicadas de 01 a 07/12; piloto M4 "
                        "(Áudio e TV) publicado em 03/12. Anúncio pago encerrado em 28/11 — o período abaixo é 100% orgânico.",
                        S["p"]))

    H.append(Paragraph("1. Metodologia", S["h2"]))
    H.append(Paragraph(
        f"Fonte: rastreador do blog, arquivo acessos_20261214_2036.csv. Período avaliado: 02/12 a 14/12/2026 (13 dias), "
        f"excluídas campanhas teste_rastreio* e origem teste*. Tráfego de anúncio (instagram/paid) separado do orgânico: "
        f"<b>{len(ads)} visitas de anúncio</b> no período (confirma que não há mais anúncio pago rodando). "
        f"Total orgânico bruto: <b>{tv_bruto} visitas e {tc_bruto} cliques de saída ({fmt_pct(tc_bruto, tv_bruto)})</b>.",
        S["p"]))
    H.append(Paragraph(
        f"<b>Atenção (qualidade do dado):</b> 2 sessões (mesmo computador/Windows cada, uma em 07/12 à noite e outra em "
        f"10/12) navegaram e clicaram em praticamente todas as páginas do site em intervalos de poucos segundos — padrão "
        f"incompatível com leitura humana normal, mais parecido com um teste do próprio sistema. Juntas somam "
        f"{v_atip} visitas e {c_atip} cliques brutos. Por transparência, as tabelas abaixo trazem o número BRUTO (mesma "
        f"metodologia da linha de base) e, entre parênteses, o número SEM essas 2 sessões.", S["pq"]))
    H.append(Paragraph(
        f"Sem as 2 sessões: {tv_lim} visitas e {tc_lim} cliques ({fmt_pct(tc_lim, tv_lim)}) — a saída geral muda pouco "
        f"(17,8% para 18,3%), mas o resultado de páginas isoladas (ex.: tecnologia-e-informatica) muda bastante; ver nota "
        f"na tabela 2.", S["pq"]))
    H.append(Spacer(1, 4))

    H.append(Paragraph("2. Saída por página — antes (M0, 18/11) x depois (02 a 14/12)", S["h2"]))
    paginas = sorted(set(BASE_PAGINAS) | set(v_bruto), key=lambda p: -BASE_PAGINAS.get(p, (0, 0))[0])
    linhas = [["Página", "Antes (visitas/cliques, saída)", "Depois bruto", "Depois sem atípica"]]
    for p in paginas:
        bv, bc = BASE_PAGINAS.get(p, (0, 0))
        antes = f"{bv} / {bc} ({fmt_pct(bc, bv)})" if bv else "—"
        dv, dc = v_bruto.get(p, 0), c_bruto.get(p, 0)
        depois_b = f"{dv} / {dc} ({fmt_pct(dc, dv)})" if dv else "0 / 0 (—)"
        lv, lc = v_lim.get(p, 0), c_lim.get(p, 0)
        depois_l = f"{lv} / {lc} ({fmt_pct(lc, lv)})" if lv else "0 / 0 (—)"
        linhas.append([p, antes, depois_b, depois_l])
    H.append(tabela(linhas, [0.40, 0.23, 0.185, 0.185], cab_cor=AZUL))
    H.append(Spacer(1, 6))
    H.append(Paragraph(
        "Leitura: na página inicial (/) a saída foi de 0,0% (0 cliques em 265 visitas) na linha de base para "
        f"{fmt_pct(c_bruto.get('/', 0), v_bruto.get('/', 0))} agora — melhora real e presente mesmo sem as sessões "
        "atípicas. No guia (melhores-produtos) e em tecnologia-e-informatica a amostra atual é pequena (menos de 50 "
        "visitas, contra centenas na linha de base) e o resultado muda muito ao tirar as 2 sessões atípicas "
        "(tecnologia cai de 28,6% para 0,0%): <b>não dá para concluir melhora ou piora nessas duas páginas ainda</b>, "
        "só acompanhar.", S["p"]))

    H.append(Paragraph("3. Saída por origem (período 02 a 14/12, bruto)", S["h2"]))
    vo, co = defaultdict(int), defaultdict(int)
    for r in periodo:
        if r["tipo"] == "visita":
            vo[(r["origem"] or "(direto)", r["meio"] or "-")] += 1
        elif r["tipo"] == "clique":
            co[(r["origem"] or "(direto)", r["meio"] or "-")] += 1
    linhas2 = [["Origem / meio", "Visitas", "Cliques", "Saída"]]
    for k in sorted(set(vo) | set(co), key=lambda k: -vo[k]):
        linhas2.append([f"{k[0]} / {k[1]}", str(vo[k]), str(co[k]), fmt_pct(co[k], vo[k])])
    H.append(tabela(linhas2, [0.4, 0.2, 0.2, 0.2], cab_cor=AZUL))
    H.append(Spacer(1, 4))
    H.append(Paragraph(
        f"Comparando com a linha de base só da parte orgânica (sem o anúncio, que não existe mais): "
        f"{base_organico_v} visitas e {base_organico_c} cliques ({fmt_pct(base_organico_c, base_organico_v)}) em 18/11, "
        f"contra {tv_bruto} visitas e {tc_bruto} cliques ({fmt_pct(tc_bruto, tv_bruto)}) agora. A taxa de saída subiu, "
        f"mas o volume de visitas por dia caiu (de ≈34/dia de orgânico na linha de base para ≈{tv_bruto // 13}/dia agora), "
        "porque o anúncio que ajudava a trazer gente também acabou.", S["p"]))

    H.append(Paragraph("4. Piloto M4 (categoria Áudio e TV) — meta: saída ≥ 8% com 30+ visitas", S["h2"]))
    m4_v, m4_c = v_bruto.get("/audio-e-tv/", 0), c_bruto.get("/audio-e-tv/", 0)
    m4_v_lim, m4_c_lim = v_lim.get("/audio-e-tv/", 0), c_lim.get("/audio-e-tv/", 0)
    H.append(Paragraph(
        f"Linha de base (18/11): 16 visitas, 0 cliques (0,0%). Agora (02 a 14/12), bruto: <b>{m4_v} visitas, {m4_c} "
        f"cliques</b>. Sem as 2 sessões atípicas: <b>{m4_v_lim} visitas, {m4_c_lim} cliques</b> — ou seja, as "
        f"{m4_v} visitas brutas vieram inteiramente daquelas 2 sessões de navegação muito rápida, não de visitantes "
        "reais.", S["p"]))
    H.append(Paragraph(
        "<b>Conclusão do piloto M4: não dá para avaliar.</b> A categoria não recebeu nenhuma visita real identificável "
        "no período de 13 dias desde a publicação (03/12); a amostra é zero, muito abaixo das 30 visitas mínimas da "
        "meta. Isso não quer dizer que o destaque da página não funcione — pode ser que o Google simplesmente não "
        "esteja mandando visitas a essa página específica ainda (questão de tráfego, não de conversão). Recomenda-se "
        "checar impressões/cliques dessa página no Search Console antes da decisão de 22/12, e não tratar a falta de "
        "dado como fracasso do M4.", S["p"]))

    H.append(Paragraph("5. Conclusão geral e recomendação para a decisão de 22/12", S["h2"]))
    concl = [
        "<b>Sinal positivo, amostra pequena:</b> a saída orgânica geral foi de ≈8,5% (linha de base, só parte orgânica) "
        "para 17,8%/18,3% agora — quase dobrou — mas são 185 visitas contra 1.034 da linha de base; é cedo para "
        "declarar vitória.",
        "<b>Página inicial melhorou de forma clara</b> (0% para ≈9-13% de saída), inclusive sem as sessões atípicas: "
        "é o resultado mais confiável desta leitura.",
        "<b>Guia e tecnologia-e-informatica:</b> resultado inconclusivo (muda demais ao tirar as 2 sessões atípicas); "
        "não usar para decidir nada ainda.",
        "<b>M4 (Áudio e TV):</b> zero amostra real; não há dado para expandir nem para encerrar o piloto. Esperar mais "
        "tráfego ou investigar se a página está recebendo visitas do Google antes de decidir.",
        "<b>Recomendação para 22/12:</b> NÃO reduzir os itens por tela nem expandir destaques ainda com base só nestes "
        "dados — manter o formato atual mais 1 a 2 semanas e juntar mais uma leitura (sem anúncio pago, tráfego baixo, "
        "qualquer decisão agora seria com achismo, não com dado). Se até 22/12 o volume de visitas continuar baixo "
        "(dezenas por semana), o ponto central deixa de ser o layout da página e passa a ser trazer mais visitas "
        "(Google/Search Console), que é o gargalo real hoje.",
    ]
    for c in concl:
        H.append(Paragraph("• " + c, S["p"]))

    doc.build(H)
    print("PDF:", SAIDA)

    pasta = os.path.dirname(SAIDA)
    bkp = os.path.join(pasta, "old_bkp")
    os.makedirs(bkp, exist_ok=True)
    nome_novo = os.path.basename(SAIDA)
    for nome in os.listdir(pasta):
        if nome.startswith("AVALIACAO_MELHORIAS_BLOG_") and nome.endswith(".pdf") and nome != nome_novo:
            destino = os.path.join(bkp, nome)
            if not os.path.exists(destino):
                try:
                    os.replace(os.path.join(pasta, nome), destino)
                    print("movido para old_bkp:", nome)
                except PermissionError:
                    print("AVISO: não consegui mover (arquivo aberto em outro programa):", nome)


if __name__ == "__main__":
    main()
