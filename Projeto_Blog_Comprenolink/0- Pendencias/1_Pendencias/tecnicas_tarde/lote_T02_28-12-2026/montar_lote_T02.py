# -*- coding: utf-8 -*-
"""T02 (28/12/2026): 3 paginas de comparacao + previas + Stories. NAO publica.
  python montar_lote_T02.py --stories     monta paginas, previas e Stories
  python montar_lote_T02.py --rascunho    cria/atualiza RASCUNHO no WordPress"""
import sys, os, re, html

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, r"D:\Projeto_Blog_Comprenolink\Gestao_Anuncios_Blog\1_PROGRAMAS\Blog_WordPress")
import gerenciar_blog as g

cfg = g.carregar_config()
guia = g.baixar_pagina(cfg)
IT = {}
for x in g.itens(guia.conteudo):
    d = x if isinstance(x, dict) else g.ler_item(x)
    IT[d["n"]] = d

e = lambda t: html.escape(t, quote=True)
SITE = "https://comprenolink.net"
GUIA = SITE + "/melhores-produtos-mercado-livre-2026/"
REL = 'target="_blank" rel="sponsored nofollow noopener"'


def P(t):
    return f"<!-- wp:paragraph -->\n<p>{t}</p>\n<!-- /wp:paragraph -->"


def H(t, n=2):
    return f'<!-- wp:heading {{"level":{n}}} -->\n<h{n} class="wp-block-heading">{t}</h{n}>\n<!-- /wp:heading -->'


def U(xs):
    return ('<!-- wp:list -->\n<ul class="wp-block-list">'
            + "\n".join(f"<!-- wp:list-item -->\n<li>{x}</li>\n<!-- /wp:list-item -->" for x in xs)
            + "</ul>\n<!-- /wp:list -->")


def comparar(itens, primeira_tela=True):
    """Foto na comparacao: um bloco por produto (lado a lado no computador, um embaixo do outro no celular)."""
    blocos = []
    for i, (n, nome, linhas) in enumerate(itens):
        d = IT[n]
        w, h, _ = g.dimensoes_imagem(d["imagem"])
        carga = 'loading="eager"' if (i == 0 and primeira_tela) else 'loading="lazy"'
        dados = "".join(
            f'<p style="margin:6px 0;text-align:left;font-size:15px"><span style="color:#6B7280">{a}:</span> <strong>{b}</strong></p>'
            for a, b in linhas)
        blocos.append(
            f'<div style="flex:1 1 220px;min-width:0;border:1px solid #E5E7EB;border-radius:14px;padding:14px;background:#fff;text-align:center;display:flex;flex-direction:column">'
            f'<a href="{e(d["link"])}" {REL}><img decoding="async" {carga} src="{e(d["imagem"])}" alt="{e(d["nome"])}" width="{w}" height="{h}" style="max-width:100%;width:auto;height:160px;object-fit:contain"></a>'
            f'<p style="font-weight:700;margin:10px 0">{nome}</p>{dados}'
            f'<p style="margin:auto 0 0;padding-top:10px"><a href="{e(d["link"])}" {REL} style="display:block;background:#0B5FA5;color:#fff!important;border-radius:10px;padding:12px 10px;font-weight:700;text-decoration:none!important">Ver preço e frete no Mercado Livre</a></p></div>')
    return ('<!-- wp:html -->\n<div style="display:flex;flex-wrap:wrap;gap:14px;margin:16px 0">'
            + "".join(blocos) + "</div>\n<!-- /wp:html -->")


AVISO = P("<strong>Publicidade:</strong> esta página tem links de afiliado. Se você comprar por eles, o comprenolink.net pode receber uma comissão, sem custo extra para você.")


def faq(qs):
    return "\n\n".join([H("Perguntas frequentes")] + [H(q, 3) + "\n\n" + P(a) for q, a in qs])


def fim(cat, slug, n):
    return "\n\n".join([
        H("O preço está na página?", 3),
        P("Não. Preço, frete e estoque mudam com frequência; confira na página do produto antes de comprar."),
        P(f'Veja também: categoria <a href="{SITE}/{slug}/">{cat}</a> e o <a href="{GUIA}#item-{n}">guia completo de produtos</a>.'),
        P("<em>Publicidade • Contém links de afiliado: posso receber comissão sem custo extra para você.</em>")])


PAG = []

PAG.append(dict(
    slug="furadeira-ou-parafusadeira",
    titulo="Furadeira ou Parafusadeira: Qual Escolher",
    meta="Furadeira ou parafusadeira? Veja qual serve para parede, madeira e montagem de móveis e compare três modelos com foto.",
    story=("Furadeira ou parafusadeira?", "Depende do que você vai fazer", 62, 65, "Parafusadeira", "Com impacto"),
    corpo=[
        AVISO,
        P("<strong>Resposta rápida:</strong> para montar móveis e apertar parafusos, a parafusadeira basta. Para furar parede de tijolo ou concreto, escolha um modelo com impacto. Um modelo a bateria com impacto faz as duas coisas."),
        H("Comparativo rápido"),
        comparar([
            (62, "Parafusadeira Bosch GSR 1000 12 V", [("Energia", "bateria 12 V"), ("Impacto", "não"), ("Kit", "103 peças e maleta"), ("Uso", "montagem e madeira")]),
            (65, "Furadeira Bosch GSB 183-LI 18 V", [("Energia", "bateria 18 V"), ("Impacto", "sim, e parafusa"), ("Kit", "300 peças e maleta"), ("Uso", "parede e montagem")]),
            (67, "Furadeira de impacto 750 W", [("Energia", "tomada, 750 W"), ("Impacto", "sim"), ("Kit", "300 peças"), ("Uso", "furar parede")]),
        ]),
        H("Como decidir"),
        U(["<strong>Pense na parede:</strong> em tijolo e concreto, a função de impacto faz diferença. Em madeira e móveis, não precisa.",
           "<strong>Com fio ou a bateria:</strong> a bateria dá liberdade para se mover; a de tomada não depende de recarga.",
           "<strong>Parafusar muito:</strong> os modelos a bateria são mais leves de manejar para apertar vários parafusos.",
           "<strong>Antes de furar:</strong> confira se não há cano ou fio atrás da parede e use óculos de proteção."]),
        H("Qual escolher?"),
        U(["<strong>Montar móveis e pequenos reparos:</strong> parafusadeira de 12 V.",
           "<strong>Uma ferramenta só para a casa toda:</strong> modelo de 18 V com impacto.",
           "<strong>Furar parede de vez em quando, perto da tomada:</strong> furadeira de impacto de 750 W."]),
        faq([("Parafusadeira fura parede?", "Sem a função de impacto, ela sofre em tijolo e não é indicada para concreto. Em madeira, fura bem."),
             ("Furadeira de impacto serve para parafusar?", "Só se o modelo tiver controle para isso. O GSB 183-LI é anunciado como furadeira e parafusadeira; no modelo de 750 W, confira no anúncio."),
             ("O que vem no kit?", "Varia em cada anúncio. Confira a lista de peças antes de comprar.")]),
        fim("Ferramentas &amp; Utilidades", "ferramentas-e-utilidades", 62)]))

PAG.append(dict(
    slug="power-bank-anker-ou-baseus",
    titulo="Power Bank Anker ou Baseus: Como Escolher",
    meta="Power bank Anker ou Baseus de 20.000 mAh? Compare potência, cabo e número de aparelhos e veja os dois com foto.",
    story=("Anker ou Baseus?", "Como escolher o seu power bank", 3, 2, "Anker", "Baseus"),
    corpo=[
        AVISO,
        P("<strong>Resposta rápida:</strong> os dois têm 20.000 mAh. O Anker entrega mais potência, até 87 W no total, e serve a quem também quer carregar um notebook compatível. Para celular, fone e relógio, o Baseus de 22,5 W atende."),
        H("Comparativo rápido"),
        comparar([
            (3, "Anker 20.000 mAh 87 W", [("Capacidade", "20.000 mAh"), ("Potência", "até 87 W no total"), ("Cabo", "USB-C embutido"), ("Destaque", "carga bidirecional rápida")]),
            (2, "Baseus 20.000 mAh", [("Capacidade", "20.000 mAh"), ("Potência", "22,5 W"), ("Cabo", "USB-C integrado"), ("Destaque", "visor e até 3 aparelhos")]),
        ]),
        H("Como decidir"),
        U(["<strong>O que vai carregar:</strong> só celular e acessórios não pedem muita potência. Notebook pede USB-C com potência alta e aparelho compatível.",
           "<strong>Potência total não é por porta:</strong> ela se divide quando há mais de um aparelho ligado. Confira no anúncio quanto cada saída entrega.",
           "<strong>Peso:</strong> 20.000 mAh pesa mais que modelos de 10.000 mAh. Veja se vai na mochila ou no bolso.",
           "<strong>Viagem de avião:</strong> power bank vai na bagagem de mão, não na despachada. Confirme a regra com a companhia."]),
        H("Qual escolher?"),
        U(["<strong>Celular e notebook USB-C:</strong> Anker.",
           "<strong>Celular, fone e relógio:</strong> Baseus."]),
        faq([("Quantas cargas 20.000 mAh dão?", "Depende da bateria do celular e das perdas na carga. Em geral, são algumas cargas completas, menos do que a conta direta sugere."),
             ("Carrega notebook?", "Só notebooks que carregam por USB-C e aceitam a potência fornecida. Confira o manual do seu."),
             ("Demora para recarregar o power bank?", "Depende do carregador usado. Um carregador rápido compatível reduz o tempo.")]),
        fim("Tecnologia &amp; Informática", "tecnologia-e-informatica", 3)]))

PAG.append(dict(
    slug="creatina-creapure-ou-monohidratada",
    titulo="Creatina Creapure ou Monohidratada Comum: Qual a Diferença",
    meta="Creapure é uma creatina monohidratada com origem identificada. Veja a diferença para a comum e compare dois produtos com foto.",
    story=("Creapure ou comum?", "Entenda a diferença antes de comprar", 74, 73, "Creapure", "Monohidratada"),
    corpo=[
        AVISO,
        P("<strong>Resposta rápida:</strong> as duas são creatina monohidratada. Creapure é o nome de uma matéria-prima feita na Alemanha, com origem identificada no rótulo. A escolha costuma ser entre essa identificação e a quantidade no pacote."),
        H("Comparativo rápido"),
        comparar([
            (74, "Creatina Creapure 3VS 300 g", [("Tipo", "monohidratada"), ("Matéria-prima", "Creapure"), ("Quantidade", "300 g"), ("Sabor", "sem sabor")]),
            (73, "Creatina Dark Lab 1 kg", [("Tipo", "monohidratada"), ("Matéria-prima", "sem selo Creapure"), ("Quantidade", "1 kg"), ("Sabor", "sem sabor")]),
        ]),
        H("Como decidir"),
        U(["<strong>Leia o rótulo:</strong> quando a matéria-prima é Creapure, o selo aparece na embalagem.",
           "<strong>Compare pela dose:</strong> divida o preço do pacote pela quantidade de doses indicada no rótulo, não pelo tamanho do pote.",
           "<strong>Confira o fabricante:</strong> veja se o anúncio é de loja oficial e se a embalagem vem lacrada.",
           "<strong>Saúde:</strong> quem tem doença nos rins, está grávida, amamenta, tem menos de 18 anos ou usa remédio contínuo deve falar antes com médico ou nutricionista."]),
        H("Qual escolher?"),
        U(["<strong>Faz questão da matéria-prima identificada:</strong> Creapure.",
           "<strong>Prefere pacote grande:</strong> monohidratada de 1 kg."]),
        faq([("Creapure é outro tipo de creatina?", "Não. É creatina monohidratada; o nome identifica quem fabrica a matéria-prima."),
             ("As duas têm sabor?", "Os dois produtos comparados aqui são sem sabor."),
             ("Quanto tomar?", "Siga a dose do rótulo ou a orientação do seu nutricionista.")]),
        fim("Esporte &amp; Fitness", "esporte-e-fitness", 74)]))

PROIB = re.compile(r"R\$|mais vendid|\bmelhor(?!a )|(?<!mercado)\bl[ií]der|garantid|oferta", re.I)
ESTILO = ('body{font-family:Arial;max-width:760px;margin:20px auto;padding:0 14px;line-height:1.55;color:#1F2A44}')

ok = True
for p in PAG:
    p["conteudo"] = "\n\n".join(p["corpo"])
    t = html.unescape(re.sub(r"<[^>]+>", " ", p["conteudo"])) + " " + p["titulo"] + " " + p["meta"]
    m = PROIB.findall(t)
    ok &= not m
    print(p["slug"], "| palavras", len(t.split()), "| titulo", len(p["titulo"]), "| descricao", len(p["meta"]), "| proibidas", m)
if not ok:
    sys.exit("PALAVRA PROIBIDA: nada foi gravado")
for p in PAG:
    open(os.path.join(AQUI, p["slug"] + "_conteudo.html"), "w", encoding="utf-8").write(p["conteudo"])
    open(os.path.join(AQUI, "PREVIA_" + p["slug"] + ".html"), "w", encoding="utf-8").write(
        '<!doctype html><html lang="pt-BR"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>'
        + p["titulo"] + "</title><style>" + ESTILO + "</style>"
        '<p style="background:#FFF3B0;padding:8px">PRÉVIA: ainda não publicada. <a href="ABRIR_PREVIA_T02.html">Voltar ao lote</a></p><h1>'
        + p["titulo"] + "</h1>" + p["conteudo"])

if "--stories" in sys.argv:
    F = r"D:\Projeto_Blog_Comprenolink\Planejamentos\Andamento\Divugação_WhastsApp_Instagram\_fonte"
    sys.path.insert(0, F)
    os.chdir(F)
    sys.dont_write_bytecode = True
    from PIL import Image, ImageDraw
    import gerar_reels_novo as r
    for p in PAG:
        a, b, n1, n2, l1, l2 = p["story"]
        img = Image.new("RGB", (r.W, r.H), r.ESCURO)
        d = r.topo(img)
        tam = 88
        while d.textlength(a, font=r.fonte("arialbd.ttf", tam)) > r.W - 100:
            tam -= 4
        r.gr.texto_centro(d, 320, a, r.fonte("arialbd.ttf", tam), r.AMARELO, larg=r.W - 80)
        r.gr.texto_centro(d, 470, b, r.fonte("arial.ttf", 50), r.CARTAO, larg=r.W - 200)
        for k, (n, lab) in enumerate(((n1, l1), (n2, l2))):
            x0 = 60 + k * 490
            d.rounded_rectangle([x0, 640, x0 + 470, 1240], radius=36, fill=r.CARTAO)
            f = r.recorta(r.foto(IT[n]))
            f.thumbnail((410, 440))
            img.paste(f, (x0 + (470 - f.width) // 2, 665 + (440 - f.height) // 2))
            d.text((x0 + 235, 1180), lab, font=r.fonte("arialbd.ttf", 44), fill=r.TEXTO, anchor="mm")
        d.text((r.W / 2, 1370), "Compare antes de escolher", font=r.fonte("arialbd.ttf", 56), fill=r.CARTAO, anchor="mm")
        d.text((r.W / 2, 1480), "comprenolink.net  •  link no perfil", font=r.fonte("arialbd.ttf", 48), fill=r.AMARELO, anchor="mm")
        d.text((r.W / 2, 1600), "Link de afiliado: posso ganhar comissão,", font=r.fonte("arial.ttf", 34), fill=r.BORDA, anchor="mm")
        d.text((r.W / 2, 1645), "sem custo extra para você.", font=r.fonte("arial.ttf", 34), fill=r.BORDA, anchor="mm")
        img.save(os.path.join(AQUI, "STORY_" + p["slug"] + ".jpg"), quality=92)
    lin = "".join(
        f'<h2>{p["titulo"]}</h2><p><a href="PREVIA_{p["slug"]}.html">Abrir a página</a></p><img src="STORY_{p["slug"]}.jpg" width="240" alt="Story">'
        for p in PAG)
    open(os.path.join(AQUI, "ABRIR_PREVIA_T02.html"), "w", encoding="utf-8").write(
        '<!doctype html><html lang="pt-BR"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Prévia T02</title>'
        f'<style>{ESTILO}</style><h1>T02: 3 páginas + 3 Stories</h1><p>Nada disto está publicado. Falta o seu "pode".</p>' + lin)
    open(os.path.join(AQUI, "LEGENDAS_STORIES.txt"), "w", encoding="utf-8").write(
        "\n\n".join(f'{p["story"][0]} {p["story"][1]}.\nLink de afiliado.\ncomprenolink.net' for p in PAG))

if "--rascunho" in sys.argv:
    for p in PAG:
        ach = g.requisitar(cfg, "GET", f"/wp-json/wp/v2/pages?slug={p['slug']}&status=publish,draft&context=edit")
        if ach and ach[0]["status"] != "draft":
            sys.exit("ja publicada: " + p["slug"])
        r_ = g.requisitar(cfg, "POST", "/wp-json/wp/v2/pages" + (f"/{ach[0]['id']}" if ach else ""),
                          {"title": p["titulo"], "slug": p["slug"], "content": p["conteudo"], "status": "draft",
                           "comment_status": "closed", "aioseo_meta_data": {"description": p["meta"]}})
        v = g.requisitar(cfg, "GET", f"/wp-json/wp/v2/pages/{r_['id']}?context=edit")
        print("rascunho", v["id"], v["status"], v["slug"], "| conteudo igual:", v["content"]["raw"].strip() == p["conteudo"].strip(),
              "| descricao:", bool((v.get("aioseo_meta_data") or {}).get("description")))
