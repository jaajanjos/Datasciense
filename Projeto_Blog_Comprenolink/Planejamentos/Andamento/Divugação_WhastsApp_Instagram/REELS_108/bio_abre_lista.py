# -*- coding: utf-8 -*-
"""Quem chega pelo link da bio vai direto para /viu-no-video/.
Versao reforcada (Instagram/Facebook) ja aplicada em 23/12; copia da pagina em old_bkp.
Mexe so no bloco "cnl-viu-home" da pagina inicial (14). Uso: python -X utf8 bio_abre_lista.py
"""
import os, sys, time

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, r"D:\Projeto_Blog_Comprenolink\Gestao_Anuncios_Blog\1_PROGRAMAS\Blog_WordPress")
import gerenciar_blog as gb

SCRIPT = ("<script>/*cnl-bio*/if(/[?&]utm_medium=bio(&|$)/.test(location.search))"
          "{location.replace('/viu-no-video/'+location.search);}</script>")

cfg = gb.carregar_config()
pag = gb.requisitar(cfg, "GET", "/wp-json/wp/v2/pages/14?context=edit&_fields=content")
txt = pag["content"]["raw"]
if "/*cnl-bio*/" in txt:
    sys.exit("ja esta na pagina")
marca = '<div class="cnl-viu-home"'
assert txt.count(marca) == 1
os.makedirs(os.path.join(AQUI, "old_bkp"), exist_ok=True)
bkp = os.path.join(AQUI, "old_bkp", "pagina14_inicio_%s.html" % time.strftime("%d-%m-%Y-%Hh%M"))
open(bkp, "w", encoding="utf-8", newline="").write(txt)
gb.requisitar(cfg, "POST", "/wp-json/wp/v2/pages/14", {"content": txt.replace(marca, SCRIPT + marca)})
print("ok, copia em", bkp)
