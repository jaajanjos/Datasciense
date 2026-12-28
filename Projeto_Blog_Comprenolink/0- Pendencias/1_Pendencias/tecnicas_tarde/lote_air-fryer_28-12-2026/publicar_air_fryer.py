# Publica a página de air fryer (dono: "Pode publicar", 28/12/2026).
import sys, os, json, time, shutil, subprocess, urllib.request
sys.dont_write_bytecode = True
P = r"D:\Projeto_Blog_Comprenolink\Gestao_Anuncios_Blog\1_PROGRAMAS\Blog_WordPress"
sys.path.insert(0, P)
import gerenciar_blog as g
import publicar_categorias as pc
AQUI = os.path.dirname(os.path.abspath(__file__)); c = g.carregar_config()
SLUG, TIT = "como-escolher-air-fryer", "Como Escolher Air Fryer: Tamanho, Tomada e Limpeza"
META = "Como escolher air fryer: quantos litros para a sua casa, voltagem e tomada certas, espaço na bancada e limpeza do cesto."
corpo = open(os.path.join(AQUI, SLUG + "_conteudo.html"), encoding="utf-8").read()
# Conferências antes de gravar qualquer coisa
assert not g.requisitar(c, "GET", f"/wp-json/wp/v2/pages?slug={SLUG}&status=any&context=edit"), "já existe"
mod = g.requisitar(c, "GET", "/wp-json/wp/v2/pages/1317?context=edit")
home = g.requisitar(c, "GET", "/wp-json/wp/v2/pages/14?context=edit")["content"]["raw"]
fim = "Creatina: o que conferir no rótulo</a></li>\n<!-- /wp:list-item -->"
assert home.count(fim) == 1, home.count(fim)
sn = g.requisitar(c, "GET", "/wp-json/code-snippets/v1/snippets/22")
va = "'air-fryer-ou-grill-eletrico'               => 'casa-e-eletrodomesticos'"
assert sn["code"].count(va) == 1
J = r"D:\Projeto_Blog_Comprenolink\Gestao_Anuncios_Blog\2_DADOS\Blog_WordPress\categorias.json"
txt = open(J, encoding="utf-8", newline="").read(); d = json.loads(txt)
nl = "\r\n" if "\r\n" in txt else "\n"
cats = d["categorias"] if isinstance(d, dict) else d
casa = [x for x in cats if x.get("slug") == "casa-e-eletrodomesticos"]
assert len(casa) == 1 and not casa[0].get("guia_escolha")
# Gravações
print("backup", pc.salva_backup("pagina14_inicio", home)); print("backup", pc.salva_backup("snippet22", sn["code"]))
bk = os.path.join(os.path.dirname(J), "old_bkp"); os.makedirs(bk, exist_ok=True)
shutil.copy2(J, os.path.join(bk, "categorias_" + time.strftime("%d-%m-%Y-%Hh%M") + ".json"))
r = g.requisitar(c, "POST", "/wp-json/wp/v2/pages", {"title": TIT, "slug": SLUG, "status": "publish", "content": corpo, "template": mod.get("template", ""),
    "comment_status": mod["comment_status"], "ping_status": mod["ping_status"], "parent": mod["parent"], "aioseo_meta_data": {"description": META}})
print("publicada", r["id"], r["link"], r["status"])
novo = home.replace(fim, fim + f'\n<!-- wp:list-item -->\n<li><a href="https://comprenolink.net/{SLUG}/">Air fryer: tamanho, tomada e limpeza</a></li>\n<!-- /wp:list-item -->')
print("inicio", g.requisitar(c, "POST", "/wp-json/wp/v2/pages/14", {"content": novo})["status"])
r = g.requisitar(c, "PUT", "/wp-json/code-snippets/v1/snippets/22", {"name": sn["name"], "code": sn["code"].replace(va, va.replace("casa-e-eletrodomesticos", SLUG)), "scope": sn["scope"], "active": True})
print("redireciona ativo", r.get("active"), "erro", r.get("code_error"))
casa[0]["guia_escolha"] = [SLUG, "Como escolher air fryer: o que conferir antes de comprar"]
open(J, "w", encoding="utf-8", newline="").write(json.dumps(d, ensure_ascii=False, indent=2).replace("\n", nl) + (nl if txt.endswith("\n") else ""))
x = subprocess.run([sys.executable, "-X", "utf8", os.path.join(P, "atualizar_categorias_auto.py"), "--forcar"], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=400)
print("categorias", x.returncode, x.stdout[-600:], x.stderr[-300:])
s = g.requisitar(c, "GET", "/wp-json/code-snippets/v1/snippets/19"); b = {"name": s["name"], "code": s["code"], "scope": s["scope"]}
g.requisitar(c, "PUT", "/wp-json/code-snippets/v1/snippets/19", {**b, "active": True})
try:
    print("cache", urllib.request.urlopen(urllib.request.Request(f"https://comprenolink.net/?cnl_limpa=1&v={int(time.time())}", headers={"User-Agent": "Mozilla/5.0"}), timeout=60).status)
finally:
    print("trecho 19 ativo:", g.requisitar(c, "PUT", "/wp-json/code-snippets/v1/snippets/19", {**b, "active": False}).get("active"))
