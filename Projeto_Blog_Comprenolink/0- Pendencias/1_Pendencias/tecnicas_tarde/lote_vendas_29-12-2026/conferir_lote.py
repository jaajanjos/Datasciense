import re, html, time, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor
S="https://comprenolink.net/"
class N(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*a): return None
O=urllib.request.build_opener(N)
def ver(c,agente="Mozilla/5.0"):
    try:
        r=O.open(urllib.request.Request(S+c,headers={"User-Agent":agente}),timeout=50); return r.status,"",r.read().decode("utf-8","replace")
    except urllib.error.HTTPError as e: return e.code,e.headers.get("Location",""),""
cats="tecnologia-e-informatica audio-e-tv casa-e-eletrodomesticos bebe-e-maternidade moda-infantil-e-juvenil casa-cama-e-decoracao ferramentas-e-utilidades esporte-e-fitness beleza-e-saude escola-e-escritorio moda-e-viagem pet".split()
pgs=[""]+["como-escolher-furadeira/","como-escolher-power-bank/","como-escolher-creatina/","viu-no-video/","melhores-produtos-mercado-livre-2026/"]+[c+"/" for c in cats]
red={"furadeira-ou-parafusadeira/":"como-escolher-furadeira/","power-bank-anker-ou-baseus/":"como-escolher-power-bank/","creatina-creapure-ou-monohidratada/":"como-escolher-creatina/","black-friday/":"","presentes-de-natal/":"","creatina-goma-ou-po/":"como-escolher-creatina/","whey-ou-creatina/":"esporte-e-fitness/"}
with ThreadPoolExecutor(4) as x: R=dict(zip(pgs,x.map(ver,pgs))); Q=dict(zip(red,x.map(ver,red)))
for p,(st,l,t) in R.items():
    corpo=re.sub(r"<script.*?</script>|<style.*?</style>"," ",t,flags=re.S); tx=html.unescape(re.sub("<[^>]+>"," ",corpo))
    print("/"+p,st,"| titulo:",html.unescape((re.findall(r"<title>(.*?)</title>",t) or [""])[0])[:75],"| meli",len(set(re.findall(r"meli\.la/\w+",t))),"| Natal",len(re.findall("Natal",tx)),"| 'Ver produto'",tx.count("Ver produto<")+tx.count("Ver produto "),"| menu Volta", 'title="Volta às aulas"' in t,"| R$",tx.count("R$"),"| noindex",bool(re.search(r'name="robots"[^>]*noindex',t)),"| cookie novo","medir visitas" in t)
for p,(st,l,_) in Q.items(): print("/"+p,st,l,"OK" if st==301 and l==S+red[p] else "ERRADO")
