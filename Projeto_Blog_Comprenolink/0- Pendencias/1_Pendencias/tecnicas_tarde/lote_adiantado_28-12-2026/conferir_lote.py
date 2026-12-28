import urllib.request, re, html
from concurrent.futures import ThreadPoolExecutor as T
S = "https://comprenolink.net/"
class N(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a): return None
def pega(u):
    try: r = urllib.request.build_opener(N).open(urllib.request.Request(S + u, headers={"User-Agent": "Mozilla/5.0"}), timeout=45); return u, r.status, r.read().decode("utf-8", "replace"), ""
    except urllib.error.HTTPError as e: return u, e.code, "", e.headers.get("Location", "")
U = ["", "sobre/", "melhores-produtos-mercado-livre-2026/", "viu-no-video/", "como-escolher-caixa-de-som/", "como-escolher-mochila-escolar/", "como-escolher-air-fryer/", "tecnologia-e-informatica/", "audio-e-tv/", "casa-e-eletrodomesticos/", "casa-cama-e-decoracao/", "bebe-e-maternidade/", "moda-infantil-e-juvenil/", "ferramentas-e-utilidades/", "esporte-e-fitness/", "beleza-e-saude/", "escola-e-escritorio/", "moda-e-viagem/", "pet/", "caixa-de-som-jbl-boombox-4-ou-go-5/", "page-sitemap.xml"]
for u, st, h, loc in T(5).map(pega, U):
    t = html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<(script|style)\b.*?</\1>", "", h, flags=re.S)))
    print(st, "/" + u, loc, "| 2026:", sorted({re.sub(r"\s+", " ", x) for x in re.findall(r".{0,22}2026.{0,12}", t)}) if "xml" not in u else "", "| 3em1", t.count("Educativo 3 em 1"), "15h", t.count("Até 15 h de bateria"), "| guias", sorted(set(re.findall(r"como-escolher-(caixa-de-som|mochila-escolar)/", h))), "links", len(set(re.findall(r"meli\.la/\w+", h))))
