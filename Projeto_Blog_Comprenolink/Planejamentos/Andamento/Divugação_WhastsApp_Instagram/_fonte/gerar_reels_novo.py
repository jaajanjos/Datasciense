# -*- coding: utf-8 -*-
"""Reels do NOVO BLOG (25/11/2026): estilo AZUL e amarelo desde 08/12 (o claro foi recusado), sem 'Comente X',
com a linha de confianca. Grava em REELS_NOVO_BLOG\\<subpasta>. Legenda termina SO com comprenolink.net (sem hashtag).
Uso:  python -X utf8 _fonte\\gerar_reels_novo.py 01_AMOSTRA 1          (subpasta, item do guia)
"""
import io
import os
import re
import sys
import tempfile
import urllib.request

from PIL import Image, ImageChops, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dados_divulgacao as dd  # noqa: E402
import gerar_reels as gr  # noqa: E402
from gerar_logo import ESCURO, AMARELO, fonte  # noqa: E402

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
    d.rectangle([0, 240, W, 258], fill=AMARELO)  # barra amarela no alto da capa (grade corta em y=240)
    return d


def recorta(im):
    """Tira a sobra branca da foto para o produto aparecer grande."""
    dif = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255))).convert("L")
    bb = dif.point(lambda v: 255 if v > 12 else 0).getbbox()
    if bb:
        im = im.crop(bb)
    k = min(720 / im.width, 720 / im.height)
    return im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS)


def cena1(x, im):
    # 08/12 (dono aprovou): layout azul e amarelo como os antigos; sem "Mercado Livre" e sem "Comente"
    img = Image.new("RGB", (W, H), ESCURO)
    d = topo(img)
    d.rounded_rectangle([140, 300, W - 140, 1100], radius=44, fill=CARTAO)
    f = recorta(im)
    img.paste(f, ((W - f.width) // 2, 340 + (720 - f.height) // 2))
    y = 1140
    selo = x["selo"].strip().upper()
    if selo:
        fs = fonte("arialbd.ttf", 40)
        while d.textlength(selo, font=fs) > W - 320 and fs.size > 28:
            fs = fonte("arialbd.ttf", fs.size - 2)
        w = d.textlength(selo, font=fs) + 80
        d.rounded_rectangle([(W - w) / 2, y, (W + w) / 2, y + 80], radius=40, fill=AMARELO)
        d.text((W / 2, y + 40), selo, font=fs, fill=ESCURO, anchor="mm")
        y += 105
    gr.texto_centro(d, y, x["nome"], fonte("arialbd.ttf", 60), CARTAO, larg=W - 240)
    d.text((W / 2, 1360), "Veja os detalhes em", font=fonte("arial.ttf", 44), fill=CARTAO, anchor="mm")
    d.text((W / 2, 1425), "comprenolink.net  •  link no perfil", font=fonte("arialbd.ttf", 46), fill=AMARELO, anchor="mm")
    return img


def cena2(x, im):
    img = Image.new("RGB", (W, H), ESCURO)
    d = topo(img)
    d.text((W / 2, 340), "Por que olhar", font=fonte("arialbd.ttf", 48), fill=AMARELO, anchor="mm")
    y = gr.texto_centro(d, 390, x["nome"], fonte("arialbd.ttf", 56), CARTAO, larg=W - 240) + 50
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
    img = Image.new("RGB", (W, H), ESCURO)
    d = topo(img)
    d.text((W / 2, 520), "Quer ver o produto?", font=fonte("arialbd.ttf", 72), fill=CARTAO, anchor="mm")
    d.text((W / 2, 720), "comprenolink.net", font=fonte("arialbd.ttf", 96), fill=AMARELO, anchor="mm")
    d.text((W / 2, 900), "O link está no nosso perfil", font=fonte("arialbd.ttf", 56), fill=CARTAO, anchor="mm")
    gr.texto_centro(d, 1130, LINHA_CONFIANCA, fonte("arial.ttf", 42), BORDA, larg=W - 260)
    # 23/12: aviso subiu e cresceu; o rodape do Instagram cobria a parte de baixo
    gr.texto_centro(d, 1360, "Link de afiliado: posso ganhar comissão, sem custo extra para você.",
                    fonte("arial.ttf", 38), BORDA, larg=W - 240)
    return img


def legenda(x):
    bens = "\n".join(f"✅ {b}" for b in x["beneficios"][:4])
    return (f"{x['nome']}\n\n{x['desc']}\n\n{bens}\n\n"
            f"👉 Link na bio para ver o produto.\n\n{dd.AVISO}\n\ncomprenolink.net")


TROCAS = (("perfeito para o café da manhã e a dieta", "prático para o café da manhã"),
          ("Ótimo para", "Bom para"), ("Ótima opção", "Boa opção"), ("ideal para", "bom para"),
          ("Super confortável", "Confortável"), ("Energia máxima", "Energia"), ("Ótimo na", "Bom na"))


# 22/12/2026: sem promessa de frete gratis e sem superlativo
TROCAS += (("Loja oficial Epson, com frete grátis e devolução grátis", "Vendido pela loja oficial Epson"), ("Ótimo rendimento", "Bom rendimento"),
           ("Ótimo caimento", "bom caimento"), ("ótimo caimento", "bom caimento"), ("Ideal para primeira TV", "Boa como primeira TV"))


SELO_FATO = {5: "3 Modos de Conexão", 10: "Som Posicional", 15: "5 Potes no Kit",
             21: "Balde Centrifugador", 23: "6 potes com colher", 39: "Giro de 360°"}


# 08/12: texto ja corrigido no lote de 07/12 (sem "resistente a choques")
FICHA_FIXA = {38: {
    "nome": "Cobertor Casal Soft Habitat Estampa Cerejas",
    "desc": "Aconchego para as noites frias: cobertor casal Habitat de tecido soft, macio e quentinho, com estampa delicada de cerejas que deixa a decoração mais charmosa.",
    "beneficios": ["Tamanho casal", "Tecido soft, macio e aconchegante", "Estampa delicada de cerejas", "Use na cama ou no sofá"]},
    202: {
    "beneficios": ["Revestimento antiaderente Starflon", "24 cm de diâmetro", "Capacidade de 2,6 litros", "Cone central, para bolo e pudim"]},
    172: {
    "desc": "HD externo portátil Seagate Expansion com 1 TB de capacidade e conexão USB 3.0, no formato de 2,5 polegadas, fácil de levar para guardar documentos, programas e fotos.",
    "beneficios": ["1 TB para guardar documentos, programas e fotos", "Conexão USB 3.0",
                   "Formato portátil de 2,5 polegadas", "Dissipador de calor integrado"]}}


# 22/12/2026: os numeros dos itens mudaram (206 -> 62); ajustes antigos por numero caiam no produto errado
SELO_FATO.clear(); SELO_FATO.update({5: "3 Modos de Conexão", 8: "60 Gomas", 12: "5 Potes no Kit", 13: "Sensor HERO 25K", 16: "Par de 5 kg", 17: "Balde de 13 L", 20: "90 bar de Pressão", 21: "Tampa com Alça", 39: "4 Compartimentos"})
FICHA_FIXA.clear()


def limpa(x):
    """Termos simples e seguros pela politica do blog (sem superlativo, sem promessa)."""
    def t(s):
        for a, b in TROCAS:
            s = s.replace(a, b)
        return s
    x = dict(x)
    x.update(FICHA_FIXA.get(x["n"], {}))
    # 27/11 (decisao do dono: caso obvio): selos comparativos/promessa trocados por fato curto da propria ficha
    x["selo"] = SELO_FATO.get(x["n"], x["selo"])
    for ini, curto in (("Smart TV TCL 55", "Smart TV TCL 55\" QLED 4K Google TV"), ("Garrafa Térmica 1000ml", "Garrafa Térmica 1000 ml Aço Inox")):
        if x["nome"].startswith(ini): x["nome"] = curto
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
