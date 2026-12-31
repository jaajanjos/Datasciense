# -*- coding: utf-8 -*-
"""Publica o LOTE 1 (aprovado pelo dono em 30/12/2026: "Pode publicar").
Uso: python -X utf8 publicar_lote1.py            publica
     python -X utf8 publicar_lote1.py --voltar 12   volta um snippet (6 ou 12) ou página (3, 5, 14) ao que era"""
import os
import re
import shutil
import sys
import time
from datetime import datetime

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = r"D:\Projeto_Blog_Comprenolink"
WP = os.path.join(RAIZ, r"Gestao_Anuncios_Blog\1_PROGRAMAS\Blog_WordPress")
sys.path.insert(0, WP)
import gerenciar_blog as g

cfg = g.carregar_config()
SN = "/wp-json/code-snippets/v1/snippets/"
norm = lambda t: re.sub(r"\r+\n", "\n", t).strip()


def ler(*p):
    with open(os.path.join(AQUI, *p), encoding="utf-8", newline="") as f:
        return f.read()


def pagina(i):
    return g.requisitar(cfg, "GET", f"/wp-json/wp/v2/pages/{i}?context=edit")["content"]["raw"]


def por_pagina(i, t):
    g.requisitar(cfg, "POST", f"/wp-json/wp/v2/pages/{i}", {"content": t})
    ok = norm(pagina(i)) == norm(t)
    print(f"página {i}: gravada, igual ao enviado: {ok}")
    return ok


def por_snippet(i, t):
    g.requisitar(cfg, "POST", f"{SN}{i}", {"code": t})
    s = g.requisitar(cfg, "GET", f"{SN}{i}")
    ok = norm(s["code"]) == norm(t) and s["active"]
    print(f"snippet {i}: gravado, igual e ativo: {ok}", s.get("code_error"))
    return ok


def limpar_cache():
    s = g.requisitar(cfg, "GET", f"{SN}19")
    print("limpeza:", s["code"][:266].replace("\n", " "))
    g.requisitar(cfg, "POST", f"{SN}19", {"active": True})
    time.sleep(3)
    g.requisitar(cfg, "GET", "/wp-json/wp/v2/pages/14?_fields=id")
    g.requisitar(cfg, "POST", f"{SN}19", {"active": False})
    print("snippet 19 desligado de novo:", not g.requisitar(cfg, "GET", f"{SN}19")["active"])


if "--voltar" in sys.argv:
    i = int(sys.argv[sys.argv.index("--voltar") + 1])
    por_snippet(i, ler("antes", f"snip_{i}.txt")) if i in (6, 12) else por_pagina(i, ler("antes", f"pag_{i}.html"))
    limpar_cache()
    sys.exit()

# 1) nada pode ter mudado no ar desde a cópia
for i in (3, 5, 14):
    assert norm(pagina(i)) == norm(ler("antes", f"pag_{i}.html")), f"a página {i} mudou no ar depois da prévia: parar"
for i in (6, 12):
    assert norm(g.requisitar(cfg, "GET", f"{SN}{i}")["code"]) == norm(ler("antes", f"snip_{i}.txt")), f"snippet {i} mudou: parar"
print("blog igual à cópia: pode seguir")

# 2) publica
certo = [por_pagina(3, ler("novo", "pag_3.html").replace("DATA_DA_PUBLICACAO", "30/12/2026")),
         por_pagina(5, ler("novo", "pag_5.html")), por_pagina(14, ler("novo", "pag_14.html")),
         por_snippet(6, ler("novo", "snip_6.txt")), por_snippet(12, ler("novo", "snip_12.txt"))]
limpar_cache()

# 3) programas do computador, com cópia em old_bkp
carimbo = datetime.now().strftime("%d-%m-%Y-%Hh%M")
for nome, pasta in (("gerenciar_blog.py", WP), ("4b_viu_no_video.py", os.path.join(RAIZ, r"Relatorios_Diarios_Anuncios\atualiza_automatica_py_anuncios"))):
    os.makedirs(os.path.join(pasta, "old_bkp"), exist_ok=True)
    shutil.copy2(os.path.join(pasta, nome), os.path.join(pasta, "old_bkp", nome.replace(".py", f"_{carimbo}.py")))
    shutil.copyfile(os.path.join(AQUI, "novo", nome), os.path.join(pasta, nome))
    print("programa atualizado:", nome)
print("TUDO CERTO" if all(certo) else "ATENÇÃO: algo não ficou igual")
