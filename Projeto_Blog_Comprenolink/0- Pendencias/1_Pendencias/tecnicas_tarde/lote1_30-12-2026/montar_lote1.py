# -*- coding: utf-8 -*-
"""Monta o LOTE 1 (30/12/2026) SÓ em arquivos locais. Não publica nada no blog.
Entrada: antes\\ (cópia do que está no ar)  ->  Saída: novo\\ e PREVIA_LOTE1.html
Uso: python -X utf8 montar_lote1.py"""
import html
import os
import re

AQUI = os.path.dirname(os.path.abspath(__file__))
ANTES, NOVO = os.path.join(AQUI, "antes"), os.path.join(AQUI, "novo")
RAIZ = r"D:\Projeto_Blog_Comprenolink"
os.makedirs(NOVO, exist_ok=True)


def ler(*p):
    with open(os.path.join(*p), encoding="utf-8", newline="") as f:
        t = f.read()
    return re.sub(r"\r+\n", "\n", t) if p[-1].endswith(".txt") else t


def gravar(t, *p):
    with open(os.path.join(*p), "w", encoding="utf-8", newline="") as f:
        f.write(t)


def trocar(t, a, b, vezes=1):
    assert t.count(a) == vezes, f"esperava {vezes}, achei {t.count(a)}: {a[:70]}"
    return t.replace(a, b)


# 1) INÍCIO: os 12 em destaque, iguais aos da /viu-no-video/, antes das categorias
viu, home = ler(ANTES, "pag_1290.html"), ler(ANTES, "pag_14.html")
cartoes = re.findall(r'<a class="c d" href=.*?</a>', viu, re.S)
assert len(cartoes) == 12, len(cartoes)
CSS = ("<style>.cnl-12{background:#111827;border-radius:14px;padding:12px;margin:0 0 24px}"
       ".cnl-12 .g{display:grid;grid-template-columns:repeat(auto-fill,minmax(112px,1fr));gap:8px}"
       ".cnl-12 a.c{background:#fff;border-radius:12px;padding:8px;text-decoration:none!important;color:#111827!important;"
       "display:flex;flex-direction:column}.cnl-12 .f{aspect-ratio:1;display:block;overflow:hidden}"
       ".cnl-12 img{width:100%!important;height:100%!important;object-fit:contain;margin:0}"
       ".cnl-12 .n{font-size:14px;line-height:1.3;font-weight:700;margin:7px 0;flex:1;color:#111827}"
       ".cnl-12 .b{background:#fcd34d;color:#111827;border-radius:20px;text-align:center;font-size:13px;font-weight:700;padding:8px}</style>")
bloco = ('<!-- wp:heading {"style":{"typography":{"textAlign":"center"}}} -->\n'
         '<h2 class="wp-block-heading has-text-align-center" id="destaques">12 produtos para começar</h2>\n<!-- /wp:heading -->\n\n'
         '<!-- wp:html -->\n' + CSS + '<div class="cnl-12"><div class="g">' + "".join(cartoes) + "</div></div>\n<!-- /wp:html -->\n\n")
i = home.index('id="categorias"')
i = home.rindex("<!-- wp:heading", 0, i)
home_novo = home[:i] + bloco + home[i:]
assert home_novo.index("programa de Afiliados") < home_novo.index("https://meli.la/")
gravar(home_novo, NOVO, "pag_14.html")

# 2) GUIA: completa o nofollow
guia = ler(ANTES, "pag_5.html")
VELHO, CERTO = 'rel="sponsored noopener noreferrer"', 'rel="sponsored nofollow noopener noreferrer"'
n_rel = guia.count(VELHO)
gravar(guia.replace(VELHO, CERTO), NOVO, "pag_5.html")
fonte = os.path.join(RAIZ, r"Gestao_Anuncios_Blog\1_PROGRAMAS\Blog_WordPress\gerenciar_blog.py")
gravar(trocar(ler(fonte), VELHO, CERTO), NOVO, "gerenciar_blog.py")

# 3) POLÍTICA
pol = ler(ANTES, "pag_3.html")
pol = trocar(pol, "Última atualização: 03/11/2026.", "Última atualização: DATA_DA_PUBLICACAO.")
pol = trocar(pol, "registramos dados anônimos de navegação: página visitada,",
             "registramos dados de navegação que não trazem o seu nome: um código aleatório guardado no seu navegador, página visitada,")
pol = trocar(pol, "Este site usa o Google Analytics 4 (Google LLC) para medir,",
             "Se você aceitar os cookies, este site usa o Google Analytics 4 (Google LLC) para medir,")
fim = pol.index("<!-- /wp:paragraph -->", pol.index("Google Analytics 4")) + len("<!-- /wp:paragraph -->")
P = "\n\n<!-- wp:paragraph -->\n<p>%s</p>\n<!-- /wp:paragraph -->"
pol = pol[:fim] + P % (
    "Também só depois do seu aceite, usamos o Pixel da Meta (Facebook e Instagram). Ele informa à Meta as páginas visitadas e os "
    "cliques que levam ao Mercado Livre, e pode gravar cookies no seu navegador. A Meta trata esses dados conforme a "
    '<a href="https://www.facebook.com/privacy/policy/" target="_blank" rel="noopener">política de privacidade dela</a>.') + P % (
    "Se você recusar, nem o Google Analytics nem o Pixel da Meta são carregados. Você pode mudar de ideia quando quiser em "
    "“Preferências de cookies”, no rodapé.") + pol[fim:]
pol = trocar(pol, "usaremos seu nome e e-mail apenas para responder ou enviar as ofertas.",
             "usaremos seu nome e e-mail apenas para responder ou enviar as ofertas. O número de WhatsApp é opcional e só é usado "
             "se você marcar a autorização, para o convite do Canal e as ofertas.")
gravar(pol, NOVO, "pag_3.html")

# 4) RODAPÉ (snippet 6)
s6 = ler(ANTES, "snip_6.txt")
s6 = trocar(s6, "'Melhores Produtos 2027'", "'Guia de Produtos 2027'")
s6 = trocar(s6, "\t\techo '</nav>", "\t\techo '<a href=\"#cookies\" id=\"cnl-pref\">Preferências de cookies</a>';\n\t\techo '</nav>")
gravar(s6, NOVO, "snip_6.txt")

# 5) COOKIES (snippet 12): Google Analytics e Pixel só depois do aceite
s12 = ler(ANTES, "snip_12.txt")
s12 = trocar(s12, "add_action('wp_footer', function () {",
             "// 30/12/2026: o Site Kit não carrega mais o Analytics sozinho; quem carrega é este aviso, depois do \"Aceitar\".\n"
             "add_filter('googlesitekit_analytics-4_tag_blocked', '__return_true');\n"
             "add_action('wp_footer', function () {")
s12 = trocar(s12, "Usamos cookies da Meta para medir visitas. Aceita?",
             'Usamos cookies do Google e da Meta para medir visitas. <a href="/politica-de-privacidade/" style="color:#fcd34d">Saiba mais</a>. Aceita?')
s12 = trocar(s12, "'cnl_consent'", "'cnl_consent_v2'", 2)  # chave nova: o aceite antigo valia só para a Meta
s12 = trocar(s12, "  var carregado = false;\n", """  var carregado = false, GA = 'GT-5MJD98HT';
  function analytics() {
    var s = document.createElement('script'); s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA; document.head.appendChild(s);
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag('js', new Date()); window.gtag('config', GA);
  }
  function limpar() {
    document.cookie.split(';').forEach(function (c) {
      var n = c.split('=')[0].trim();
      if (!/^(_ga|_fbp|_fbc)/.test(n)) { return; }
      ['', '; domain=.comprenolink.net', '; domain=comprenolink.net'].forEach(function (d) {
        document.cookie = n + '=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/' + d;
      });
    });
  }
""")
s12 = trocar(s12, "if (carregado) { return; } carregado = true;", "if (carregado) { return; } carregado = true; analytics();")
ini = s12.index("  var c = ler();")
fim12 = s12.index("})();\n</script>")
s12 = s12[:ini] + """  var box = document.getElementById('cnl-aviso');
  if (!box) { return; }
  document.getElementById('cnl-sim').onclick = function () { gravar('sim'); box.style.display = 'none'; pixel(); };
  document.getElementById('cnl-nao').onclick = function () {
    gravar('nao'); box.style.display = 'none'; limpar();
    if (carregado) { location.reload(); }
  };
  var pref = document.getElementById('cnl-pref');
  if (pref) { pref.onclick = function (e) { e.preventDefault(); box.style.display = 'flex'; }; }
  var c = ler();
  if (c === 'sim') { pixel(); } else if (c !== 'nao') { box.style.display = 'flex'; }
""" + s12[fim12:]
gravar(s12, NOVO, "snip_12.txt")

# 6) PROGRAMA 4b: passa a trocar também os 12 em destaque, na /viu-no-video/ e no Início
b4 = ler(RAIZ, r"Relatorios_Diarios_Anuncios\atualiza_automatica_py_anuncios\4b_viu_no_video.py").replace("\r\n", "\n")
b4 = trocar(b4, """r'<a class="c" href="([^"]*)".*?</a>'""", """r'<a class="c(?: d)?" href="([^"]*)".*?</a>'""")
b4 = trocar(b4, """r'(<a class="c" href=")[^"]*'""", """r'(<a class="c(?: d)?" href=")[^"]*'""")
b4 = trocar(b4, "def main():\n", "def main(slug=\"viu-no-video\"):\n")
b4 = trocar(b4, 'comum.titulo("ETAPA 4b - Página /viu-no-video/"', 'comum.titulo(f"ETAPA 4b - Página {slug}"')
b4 = trocar(b4, "pages?slug=viu-no-video&context", 'pages?slug=" + slug + "&context')
b4 = trocar(b4, 'comum.log("/viu-no-video/ já está', 'comum.log(f"{slug}: já está')
b4 = trocar(b4, 'f"viu-no-video_{datetime', 'f"{slug}_{datetime')
b4 = trocar(b4, "    sys.exit(main())", "    paginas = (\"viu-no-video\",) if \"--pagina\" in sys.argv else (\"viu-no-video\", \"inicio\")\n"
                                        "    sys.exit(max([main(p) for p in paginas]))")
compile(b4, "4b", "exec")
gravar(b4, NOVO, "4b_viu_no_video.py")

# 7) PRÉVIA: página real do ar com o conteúdo novo; sem scripts de medição e com os links do ML desligados
def miolo(raw):
    t = re.sub(r"<!-- /?wp:.*?-->", "", raw, flags=re.S)
    t = re.sub(r"<script\b.*?</script>", "", t, flags=re.S)
    return t.replace('[fluentform id="4"]', '<p style="border:1px dashed #999;padding:12px">[formulário de e-mail: não muda]</p>')


def pagina(viva, raw_antes, raw_novo, novo):
    v = re.sub(r"<script\b.*?</script>|<noscript\b.*?</noscript>", "", viva, flags=re.S)
    m = re.search(r'<div class="futurio-content[^"]*">', v)
    f = v.index('<div id="comments"')
    corpo = miolo(raw_novo if novo else raw_antes)
    v = v[:m.end()] + corpo + '</div><!--fim-->' + v[f:]
    v = re.sub(r'<div id="cnl-aviso".*?</button>\s*</span>\s*</div>', "", v, flags=re.S)
    if novo:
        v = v.replace(">Melhores Produtos 2027<", ">Guia de Produtos 2027<")
        v = v.replace("</nav><p>&copy;", '<a href="#cookies" id="cnl-pref">Preferências de cookies</a></nav><p>&copy;')
    aviso = re.search(r'<div id="cnl-aviso".*?\n</div>', s12 if novo else ler(ANTES, "snip_12.txt"), re.S).group(0)
    js = """<script>(function(){var b=document.getElementById('cnl-aviso');b.style.display='flex';
['cnl-sim','cnl-nao'].forEach(function(i){document.getElementById(i).onclick=function(){b.style.display='none'}});
var p=document.getElementById('cnl-pref');if(p)p.onclick=function(e){e.preventDefault();b.style.display='flex'};
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a');if(a&&a.id!=='cnl-pref')e.preventDefault()},true)})();</script>"""
    v = v.replace("</body>", aviso + js + "</body>")
    v = re.sub(r'https://meli\.la/\w+', "#link-desligado-na-previa", v)
    return v.replace("<head>", '<head><base href="https://comprenolink.net/">', 1)


vh, vp = ler(ANTES, "live_home.html"), ler(ANTES, "live_politica.html")
quadros = [("Início", vh, home, home_novo), ("Política de Privacidade", vp, ler(ANTES, "pag_3.html"), pol)]
corpo = ""
for nome, viva, a, n in quadros:
    corpo += f"<h2>{nome}</h2><div class='d'>"
    for rot, novo in (("Como está hoje", False), ("Como vai ficar", True)):
        corpo += f"<div><b>{rot}</b><iframe title='{nome}: {rot}' srcdoc=\"{html.escape(pagina(viva, a, n, novo), quote=True)}\"></iframe></div>"
    corpo += "</div>"
gravar(f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Prévia do lote 1</title><style>body{{font:16px/1.5 Arial,sans-serif;margin:0 auto;padding:16px;max-width:900px;background:#f3f4f6;color:#111827}}
.d{{display:flex;flex-wrap:wrap;gap:20px}}.d>div{{width:392px;max-width:100%}}iframe{{width:100%;height:720px;border:2px solid #111827;border-radius:14px;background:#fff;margin-top:6px}}
table{{border-collapse:collapse;width:100%;background:#fff}}td,th{{border:1px solid #cbd5e1;padding:8px;text-align:left;vertical-align:top}}</style></head><body>
<h1>Prévia do lote 1</h1><p><b>Nada disto está no ar.</b> Role dentro de cada quadro, que tem o tamanho de um celular. Os links dos produtos estão desligados aqui para não gerar clique falso.</p>
{corpo}<h2>O que muda sem aparecer na tela</h2><table><tr><th>Item</th><th>Hoje</th><th>Depois</th></tr>
<tr><td>Cookies</td><td>O Google Analytics carrega antes da resposta</td><td>Google e Meta só carregam depois do Aceitar</td></tr>
<tr><td>Links do guia</td><td>{n_rel} sem nofollow</td><td>Todos completos</td></tr>
<tr><td>Troca de anúncio</td><td>O programa não atualiza os 12 em destaque</td><td>Atualiza os 12 no Início e na página dos vídeos</td></tr></table></body></html>""",
       AQUI, "PREVIA_LOTE1.html")
print("OK | cartões:", len(cartoes), "| links corrigidos no guia:", n_rel, "| meli.la na prévia:", ler(AQUI, "PREVIA_LOTE1.html").count("meli.la/"))
