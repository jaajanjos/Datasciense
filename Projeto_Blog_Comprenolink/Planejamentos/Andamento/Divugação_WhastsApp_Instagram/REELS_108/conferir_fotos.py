import json, io, urllib.request
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
def f(i):
    try:
        b = urllib.request.urlopen(urllib.request.Request(i["imagem"], headers={"User-Agent": "Mozilla/5.0"}), timeout=40).read()
        im = Image.open(io.BytesIO(b)); return None if min(im.size) >= 150 else (i["n_lista"], im.size)
    except Exception as e:
        return (i["n_lista"], str(e)[:60])
L = json.load(open("anuncios_108_rascunho.json", encoding="utf-8"))
with ThreadPoolExecutor(4) as p: r = [x for x in p.map(f, L) if x]
print("fotos com problema:", len(r), r[:10])
