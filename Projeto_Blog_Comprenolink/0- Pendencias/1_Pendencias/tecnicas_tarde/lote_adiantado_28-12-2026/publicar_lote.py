# Publica o lote adiantado (dono: "Pode publicar", 28/12/2026).
import sys, os, re, json, time, shutil, subprocess, urllib.request
sys.dont_write_bytecode = True
P = r"D:\Projeto_Blog_Comprenolink\Gestao_Anuncios_Blog\1_PROGRAMAS\Blog_WordPress"
sys.path.insert(0, P)
import gerenciar_blog as g
import publicar_categorias as pc
AQUI = os.path.dirname(os.path.abspath(__file__)); c = g.carregar_config(); S = "https://comprenolink.net"
R = lambda m, u, b=None: g.requisitar(c, m, u, b)
pag = lambda i: R("GET", f"/wp-json/wp/v2/pages/{i}?context=edit")
def tr(s, a, b, n=1):
    assert s.count(a) == n, (a, s.count(a), n); return s.replace(a, b)
NOVAS = {"como-escolher-caixa-de-som": "Caixa de som: potência, bateria e água", "como-escolher-mochila-escolar": "Mochila escolar: peso, tamanho e alças"}
old = {i: pag(i) for i in (5, 14, 17, 1290, 1317)}; raw = {i: p["content"]["raw"] for i, p in old.items()}; n = {}
for s in NOVAS: assert not R("GET", f"/wp-json/wp/v2/pages?slug={s}&status=any&context=edit"), s
AF = 'Air fryer: tamanho, tomada e limpeza</a></li>\n<!-- /wp:list-item -->'
n[14] = tr(tr(raw[14], "guia de produtos de 2026", "guia de produtos de 2027"), AF, AF + "".join(f'\n<!-- wp:list-item -->\n<li><a href="{S}/{s}/">{t}</a></li>\n<!-- /wp:list-item -->' for s, t in NOVAS.items()))
n[17] = tr(raw[17], "guia de produtos de 2026", "guia de produtos de 2027")
A, B = "Andador Infantil Musical Educativo 3 em 1", "Andador infantil musical educativo"
x = tr(raw[5], A, B, 3)
x = tr(x, "Até 15 h de bateria", "Entradas USB, cartão e microfone")
li = lambda t: f"<!-- wp:list-item -->\n<li>{t}</li>\n<!-- /wp:list-item -->"
x = tr(x, "<li>Brinquedo educativo e musical, 3 em 1</li>", "<li>Som, luz e música</li>")
x = tr(x, "<li>Serve de apoio para os primeiros passos</li>", "<li>Quadro mágico e teclado removíveis</li>")
UL = "<li>Enviado pelo Full, com frete grátis e devolução grátis</li>\n<!-- /wp:list-item -->"
n[5] = tr(x, UL, "<li>De 9 meses a 1 ano e meio, segundo o anúncio</li>\n<!-- /wp:list-item -->\n" + li("Usa 2 pilhas AAA, não incluídas"))
n[1290] = tr(raw[1290], A, B, 6)
sn = {i: R("GET", f"/wp-json/code-snippets/v1/snippets/{i}") for i in (6, 19, 22)}
cod = {6: tr(sn[6]["code"], "'Melhores Produtos 2026'", "'Melhores Produtos 2027'", sn[6]["code"].count("'Melhores Produtos 2026'")),
       22: re.sub(r"('caixa-de-som-jbl-boombox-4-ou-go-5'\s*=> )'audio-e-tv'", r"\1'como-escolher-caixa-de-som'", sn[22]["code"])}
assert cod[22] != sn[22]["code"]
menu = R("GET", "/wp-json/wp/v2/menu-items/21?context=edit"); assert menu["title"]["raw"] == "Guia de Produtos 2026"
T = time.strftime("_%d-%m-%Y-%Hh%M")
PC = os.path.join(P, "publicar_categorias.py"); pcs = open(PC, encoding="utf-8", newline="").read()
pcn = tr(tr(pcs, "📋 Lista completa de 2026", "📋 Lista completa de 2027"), "📋 Ver a lista completa de 2026", "📋 Ver a lista completa de 2027")
J = r"D:\Projeto_Blog_Comprenolink\Gestao_Anuncios_Blog\2_DADOS\Blog_WordPress\categorias.json"
txt = open(J, encoding="utf-8", newline="").read(); d = json.loads(txt); nl = "\r\n" if "\r\n" in txt else "\n"
for z in (d["categorias"] if isinstance(d, dict) else d):
    if z.get("slug") == "audio-e-tv": assert not z.get("guia_escolha"); z["guia_escolha"] = ["como-escolher-caixa-de-som", "Como escolher caixa de som: o que conferir antes de comprar"]
    if z.get("slug") == "escola-e-escritorio": assert not z.get("guia_escolha"); z["guia_escolha"] = ["como-escolher-mochila-escolar", "Como escolher mochila escolar: o que conferir antes de comprar"]
assert json.dumps(d, ensure_ascii=False).count("guia_escolha") >= 6
print("conferencias ok; gravando")
for i in (5, 14, 17, 1290): pc.salva_backup(f"pagina{i}_{old[i]['slug']}", raw[i])
for i in cod: pc.salva_backup(f"snippet{i}", sn[i]["code"])
for f, novo in ((PC, pcn), (J, json.dumps(d, ensure_ascii=False, indent=2).replace("\n", nl) + (nl if txt.endswith("\n") else ""))):
    b = os.path.join(os.path.dirname(f), "old_bkp"); os.makedirs(b, exist_ok=True); r, e = os.path.splitext(os.path.basename(f)); shutil.copy2(f, os.path.join(b, r + T + e))
    open(f, "w", encoding="utf-8", newline="").write(novo)
m = old[1317]
for s in NOVAS:
    t, meta = open(os.path.join(AQUI, s + "_meta.txt"), encoding="utf-8").read().split("\n")
    r = R("POST", "/wp-json/wp/v2/pages", {"title": t, "slug": s, "status": "publish", "content": open(os.path.join(AQUI, s + "_conteudo.html"), encoding="utf-8").read(), "template": m.get("template", ""),
        "comment_status": m["comment_status"], "ping_status": m["ping_status"], "parent": m["parent"], "aioseo_meta_data": {"description": meta}})
    print("publicada", r["id"], r["link"], r["status"])
for i, v in n.items():
    b = {"content": v}
    if i == 5: b.update(title="Guia de Produtos do Mercado Livre 2027: achados por categoria", aioseo_meta_data={"title": "Guia Mercado Livre 2027: o que comprar em cada categoria", "description": "Veja por categoria produtos do Mercado Livre em 2027: tecnologia, casa, bebê e beleza, com os benefícios e para quem é cada um."})
    r = R("POST", f"/wp-json/wp/v2/pages/{i}", b); print("pagina", i, r["status"], r["slug"])
for i, k in cod.items():
    r = R("PUT", f"/wp-json/code-snippets/v1/snippets/{i}", {"name": sn[i]["name"], "code": k, "scope": sn[i]["scope"], "active": True}); print("trecho", i, r.get("active"), r.get("code_error"))
print("menu", R("POST", "/wp-json/wp/v2/menu-items/21", {"title": "Guia de Produtos 2027"})["title"]["raw"])
q = subprocess.run([sys.executable, "-X", "utf8", os.path.join(P, "atualizar_categorias_auto.py"), "--forcar"], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=400); print("categorias", q.returncode, q.stderr[-300:])
b = {k: sn[19][k] for k in ("name", "code", "scope")}; R("PUT", "/wp-json/code-snippets/v1/snippets/19", {**b, "active": True})
try: print("cache", urllib.request.urlopen(urllib.request.Request(f"{S}/?cnl_limpa=1&v={int(time.time())}", headers={"User-Agent": "Mozilla/5.0"}), timeout=60).status)
finally: print("trecho 19 ativo:", R("PUT", "/wp-json/code-snippets/v1/snippets/19", {**b, "active": False}).get("active"))
