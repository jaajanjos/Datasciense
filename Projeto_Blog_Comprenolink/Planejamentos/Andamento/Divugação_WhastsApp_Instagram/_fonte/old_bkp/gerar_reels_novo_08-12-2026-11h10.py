# -*- coding: utf-8 -*-
"""Reels do NOVO BLOG (25/11/2026): estilo LIMPO (fundo claro, cartao branco, botao amarelo), sem 'Comente X',
com a linha de confianca. Grava em REELS_NOVO_BLOG\\<subpasta>. Legenda termina SO com comprenolink.net (sem hashtag).
Uso:  python -X utf8 _fonte\\gerar_reels_novo.py 01_AMOSTRA 1          (subpasta, item do guia)
"""
import io
import os
import re
import sys
import tempfile
import urllib.request

from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dados_divulgacao as dd  # noqa: E402
import gerar_reels as gr  # noqa: E402
from gerar_logo import ESCURO, AMARELO, fonte, horizontal  # noqa: E402

W, H = gr.W, gr.H
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DESTINO = os.path.join(RAIZ, "REELS_NOVO_BLOG")
FUNDO, CARTAO, TEXTO, SUAVE, BORDA = (244, 245, 247), (255, 255, 255), (31, 41, 55), (107, 114, 128), (229, 231, 235)
LINHA_CONFIANCA = "Você compra direto no site oficial do Mercado Livre. O CompreNoLink só indica os produtos."


def foto(x):
    req = urllib.request.Request(x["imagem"], headers={"User-Agent": "Mozilla/5.0"})
    im = Image.open(io.BytesIO(urllib.request.urlopen(req, timeout=60).read())).convert("RGBA")
    fundo = Image.new("RGBA", im.size, (255, 255, 255, 255))
    return Image.alpha_composite(fundo, im).convert("RGB")


def topo(img):
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 190], fill=CARTAO)
    d.rectangle([0, 190, W, 204], fill=AMARELO)  # faixa amarela como no blog
    logo = horizontal(CARTAO, ESCURO, SUAVE).resize((560, 168), Image.LANCZOS)
    img.paste(logo, (60, 12))
    return d


def cena1(x, im):
    img = Image.new("RGB", (W, H), FUNDO)
    d = topo(img)
    d.rounded_rectangle([60, 240, W - 60, 1280], radius=40, fill=CARTAO, outline=BORDA, width=3)
    lado = 640
    f = im.copy()
    f.thumbnail((lado, lado), Image.LANCZOS)
    img.paste(f, ((W - f.width) // 2, 270 + (lado - f.height) // 2))
    y = gr.texto_centro(d, 940, x["nome"], fonte("arialbd.ttf", 64), TEXTO, larg=W - 220)
    if x["selo"].strip():  # 27/11: sem destaque na ficha = sem pilula (antes saia vazia)
        d.rounded_rectangle([W // 2 - 220, y + 20, W // 2 + 220, y + 90], radius=35, fill=(255, 244, 191))
        d.text((W // 2, y + 55), x["selo"], font=fonte("arialbd.ttf", 34), fill=TEXTO, anchor="mm")
    # 07/12 (dono): sem botao desenhado na 1a cena; no Reel o toque nao abre nada e frustra quem ve.
    # No lugar, convite em texto simples (sugestao do dono: "veja os detalhes"), dizendo onde.
    # o endereco aparece so para leitura (no Reel nao e clicavel)
    # cores da marca (dono: sem elas ficou apagado): faixa de ponta a ponta, reta, para nao parecer botao
    d.rectangle([0, 1305, W, 1590], fill=ESCURO)
    d.text((W / 2, 1365), "Veja os detalhes em", font=fonte("arial.ttf", 52), fill=CARTAO, anchor="mm")
    d.text((W / 2, 1450), "comprenolink.net", font=fonte("arialbd.ttf", 88), fill=AMARELO, anchor="mm")
    d.text((W / 2, 1535), "está no link do perfil, logo no começo", font=fonte("arial.ttf", 44), fill=CARTAO, anchor="mm")
    return img


def cena2(x, im):
    img = Image.new("RGB", (W, H), FUNDO)
    d = topo(img)
    d.text((W / 2, 330), "Por que olhar", font=fonte("arial.ttf", 48), fill=SUAVE, anchor="mm")
    y = gr.texto_centro(d, 380, x["nome"], fonte("arialbd.ttf", 62), TEXTO, larg=W - 200) + 50
    for b in x["beneficios"][:4]:
        d.rounded_rectangle([70, y, W - 70, y + 190], radius=34, fill=CARTAO, outline=BORDA, width=3)
        d.ellipse([110, y + 60, 180, y + 130], fill=AMARELO)
        d.text((145, y + 95), "✓", font=fonte("seguisym.ttf", 44), fill=ESCURO, anchor="mm")
        # 08/12: frase longa quebra em linhas (antes saia cortada na borda direita)
        tam = 46
        while True:
            fnt = fonte("arialbd.ttf", tam)
            linhas = [""]
            for palavra in b.split():
                teste = f"{linhas[-1]} {palavra}".strip()
                if d.textlength(teste, font=fnt) <= W - 330 or not linhas[-1]:
                    linhas[-1] = teste
                else:
                    linhas.append(palavra)
            if len(linhas) <= (1 if tam > 40 else 3) or tam <= 30:
                break
            tam -= 2
        passo = int(tam * 1.2)
        for i, linha in enumerate(linhas):
            d.text((215, y + 95 + (i - (len(linhas) - 1) / 2) * passo), linha, font=fnt, fill=TEXTO, anchor="lm")
        y += 220
    return img


def cena3():
    img = Image.new("RGB", (W, H), FUNDO)
    d = topo(img)
    # 07/12 (dono): sem formato de botao; cores da marca em faixa de ponta a ponta
    d.rectangle([0, 360, W, 960], fill=ESCURO)
    d.text((W / 2, 500), "Quer ver o produto?", font=fonte("arialbd.ttf", 76), fill=CARTAO, anchor="mm")
    d.text((W / 2, 670), "comprenolink.net", font=fonte("arialbd.ttf", 100), fill=AMARELO, anchor="mm")
    d.text((W / 2, 830), "O link está no nosso perfil", font=fonte("arialbd.ttf", 56), fill=CARTAO, anchor="mm")
    gr.texto_centro(d, 1080, LINHA_CONFIANCA, fonte("arial.ttf", 44), SUAVE, larg=W - 260)
    d.text((W / 2, 1780), "Link de afiliado: posso ganhar comissão, sem custo extra para você.",
           font=fonte("arial.ttf", 30), fill=SUAVE, anchor="mm")
    return img


def legenda(x):
    bens = "\n".join(f"✅ {b}" for b in x["beneficios"][:4])
    return (f"{x['nome']}\n\n{x['desc']}\n\n{bens}\n\n"
            f"👉 Link na bio para ver o produto.\n\n{dd.AVISO}\n\ncomprenolink.net")


TROCAS = (("perfeito para o café da manhã e a dieta", "prático para o café da manhã"),
          ("Ótimo para", "Bom para"), ("Ótima opção", "Boa opção"), ("ideal para", "bom para"))


SELO_FATO = {5: "3 Modos de Conexão", 10: "Som Posicional", 15: "5 Potes no Kit",
             21: "Balde Centrifugador", 39: "Giro de 360°"}


def limpa(x):
    """Termos simples e seguros pela politica do blog (sem superlativo, sem promessa)."""
    def t(s):
        for a, b in TROCAS:
            s = s.replace(a, b)
        return s
    x = dict(x)
    # 27/11 (decisao do dono: caso obvio): selos comparativos/promessa trocados por fato curto da propria ficha
    x["selo"] = SELO_FATO.get(x["n"], x["selo"])
    x["desc"] = t(x["desc"])
    x["beneficios"] = [t(b) for b in x["beneficios"]]
    return x


def gera(sub, n, prefixo=""):
    dados = dd.carrega_produtos()
    x = limpa(next(i for i in dados["itens"] if i["n"] == n))
    pasta = os.path.join(DESTINO, sub, f"{prefixo}item{n}_{dd.slug(x['nome'])[:24]}")
    os.makedirs(pasta, exist_ok=True)
    im = foto(x)
    c1 = cena1(x, im)
    # 08/12: miniatura do Instagram saia misturando as cenas 1 e 2 (troca aos 3,5 s);
    # com a 1a cena em 5 s, a troca so comeca aos 4,5 s
    gr.CENAS = (5.0, 4.0, 4.0)
    gr.video([c1, cena2(x, im), cena3()], os.path.join(pasta, "reels.mp4"))
    c1.save(os.path.join(pasta, "reels_capa.jpg"), quality=90)
    with open(os.path.join(pasta, "2_LEGENDA_REELS.txt"), "w", encoding="utf-8-sig", newline="\r\n") as f:
        f.write(f"REEL item {n} do guia: {x['nome']}\n" + "=" * 40 + "\n" + legenda(x) + "\n")
    return pasta


if __name__ == "__main__":
    print(gera(sys.argv[1], int(sys.argv[2])))
