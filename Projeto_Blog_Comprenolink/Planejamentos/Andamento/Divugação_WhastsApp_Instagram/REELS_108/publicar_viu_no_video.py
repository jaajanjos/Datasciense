# -*- coding: utf-8 -*-
"""Cria/atualiza a pagina "Viu no video?" (comprenolink.net/viu-no-video/).
Ordem: ultimo video publicado primeiro. Sem preco. Rodar de novo quando trocar um anuncio.
Uso: python -X utf8 publicar_viu_no_video.py
"""
import html, json, os, re, sys, urllib.request

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, r"D:\Projeto_Blog_Comprenolink\Gestao_Anuncios_Blog\1_PROGRAMAS\Blog_WordPress")
import gerenciar_blog as gb

SLUG, TITULO = "viu-no-video", "Viu no vídeo?"
J = json.load(open(os.path.join(AQUI, "anuncios_108_rascunho.json"), encoding="utf-8"))
LINKS = {a["link"]: a["n_lista"] for a in J}


def fotos_do_guia():
    """Foto que esta no guia publicado (a mesma que o visitante ja ve no blog)."""
    req = urllib.request.Request("https://comprenolink.net/melhores-produtos-mercado-livre-2026/", headers={"User-Agent": "Mozilla/5.0"})
    h = urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "replace")
    h = re.sub(r"<script.*?</script>|<style.*?</style>", "", h, flags=re.S)
    h = h[h.index("</table>", h.index('cnl-escolha"><table')):]  # pula a tabela de destaques
    ev = sorted([(m.start(), "i", html.unescape(m.group(1))) for m in re.finditer(r'<img[^>]+src="([^"]+)"', h)] +
                [(m.start(), "l", html.unescape(m.group(1))) for m in re.finditer(r'href="(https://meli\.la/[^"]+)"', h)])
    ok = {}
    for (p, k, v), (p2, k2, v2) in zip(ev, ev[1:]):
        if k == "l" and k2 == "i" and v in LINKS and p2 - p < 300:
            ok.setdefault(LINKS[v], v2)
    assert len(ok) == len(J), "fotos encontradas: %d de %d" % (len(ok), len(J))
    return ok


CSS = """.cnl-viu{background:#111827;color:#fff;border-radius:14px;padding:8px}
.cnl-viu .t{margin:0 0 10px;text-align:center;color:#fff;font-size:15px}
.cnl-viu input{display:block;width:100%;box-sizing:border-box;padding:13px 16px;font-size:16px;border-radius:30px;border:2px solid #fcd34d;background:#fff;color:#111827}
.cnl-viu .k{display:flex;flex-wrap:wrap;gap:6px;justify-content:center;margin-top:10px}
.cnl-viu .k button{background:transparent!important;color:#fff!important;border:1px solid #fcd34d!important;border-radius:20px!important;padding:6px 11px!important;font-size:13px!important;line-height:1.3!important;margin:0;cursor:pointer;text-transform:none}
.cnl-viu .k button[aria-pressed=true]{background:#fcd34d!important;color:#111827!important;font-weight:700}
.cnl-viu .g{display:grid;grid-template-columns:repeat(auto-fill,minmax(112px,1fr));gap:8px;margin-top:12px}
.cnl-viu a.c{background:#fff;border-radius:12px;padding:8px;text-decoration:none!important;color:#111827!important;display:flex;flex-direction:column}
.cnl-viu a.c[hidden]{display:none}
.cnl-viu .f{aspect-ratio:1;display:block;overflow:hidden}
.cnl-viu img{width:100%!important;height:100%!important;object-fit:contain;margin:0}
.cnl-viu .n{font-size:13px;line-height:1.3;font-weight:700;margin:7px 0;flex:1;color:#111827}
.cnl-viu .b{background:#fcd34d;color:#111827;border-radius:20px;text-align:center;font-size:13px;font-weight:700;padding:8px}
.cnl-viu .z{display:none;text-align:center;padding:20px;color:#fff}
.cnl-viu .a{font-size:12px;color:#cbd5e1;text-align:center;margin:12px 0 0}"""

JS = r"""(function(){var r=document.getElementById('cnl-viu'),q=r.querySelector('input'),z=r.querySelector('.z'),c=r.querySelectorAll('a.c'),b=r.querySelectorAll('.k button'),g='';
function s(x){return x.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();}
function f(){var t=s(q.value).split(' ').filter(Boolean),v=0;
c.forEach(function(e){var n=s(e.getAttribute('data-n')),ok=(!g||e.getAttribute('data-c')===g)&&t.every(function(p){return n.indexOf(p)>-1;});e.hidden=!ok;if(ok){v++;}});
z.style.display=v?'none':'block';}
q.addEventListener('input',f);
b.forEach(function(x){x.addEventListener('click',function(){g=x.getAttribute('data-c');b.forEach(function(y){y.setAttribute('aria-pressed',y===x);});f();});});})();"""


def grupo(a):
    c = a["categoria"]
    if c.startswith("Outras"):
        return "Volta às aulas" if "volta" in c else "Outros"
    return c


def montar():
    fotos = fotos_do_guia()
    cards = []
    for i, a in enumerate(sorted(J, key=lambda x: x["n_lista"], reverse=True)):
        nome = html.escape(a["nome"])
        cards.append('<a class="c" href="%s" target="_blank" rel="sponsored nofollow noopener" data-n="%s" data-c="%s">'
                     '<span class="f"><img %ssrc="%s" alt="%s" width="300" height="300"></span>'
                     '<span class="n">%s</span><span class="b">Ver produto</span></a>'
                     % (html.escape(a["link"]), nome, html.escape(grupo(a)), 'loading="lazy" ' if i > 5 else "", html.escape(fotos[a["n_lista"]]), nome, nome))
    ordem = ["Tecnologia", "Áudio e TV", "Casa e Eletro", "Casa, Cama e Decoração", "Bebê", "Moda Infantil",
             "Beleza", "Esporte", "Ferramentas", "Volta às aulas", "Outros"]
    assert {grupo(a) for a in J} == set(ordem), {grupo(a) for a in J} ^ set(ordem)
    chips = "".join('<button type="button" data-c="%s" aria-pressed="%s">%s</button>'
                    % (html.escape(v), "false" if v else "true", html.escape(v or "Todos")) for v in [""] + ordem)
    return ('<!-- wp:html -->\n<style>%s</style><div class="cnl-viu" id="cnl-viu">'
            '<p class="t">Toque na foto do produto, escreva o nome ou navegue pelas categorias. <strong>Tem muito mais para você descobrir!</strong></p>'
            '<input type="search" placeholder="Escreva o nome: garrafa, fone, perfume" aria-label="Buscar produto">'
            '<div class="k">%s</div>'
            '<div class="g">%s</div><p class="z">Não achei esse nome. Tente uma palavra só.</p>'
            '<p class="a">Link de afiliado: posso ganhar uma comissão, sem custo extra para você.</p></div>'
            '<script>%s</script>\n<!-- /wp:html -->') % (CSS, chips, "".join(cards), JS)


if __name__ == "__main__":
    cfg = gb.carregar_config()
    corpo = {"title": TITULO, "slug": SLUG, "status": "publish", "content": montar(),
             "comment_status": "closed", "ping_status": "closed"}
    ja = gb.requisitar(cfg, "GET", "/wp-json/wp/v2/pages?slug=%s&status=publish,draft&_fields=id" % SLUG)
    r = gb.requisitar(cfg, "POST", "/wp-json/wp/v2/pages" + ("/%d" % ja[0]["id"] if ja else ""), corpo)
    print("pagina", r["id"], r["status"], r["link"])
