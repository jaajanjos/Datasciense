# -*- coding: utf-8 -*-
"""Gera os Reels (azul e amarelo, modelo aprovado) dos 108 rascunhos, so nesta pasta. Uso: python -X utf8 gerar_videos_108.py [n ...]"""
import json, os, pathlib, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(AQUI), "_fonte"))
sys.dont_write_bytecode = True
import gerar_reels_novo as g  # noqa: E402

itens = json.load(open(os.path.join(AQUI, "anuncios_108_rascunho.json"), encoding="utf-8"))
quais = {int(a) for a in sys.argv[1:]}
erros = []
for x in itens:
    n = x["n_lista"]
    pasta = os.path.join(AQUI, "videos", f"{n:03d}_{g.dd.slug(x['nome'])[:30]}")
    if (quais and n not in quais) or os.path.exists(os.path.join(pasta, "2_LEGENDA_REELS.txt")):
        continue
    try:
        os.makedirs(pasta, exist_ok=True)
        limpa = x.get("imagem_limpa")  # foto trocada (sem selo de vendedor); vale tambem para o blog
        im = g.foto({**x, "imagem": pathlib.Path(AQUI, limpa).as_uri()} if limpa else x)
        c1 = g.cena1(x, im)
        g.gr.CENAS = (5.0, 4.0, 4.0)
        g.gr.video([c1, g.cena2(x, im), g.cena3()], os.path.join(pasta, "reels.mp4"))
        c1.save(os.path.join(pasta, "reels_capa.jpg"), quality=90)
        leg = (f"{x['nome']}\n\n{x['desc']}\n\n" + "".join(f"✅ {b}\n" for b in x["beneficios"]) +
               f"\n👉 Link na bio para ver o produto.\n\n{g.dd.AVISO}\n\ncomprenolink.net\n")
        with open(os.path.join(pasta, "2_LEGENDA_REELS.txt"), "w", encoding="utf-8-sig", newline="\r\n") as f:
            f.write(leg)
        print(n, "ok", flush=True)
    except Exception as e:
        erros.append((n, str(e)[:200]))
        print(n, "ERRO", e, flush=True)
print("FIM. erros:", erros)
