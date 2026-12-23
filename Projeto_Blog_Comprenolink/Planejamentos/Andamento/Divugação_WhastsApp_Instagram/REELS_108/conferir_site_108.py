# -*- coding: utf-8 -*-
"""Confere o site publico como visitante: so os 108, todos por categoria, sem pagina antiga linkada."""
import json,re,sys,os,urllib.request,html,collections
AQUI=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,r"D:\Projeto_Blog_Comprenolink\Gestao_Anuncios_Blog\1_PROGRAMAS\Blog_WordPress")
import gerenciar_blog as gb
J=json.load(open(os.path.join(AQUI,'anuncios_108_rascunho.json'),encoding='utf-8'))
L={a['link'] for a in J}
cfg=gb.carregar_config()
pg=gb.requisitar(cfg,'GET','/wp-json/wp/v2/pages?per_page=100&status=publish&_fields=id,slug,link')
rasc=gb.requisitar(cfg,'GET','/wp-json/wp/v2/pages?per_page=100&status=draft&context=edit&_fields=id,slug')
rs={p['slug'] for p in rasc}
cats=collections.Counter(); achados=collections.defaultdict(set); fotos=set()
for p in pg:
    r=urllib.request.urlopen(urllib.request.Request(p['link'],headers={'User-Agent':'Mozilla/5.0'}),timeout=60)
    h=r.read().decode('utf-8','replace')
    links={html.unescape(x) for x in re.findall(r'href="(https?://(?:meli\.la|(?:www\.|produto\.)?mercadolivre\.com(?:\.br)?)/[^"]*)"',h)}
    fora=links-L
    mortos=sorted({s for s in rs if re.search(r'href="https://comprenolink\.net/%s/?["?#]'%re.escape(s),h)})
    achados[p['slug']]=links&L
    precos=len(re.findall(r'R\$\s?\d',re.sub(r'<script.*?</script>|<style.*?</style>','',h,flags=re.S)))
    print(f"{p['slug'][:42]:42} http={r.status} dos108={len(links&L):3} fora={len(fora):2} paginaoculta={mortos} R$={precos}")
    for x in list(fora)[:3]: print('     fora:',x[:110])
    fotos|=set(re.findall(r'<img[^>]+src="(https://comprenolink\.net/wp-content/uploads/[^"]*cnl-produto-\d+[^"]*)"',h))
emcat=set().union(*[v for k,v in achados.items() if k not in ('inicio','melhores-produtos-mercado-livre-2026','black-friday','presentes-de-natal')])
g=achados['melhores-produtos-mercado-livre-2026']
print('no guia:',len(g),'| em categoria:',len(emcat),'| faltando:',[a['n_lista'] for a in J if a['link'] not in emcat])
ruins=[u for u in fotos if urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=60).status!=200]
print('fotos proprias:',len(fotos),'com erro:',len(ruins))
