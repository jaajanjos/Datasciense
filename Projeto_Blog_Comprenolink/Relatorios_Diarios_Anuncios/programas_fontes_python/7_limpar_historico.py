# -*- coding: utf-8 -*-
"""
Limpa os arquivos acumulados em Relatorios_Diarios_Anuncios depois que o painel foi consolidado.

O que sai da pasta principal (REGRA DO DONO, 19/11/2026: nada vai para a Lixeira; os antigos são MOVIDOS para a pasta old_bkp
da própria pasta, sempre dentro do diretório do projeto):
  - Painel_conversao_performance_*.pdf ........ fica só o último gerado (dono, 10/12/2026)
  - _historico_relatorios\\relatorio_*.html .... fica só o último; um HTML só sai se as métricas
                                                 do dia dele já estão em historico_consolidado\\historico_quadros.csv
  - relatorio_*.html da pasta principal ......... saem quando já existe a cópia idêntica em _historico_relatorios
  - _backup_painel\\Painel_*.xlsx ............... ficam os últimos N
  - anuncios_status\\status_anuncios_*.csv ...... ficam os últimos N (o historico_status_anuncios.csv fica sempre)
  - Relatorios_Diarios_Anuncios\\dados_acessos ............ cópias brutas dos últimos N dias (cada uma já tem os 30 dias)
Nunca mexe em: a planilha, historico_quadros.csv, historico_vendas.csv, historico_status_anuncios.csv,
vendas_afiliados e conversao_e_performance_do_blog_*.pdf.

Quantos manter: aba Metas da planilha (linhas "Limpeza: ..."). Padrão 3 / 3 / 5 / 3.
Uso:  python 7_limpar_historico.py [pasta_relatorios] [--simular]
"""
import csv
import glob
import os
import re
import subprocess
import sys

RELAT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # Relatorios_Diarios_Anuncios
BASE = os.path.dirname(RELAT)  # D:/Projeto_Blog_Comprenolink
args = [a for a in sys.argv[1:] if not a.startswith("--")]
SIMULAR = "--simular" in sys.argv
PASTA = args[0] if args else RELAT
ARQ = os.path.join(PASTA, "Painel de  Controle de Acesso.xlsx")
PASTA_DADOS_BRUTOS = (os.environ.get("PAINEL_PASTA_BRUTOS")  # cópias do gerador de relatório
                      or os.path.join(RELAT, "dados_acessos"))
PADRAO = {"pdf": 3, "html": 3, "backup": 5, "status": 3, "dados": 3}
ROTULOS = {"pdf": "Limpeza: manter PDFs do painel", "html": "Limpeza: manter relatórios HTML",
           "backup": "Limpeza: manter backups da planilha", "status": "Limpeza: manter verificações de anúncios",
           "dados": "Limpeza: manter cópias brutas de acessos"}


def retencao():
    valores = dict(PADRAO)
    try:
        from openpyxl import load_workbook
        ws = load_workbook(ARQ, read_only=True)["Metas"]
        for r in ws.iter_rows(min_row=4, values_only=True):
            for chave, rot in ROTULOS.items():
                if r and r[0] and str(r[0]).startswith(rot) and isinstance(r[1], (int, float)) and r[1] >= 1:
                    valores[chave] = int(r[1])
    except Exception as e:  # planilha aberta/ausente: usa o padrão
        print("  (usando retenção padrão:", e, ")")
    return valores


def dia_hora(nome):
    m = re.search(r"(\d{4})-?(\d{2})-?(\d{2})_(\d{2})h?(\d{2})", os.path.basename(nome))
    return (f"{m.group(1)}-{m.group(2)}-{m.group(3)}", m.group(4) + m.group(5)) if m else (None, None)


def ultimos_dias(arquivos, n, um_por_dia):
    """Arquivos a manter: dos n dias mais recentes (1 por dia = o mais tarde do dia)."""
    por_dia = {}
    for a in arquivos:
        d, h = dia_hora(a)
        if d:
            por_dia.setdefault(d, []).append((h, a))
    manter = set()
    for d in sorted(por_dia)[-n:]:
        itens = sorted(por_dia[d])
        manter.update(a for _, a in (itens[-1:] if um_por_dia else itens))
    sem_data = {a for a in arquivos if not dia_hora(a)[0]}
    return manter | sem_data


def para_old_bkp(caminhos):
    """Move cada arquivo para old_bkp da MESMA pasta (dentro do projeto). Não apaga nada e não usa a Lixeira."""
    if not caminhos or SIMULAR:
        return
    for c in caminhos:
        if not os.path.exists(c):
            continue
        bkp = os.path.join(os.path.dirname(c), "old_bkp")
        os.makedirs(bkp, exist_ok=True)
        destino = os.path.join(bkp, os.path.basename(c))
        if os.path.exists(destino):  # já há uma cópia igual no old_bkp: acrescenta a hora para não perder nenhuma
            nome, ext = os.path.splitext(os.path.basename(c))
            destino = os.path.join(bkp, f"{nome}_dup{int(os.path.getmtime(c))}{ext}")
        try:
            os.replace(c, destino)
        except PermissionError:  # arquivo aberto em outro programa: fica onde está e sai na próxima limpeza
            print("  ! aberto em outro programa, fica na pasta por enquanto:", os.path.basename(c))


# REGRA DO DONO, 10/12/2026: de cada tipo de relatório fica SÓ O ÚLTIMO; os anteriores vão para old_bkp
PASTAS_UM_SO = [
    os.path.join(BASE, "0- Pendencias", "1_Pendencias", "graficos_diarios"),
    os.path.join(BASE, "0- Pendencias", "4_Relatorio_Ativ_Claude_no_Blog"),
    os.path.join(RELAT, "atualiza_automatica_py_anuncios"),
    os.path.join(RELAT, "docs_relatorio_diario_anuncio"),
]
DATA_NO_NOME = re.compile(r"[ _-]*(\d{4}-\d{2}-\d{2}|\d{2}[-_]\d{2}[-_](\d{4}|\d{2})(?!\d)).*$")


def relatorios_antigos():
    """PDFs com data no nome, agrupados pelo tipo (o nome sem a data): devolve todos menos o mais novo de cada tipo."""
    sair = []
    for pasta in PASTAS_UM_SO:
        tipos = {}
        for a in glob.glob(os.path.join(pasta, "*.pdf")):
            nome = os.path.basename(a)
            if DATA_NO_NOME.search(nome):
                tipos.setdefault(DATA_NO_NOME.sub("", nome).lower(), []).append(a)
        for arqs in tipos.values():
            sair += sorted(arqs, key=os.path.getmtime)[:-1]
    return sair


def main():
    if not os.path.exists(ARQ):
        print("Planilha não encontrada; nada foi limpo.")
        return 1
    n = retencao()
    sair = []

    # PDFs do painel
    pdfs = glob.glob(os.path.join(PASTA, "Painel_conversao_performance_*.pdf"))
    # REGRA DO DONO, 10/12/2026: na pasta fica SÓ O ÚLTIMO PDF gerado; os anteriores vão para old_bkp
    sair += sorted(pdfs, key=dia_hora)[:-1]

    # HTML: só sai se o dia já está consolidado
    consolidados = set()
    hist = os.path.join(PASTA, "historico_consolidado", "historico_quadros.csv")
    if os.path.exists(hist):
        consolidados = {r["dia"] for r in csv.DictReader(open(hist, encoding="utf-8-sig"), delimiter=";")}
    pasta_hist = os.path.join(PASTA, "_historico_relatorios")
    htmls = glob.glob(os.path.join(pasta_hist, "relatorio_acessos_anuncios_*.html"))
    sair += [a for a in sorted(htmls, key=dia_hora)[:-1] if dia_hora(a)[0] in consolidados]
    # pasta principal: o painel já leu e consolidou; a cópia do dia fica em _historico_relatorios
    dias_arquivados = {dia_hora(a)[0] for a in htmls}
    for a in glob.glob(os.path.join(PASTA, "relatorio_acessos_anuncios_*.html")):
        if dia_hora(a)[0] in consolidados and dia_hora(a)[0] in dias_arquivados:
            sair.append(a)

    # backups, verificações avulsas e cópias brutas do gerador de relatório
    for padrao, chave in ((os.path.join(PASTA, "_backup_painel", "Painel_*.xlsx"), "backup"),
                          (os.path.join(PASTA, "anuncios_status", "status_anuncios_*.csv"), "status")):
        arqs = sorted(glob.glob(padrao), key=lambda a: dia_hora(a))
        sair += arqs[:-n[chave]] if len(arqs) > n[chave] else []
    brutos = glob.glob(os.path.join(PASTA_DADOS_BRUTOS, "acessos_*.*")) + \
        glob.glob(os.path.join(PASTA_DADOS_BRUTOS, "compras_atribuidas_*.csv"))
    sair += [a for a in brutos if a not in ultimos_dias(brutos, n["dados"], False)]

    sair += relatorios_antigos()
    sair = sorted(set(sair))
    total = sum(os.path.getsize(a) for a in sair)
    print(f"Retenção: relatórios só o último de cada tipo · backups {n['backup']} · verificações "
          f"{n['status']} · cópias brutas {n['dados']} dia(s)")
    if not sair:
        print("Nada a limpar.")
        return 0
    for a in sair:
        print(("  [simulação] " if SIMULAR else "  → old_bkp: ") + os.path.relpath(a, PASTA))
    para_old_bkp(sair)
    print(f"{len(sair)} arquivo(s), {total / 1024 / 1024:.1f} MB {'seriam movidos para old_bkp' if SIMULAR else 'movidos para old_bkp (nada foi apagado)'}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
