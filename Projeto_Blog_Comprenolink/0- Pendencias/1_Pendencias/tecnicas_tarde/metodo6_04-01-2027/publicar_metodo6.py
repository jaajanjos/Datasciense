# -*- coding: utf-8 -*-
"""Publica a 1a parte do método de venda (dono: "Pode publicar", 30/12/2026, para seg 04/01/2027 11h).
  python -X utf8 publicar_metodo6.py             simula: confere tudo e NÃO grava nada no blog
  python -X utf8 publicar_metodo6.py --publicar  publica (só a partir de 04/01/2027 11h)
  python -X utf8 publicar_metodo6.py --voltar    volta Início e guia à cópia e põe a página nova em rascunho
O que muda: (1) destaque do Início com 6 produtos; (2) página da mochila; (3) correção da creatina Dark Lab no guia."""
import glob
import html
import json
import os
import re
import shutil
import sys
import time
import urllib.request
from datetime import datetime

sys.dont_write_bytecode = True
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = r"D:\Projeto_Blog_Comprenolink"
sys.path.insert(0, os.path.join(RAIZ, r"Gestao_Anuncios_Blog\1_PROGRAMAS\Blog_WordPress"))
import gerenciar_blog as g

S, COPIA = "https://comprenolink.net", os.path.join(AQUI, "antes_da_publicacao.json")
SLUG = "mochila-expansivel-notebook-17-polegadas"
TITULO = "Mochila expansível: cabe notebook de 17 polegadas?"
META = "Medidas, litros, ponto fraco e o que conferir antes de comprar a mochila expansível para notebook de até 17,3 polegadas."
ORDEM = [92, 94, 91, 90, 73, 89]  # mochila, garrafa, estojo, protetor, creatina, escova
c = g.carregar_config()
R = lambda m, u, b=None: g.requisitar(c, m, u, b)
pag = lambda i: R("GET", f"/wp-json/wp/v2/pages/{i}?context=edit")
norm = lambda t: re.sub(r"\r+\n", "\n", t).strip()
E = html.escape


def tr(s, a, b):
    assert s.count(a) == 1, (a[:80], s.count(a))
    return s.replace(a, b)


def limpar():
    sn = R("GET", "/wp-json/code-snippets/v1/snippets/19")
    b = {k: sn[k] for k in ("name", "code", "scope")}
    R("PUT", "/wp-json/code-snippets/v1/snippets/19", {**b, "active": True})
    try:
        print("cache", urllib.request.urlopen(urllib.request.Request(f"{S}/?cnl_limpa=1&v={int(time.time())}", headers={"User-Agent": "Mozilla/5.0"}), timeout=60).status)
    finally:
        print("trecho 19 ativo (tem de ser False):", R("PUT", "/wp-json/code-snippets/v1/snippets/19", {**b, "active": False}).get("active"))


def baixar(u):
    u += "?utm_source=teste&utm_medium=teste&utm_campaign=teste_rastreio_metodo6&v=%d" % time.time()
    return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=60).read().decode("utf-8", "replace")


if "--voltar" in sys.argv:
    v = json.load(open(COPIA, encoding="utf-8"))
    for i in ("14", "5"):
        R("POST", f"/wp-json/wp/v2/pages/{i}", {"content": v[i]})
        print("página", i, "voltou:", norm(pag(i)["content"]["raw"]) == norm(v[i]))
    for p in R("GET", f"/wp-json/wp/v2/pages?slug={SLUG}&status=any&context=edit"):
        print("página nova:", R("POST", f"/wp-json/wp/v2/pages/{p['id']}", {"status": "draft"})["status"])
    limpar()
    sys.exit()

publicar = "--publicar" in sys.argv
if publicar and datetime.now() < datetime(2027, 1, 4, 11, 0):
    sys.exit("TRAVA: aprovado para 04/01/2027 às 11h. Nada foi gravado.")
assert not R("GET", f"/wp-json/wp/v2/pages?slug={SLUG}&status=any&context=edit"), "a página nova já existe: parar"
home, guia = pag(14)["content"]["raw"], pag(5)["content"]["raw"]
itens = {i["n"]: i for i in g.itens(g.baixar_pagina(c).conteudo)}

# 1) destaque do Início
nomes = {92: "Mochila grande", 94: "Garrafa", 91: "Estojo", 90: "Protetor", 73: "Creatina Dark", 89: "Escova Philco"}
rasc = json.load(open(glob.glob(os.path.join(RAIZ, "Planejamentos", "Andamento", "*", "REELS_108", "anuncios_108_rascunho.json"))[0], encoding="utf-8"))
cat = {a["link"]: a["categoria"] for a in rasc}
cards = ""
for n in ORDEM:
    i = itens[n]
    assert i["nome"].startswith(nomes[n]) and i["link"].startswith("https://meli.la/") and i["imagem"], (n, i["nome"])
    nome = E(html.unescape(i["nome"]))
    cards += (f'<a class="c d" href="{E(i["link"])}" target="_blank" rel="sponsored nofollow noopener" data-n="{nome}" data-c="{E(cat[i["link"]])}">'
              f'<span class="f"><img loading="lazy" src="{E(i["imagem"])}" alt="{nome}" width="300" height="300"></span>'
              f'<span class="n">{nome}</span><span class="b">Ver no Mercado Livre</span></a>')
h2 = tr(home, 'id="destaques">12 produtos para começar</h2>', 'id="destaques">6 produtos para começar</h2>')
h2, k = re.subn(r'(<div class="cnl-12"><div class="g">)(?:<a class="c d".*?</a>)+(</div></div>)', lambda m: m[1] + cards + m[2], h2, flags=re.S)
assert k == 1 and len(re.findall(r'<a class="c d"', h2)) == 6
LINHA = f'\n<!-- wp:list-item -->\n<li><a href="{S}/{SLUG}/">{TITULO}</a></li>\n<!-- /wp:list-item -->'
h2, k = re.subn(r'(<li><a href="[^"]*/como-escolher-mochila-escolar/">[^<]*</a></li>\s*<!-- /wp:list-item -->)', lambda m: m[1] + LINHA, h2)
assert k == 1, ("lista Como escolher", k)

# 2) guia: só o item da Dark Lab (a outra creatina não muda)
a = guia.index(f'<a href="{itens[73]["link"]}" class="hostinger-affiliate-block-single-type__product-buy-button"')
VELHO, NOVO = "<li>Sem glúten e lactose</li>", "<li>Sem glúten; pode conter leite</li>"
b = guia.index(VELHO, a)
assert "product-buy-button" not in guia[a + 200:b], "a frase achada é de outro produto"
g2 = guia[:b] + NOVO + guia[b + len(VELHO):]

# 3) página da mochila, com o texto da prévia aprovada
m = itens[92]
prev = open(os.path.join(AQUI, "PREVIA_6_PRODUTOS.html"), encoding="utf-8").read()
art = re.search(r'<section id="p1">.*?<article>(.*?)</article>', prev, re.S)[1]
par = re.findall(r"<p(?: class=\"af\")?>(.*?)</p>", art, re.S)
assert len(par) == 7 and TITULO in html.unescape(art)
P = lambda t: f"<!-- wp:paragraph -->\n<p>{t}</p>\n<!-- /wp:paragraph -->\n\n"
nova = P(par[0]) + ('<!-- wp:html -->\n<img decoding="async" src="%s" alt="%s" width="300" height="240" style="display:block;margin:0 auto 10px;max-width:100%%;width:auto;height:240px;object-fit:contain">\n<!-- /wp:html -->\n\n'
                    % (E(m["imagem"]), E(m["nome"]))) + "".join(P(x) for x in par[1:])
nova += ('<!-- wp:html -->\n<a href="%s" target="_blank" rel="sponsored nofollow noopener" style="display:block;background:#0B5FA5;color:#fff!important;border-radius:10px;padding:13px 10px;font-weight:700;text-align:center;text-decoration:none!important">Ver preço e frete no Mercado Livre</a>\n<!-- /wp:html -->\n\n' % E(m["link"]))
nova += P(f'Veja também: <a href="{S}/como-escolher-mochila-escolar/">como escolher mochila escolar</a> e a categoria <a href="{S}/escola-e-escritorio/">Escola &amp; Escritório</a>.')
for t in (nova, cards):
    assert not re.search(r"R\$|mais vendid|garantid|l[ií]der|—", t, re.I)
print("CONFERIDO: 6 destaques, 1 frase no guia, página nova com", len(re.sub(r"<[^>]+>", " ", nova).split()), "palavras")
if not publicar:
    with open(os.path.join(AQUI, "simulacao_pagina_mochila.html"), "w", encoding="utf-8") as f:
        f.write('<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width"><h1>' + TITULO + "</h1>" + nova)
    print("SIMULAÇÃO: nada foi gravado no blog")
    sys.exit()

with open(COPIA, "w", encoding="utf-8") as f:
    json.dump({"14": home, "5": guia}, f, ensure_ascii=False)
mod = pag(1359)
r = R("POST", "/wp-json/wp/v2/pages", {"title": TITULO, "slug": SLUG, "status": "publish", "content": nova, "template": mod.get("template", ""),
      "comment_status": mod["comment_status"], "ping_status": mod["ping_status"], "parent": mod["parent"], "aioseo_meta_data": {"description": META}})
print("publicada", r["id"], r["link"], r["status"])
for i, t in ((14, h2), (5, g2)):
    R("POST", f"/wp-json/wp/v2/pages/{i}", {"content": t})
    print("página", i, "igual ao enviado:", norm(pag(i)["content"]["raw"]) == norm(t))
limpar()
arq = glob.glob(os.path.join(RAIZ, "Planejamentos", "Andamento", "*", "REELS_108", "anuncios_108_rascunho.json"))[0]
bk = os.path.join(os.path.dirname(arq), "old_bkp")
os.makedirs(bk, exist_ok=True)
shutil.copy2(arq, os.path.join(bk, f"anuncios_108_rascunho_{datetime.now():%d-%m-%Y-%Hh%M}.json"))
for x in rasc:
    if x["link"] == itens[73]["link"]:
        x["beneficios"] = ["Sem glúten; pode conter leite" if y == "Sem glúten e lactose" else y for y in x["beneficios"]]
with open(arq, "w", encoding="utf-8") as f:
    json.dump(rasc, f, ensure_ascii=False, indent=1)
hv, gv, pv = baixar(S + "/"), baixar(S + "/melhores-produtos-mercado-livre-2026/"), baixar(f"{S}/{SLUG}/")
ok = [len(re.findall(r'<a class="c d"', hv)) == 6, SLUG in hv, "pode conter leite" in gv, gv.count("Sem glúten e lactose") == 1, "17,3 polegadas" in pv, m["link"] in pv]
print("NO AR:", ok, "TUDO CERTO" if all(ok) else "ATENÇÃO: conferir; se preciso, usar --voltar")
