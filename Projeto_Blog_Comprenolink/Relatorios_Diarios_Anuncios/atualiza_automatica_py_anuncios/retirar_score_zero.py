# -*- coding: utf-8 -*-
"""Ordem do dono (22/12/2026, "excluir tudo"): retira do guia, numa única publicação (com backup), os anúncios
com total ZERO no quadro Score_Anuncios. Uso: python retirar_score_zero.py [--aplicar]"""
import csv
import glob
import os
import sys

import openpyxl

import comum

c = comum.cfg()
sys.path.insert(0, os.path.dirname(c["gerenciar_blog"]))
import gerenciar_blog as gb  # noqa: E402

rel = c["pasta_relatorios"]
ws = openpyxl.load_workbook(os.path.join(rel, "Painel de  Controle de Acesso.xlsx"), read_only=True)["Score_Anuncios"]
zero = {r[1] for r in ws.iter_rows(min_row=5, values_only=True) if r[1] and r[-1] == 0}
status = sorted(glob.glob(os.path.join(rel, "anuncios_status", "status_anuncios_*.csv")))[-1]
ads = list(csv.DictReader(open(status, encoding="utf-8-sig"), delimiter=";"))
alvos = {a["link_afiliado"]: a for a in ads if int(a["item"]) in zero}

cfg_wp = gb.carregar_config()
p = gb.baixar_pagina(cfg_wp)
achados = [i for i in gb.itens(p.conteudo) if i["link"] in alvos]
antes = len(gb.itens(p.conteudo))
print(f"guia {antes} | zero no quadro {len(zero)} | encontrados no guia {len(achados)}")
novo = p.conteudo
for i in sorted(achados, key=lambda x: -x["n"]):
    novo, _ = gb.remover_item(novo, i["n"])
novo, titulo = gb.normalizar(novo, p.titulo)
problemas = gb.verificar(novo)
print(f"ficam {len(gb.itens(novo))} | problemas: {problemas}")
if "--aplicar" in sys.argv:
    if problemas:
        sys.exit("PARADO: o guia ficaria inconsistente.")
    print("backup:", gb.salvar_backup(p, "antes_score_zero"))
    gb.publicar(cfg_wp, p, novo, titulo)
    ficou = {i["link"] for i in gb.itens(gb.baixar_pagina(cfg_wp).conteudo)}
    sobrou = [i for i in achados if i["link"] in ficou]
    print(f"publicado; no guia agora {len(ficou)}; não saíram: {len(sobrou)}")
    with open(os.path.join(comum.AQUI, "retirados_score_zero.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["item", "nome", "titulo_ml", "link"])
        for i in sorted(achados, key=lambda x: x["n"]):
            a = alvos[i["link"]]
            w.writerow([i["n"], a["nome_no_blog"].split(" · ")[0], a.get("titulo_ml", ""), i["link"]])
