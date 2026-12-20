# -*- coding: utf-8 -*-
"""
Bloco "Você viu nos nossos vídeos" no topo da página inicial (aprovado pelo dono em 07/12/2026).
Quem chega pelo link da bio acha na hora o produto do Reel.

Para atualizar: troque a lista RECENTES (do Reel mais novo para o mais antigo, até 6) e rode:
    python publicar_bloco_videos.py             -> só mostra o plano
    python publicar_bloco_videos.py --publicar  -> publica (salva cópia da página antes)
    python publicar_bloco_videos.py --remover   -> tira o bloco (salva cópia antes)
Depois, limpar o cache do site.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gerenciar_blog as gb  # noqa: E402
import publicar_categorias as pc  # noqa: E402

# (parte do nome do produto no guia, em minúsculas)
RECENTES = ["pisca led colorido natal", "webcam logitech c270", "forma de bolo e pudim tramontina",
            "kit 10 panos de prato", "pipoqueira elétrica mondial", "torneira gourmet flexível"]
# 18/12: no celular, cartão mais baixo para o botão aparecer na primeira tela
ESTILO_CELULAR = ('<style>@media(max-width:600px){.cnl-videos .cnl-hub-card img{height:150px!important;'
                  'width:100%!important;object-fit:contain!important}.cnl-videos .cnl-hub-card p{display:none!important}'
                  '.cnl-videos h2{font-size:18px!important}}</style>')
RE_BLOCO = re.compile(r'<!-- wp:html -->\n<div class="cnl-videos">.*?<!-- /wp:html -->\n*', re.S)
CAB = ('<h2 style="text-align:center;margin:0 0 4px">🎬 Você viu nos nossos vídeos</h2>'
       '<div style="width:72px;height:6px;border-radius:6px;background:#FFE600;margin:0 auto 12px"></div>')


def monta(itens):
    escolhidos = []
    for palavra in RECENTES:
        x = next((i for i in itens if palavra in i["nome"].lower()), None)
        if x:
            escolhidos.append(x)
            print("  ", x["n"], x["nome"])
        else:
            print("   AVISO: não achei no guia:", palavra)
    if not escolhidos:
        raise gb.Erro("nenhum produto encontrado; nada alterado")
    estilo = pc.ESTILO.replace("\n", "")
    return pc.bloco("html", '<div class="cnl-videos">' + estilo + ESTILO_CELULAR + CAB + '<div class="cnl-hub-grade">'
                    + "".join(pc.cartao(x, eager=k < 2) for k, x in enumerate(escolhidos)) + "</div></div>")


def main():
    cfg = gb.carregar_config()
    d = gb.requisitar(cfg, "GET", f"/wp-json/wp/v2/pages/{pc.PAGINA_INICIO}?context=edit")
    raw = d["content"]["raw"]
    sem = RE_BLOCO.sub("", raw)
    novo = sem if "--remover" in sys.argv else monta(gb.itens(gb.baixar_pagina(cfg).conteudo)) + "\n\n" + sem
    if "--publicar" not in sys.argv and "--remover" not in sys.argv:
        print("Nada foi publicado. Para publicar: --publicar")
        return 0
    print("   cópia:", pc.salva_backup("pagina14_inicio", raw))
    gb.requisitar(cfg, "POST", f"/wp-json/wp/v2/pages/{pc.PAGINA_INICIO}", {"content": novo})
    atual = gb.requisitar(cfg, "GET", f"/wp-json/wp/v2/pages/{pc.PAGINA_INICIO}?context=edit")["content"]["raw"]
    print("   blocos de vídeos na página:", len(RE_BLOCO.findall(atual)))
    return 0


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:  # noqa: BLE001
        pass
    sys.exit(main())
