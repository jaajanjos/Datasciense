# Publica o lote de vendas (dono: "Pode publicar", 28/12/2026). Cópias antes em 2_DADOS\Blog_WordPress\backups.
import sys, os, re, html, time, glob, subprocess, urllib.request
sys.dont_write_bytecode = True
P = r"D:\Projeto_Blog_Comprenolink\Gestao_Anuncios_Blog\1_PROGRAMAS\Blog_WordPress"
sys.path.insert(0, P)
import gerenciar_blog as g
import publicar_categorias as pc
AQUI = os.path.dirname(os.path.abspath(__file__)); BASE = sys.argv[1]
c = g.carregar_config()
novo = lambda s: open(os.path.join(AQUI, s + "_conteudo.html"), encoding="utf-8").read()
PG = {1315: ("como-escolher-furadeira", "Como Escolher Furadeira ou Parafusadeira para Usar em Casa", "Como escolher furadeira ou parafusadeira: quando o impacto faz falta, com fio ou a bateria, e o que conferir no kit antes de comprar."),
      1316: ("como-escolher-power-bank", "Como Escolher um Power Bank: Capacidade, Potência e Viagem", "Como escolher um power bank: o que significam mAh e W, quando serve para notebook, peso e regra para viagem de avião."),
      1317: ("como-escolher-creatina", "Como Escolher Creatina: o Que Conferir no Rótulo", "Como escolher creatina: tipo, doses por pacote, matéria-prima, vendedor e cuidados de saúde antes de comprar."),
      1290: ("viu-no-video", None, None), 14: ("inicio", None, None)}
atual = {}
for i in PG:
    a = atual[i] = g.requisitar(c, "GET", f"/wp-json/wp/v2/pages/{i}?context=edit")
    base = open(glob.glob(os.path.join(BASE, f"pages_{i}_*"))[0], encoding="utf-8").read()
    if a["content"]["raw"].replace("\r\n", "\n") != base.replace("\r\n", "\n"):
        sys.exit(f"PAREI: página {i} mudou desde a prévia; nada publicado")
sn = {i: g.requisitar(c, "GET", f"/wp-json/code-snippets/v1/snippets/{i}") for i in (12, 22)}
for i, s in sn.items():
    print("backup", pc.salva_backup(f"snippet{i}", s["code"]))
k = sn[22]["code"]
def t(s, a, b):
    assert s.count(a) == 1, (a, s.count(a)); return s.replace(a, b)
k = t(k, "=> 'creatina-creapure-ou-monohidratada'", "=> 'como-escolher-creatina'")
k = t(k, "    $mapa = array(\n", "    $mapa = array(\n        'furadeira-ou-parafusadeira'               => 'como-escolher-furadeira',\n        'power-bank-anker-ou-baseus'               => 'como-escolher-power-bank',\n        'creatina-creapure-ou-monohidratada'       => 'como-escolher-creatina',\n        'black-friday'                             => '',\n        'presentes-de-natal'                       => '',\n")
k = t(k, "home_url('/' . $mapa[$caminho] . '/')", "home_url($mapa[$caminho] === '' ? '/' : '/' . $mapa[$caminho] . '/')")
q = sn[12]["code"]
q = t(q, "Usamos cookies e o Pixel da Meta para medir os anúncios e melhorar o blog. Você aceita?", "Usamos cookies da Meta para medir visitas. Aceita?")
q = t(q, "display:none;position:fixed;left:12px;right:12px;bottom:12px;", "display:none;position:fixed;left:8px;right:8px;bottom:8px;")
q = t(q, "padding:12px 14px;border-radius:10px;font:14px/1.4", "padding:7px 10px;border-radius:8px;gap:8px;align-items:center;font:13px/1.3")
q = t(q, "max-width:640px", "max-width:560px")
q = t(q, "<span>Usamos", '<span style="flex:1">Usamos')
q = t(q, '<span style="display:block;margin-top:8px">', '<span style="white-space:nowrap">')
q = q.replace("padding:8px 14px", "padding:6px 10px")
q = t(q, "box.style.display = 'block'", "box.style.display = 'flex'")
for i, code in ((22, k), (12, q)):
    s = sn[i]
    r = g.requisitar(c, "PUT", f"/wp-json/code-snippets/v1/snippets/{i}", {"name": s["name"], "code": code, "scope": s["scope"], "active": True})
    print("trecho", i, "ativo", r.get("active"), "gravado", r["code"].strip() == code.strip(), "erro", r.get("code_error"))
for i, (slug, tit, meta) in PG.items():
    print("backup", pc.salva_backup(f"pagina{i}_{atual[i]['slug']}", atual[i]["content"]["raw"]))
    d = {"content": novo(slug)}
    if tit:
        d.update(title=tit, slug=slug, aioseo_meta_data={"description": meta})
    r = g.requisitar(c, "POST", f"/wp-json/wp/v2/pages/{i}", d)
    print("publicada", i, r["link"], r["status"])
x = subprocess.run([sys.executable, "-X", "utf8", os.path.join(P, "atualizar_categorias_auto.py"), "--forcar"], capture_output=True, text=True, timeout=400)
print("categorias", x.returncode, x.stderr[-300:])
s = g.requisitar(c, "GET", "/wp-json/code-snippets/v1/snippets/19")
g.requisitar(c, "PUT", "/wp-json/code-snippets/v1/snippets/19", {"name": s["name"], "code": s["code"], "scope": s["scope"], "active": True})
try:
    print("cache", urllib.request.urlopen(urllib.request.Request(f"https://comprenolink.net/?cnl_limpa=1&v={int(time.time())}", headers={"User-Agent": "Mozilla/5.0"}), timeout=60).status)
finally:
    r = g.requisitar(c, "PUT", "/wp-json/code-snippets/v1/snippets/19", {"name": s["name"], "code": s["code"], "scope": s["scope"], "active": False})
    print("trecho 19 ativo:", r.get("active"))
