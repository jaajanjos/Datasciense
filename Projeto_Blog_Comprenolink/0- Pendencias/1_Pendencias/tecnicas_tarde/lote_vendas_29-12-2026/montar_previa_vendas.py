# Prévia do lote de vendas (plano de 28/12/2026). Não publica nada: gera os conteúdos novos e páginas locais.
import sys, os, re, html, glob, urllib.request
sys.dont_write_bytecode = True
sys.path.insert(0, r"D:\Projeto_Blog_Comprenolink\Gestao_Anuncios_Blog\1_PROGRAMAS\Blog_WordPress")
import gerenciar_blog as g
import publicar_categorias as pc
AQUI = os.path.dirname(os.path.abspath(__file__))
S = "https://comprenolink.net"
e = lambda t: html.escape(str(t), quote=True)
cfg = g.carregar_config()
raw = lambda pid: g.requisitar(cfg, "GET", f"/wp-json/wp/v2/pages/{pid}?context=edit")["content"]["raw"]
guia = g.baixar_pagina(cfg)
IT = {x["link"].rsplit("/", 1)[1]: x for x in g.itens(guia.conteudo)}
REL = 'target="_blank" rel="sponsored nofollow noopener"'
P = lambda t: f"<!-- wp:paragraph -->\n<p>{t}</p>\n<!-- /wp:paragraph -->"
H = lambda t, n=2: f'<!-- wp:heading {{"level":{n}}} -->\n<h{n} class="wp-block-heading">{t}</h{n}>\n<!-- /wp:heading -->'
def L(xs):
    return '<!-- wp:list -->\n<ul class="wp-block-list">' + "\n".join(f"<!-- wp:list-item -->\n<li>{x}</li>\n<!-- /wp:list-item -->" for x in xs) + "</ul>\n<!-- /wp:list -->"
AVISO = P('<strong>Publicidade:</strong> os botões abaixo levam ao Mercado Livre por links de afiliado. Se você comprar, o comprenolink.net pode receber uma comissão, sem custo extra para você.')

def produto(cod, serve):
    x = IT[cod]
    fatos = "".join(f'<li style="margin:4px 0">{e(b)}</li>' for b in x["beneficios"])
    return ('<!-- wp:html -->\n<div style="border:1px solid #E5E7EB;border-radius:14px;padding:16px;background:#fff;margin:14px 0">'
            f'<img decoding="async" loading="lazy" src="{e(x["imagem"])}" alt="{e(x["nome"])}" width="300" height="200" style="display:block;margin:0 auto 10px;max-width:100%;width:auto;height:180px;object-fit:contain">'
            f'<p style="font-weight:700;font-size:18px;margin:0 0 6px">{e(x["nome"])}</p><p style="margin:0 0 8px">{serve}</p>'
            f'<ul style="margin:0 0 14px;padding-left:20px">{fatos}</ul>'
            f'<a href="{e(x["link"])}" {REL} style="display:block;background:#0B5FA5;color:#fff!important;border-radius:10px;padding:13px 10px;font-weight:700;text-align:center;text-decoration:none!important">Ver no Mercado Livre</a></div>\n<!-- /wp:html -->')

FAQ_PRECO = H("O preço está na página?", 3) + "\n\n" + P("Não. Preço, frete e estoque mudam com frequência; confira na página do produto antes de comprar.")
def pagina(resumo, passos, prods, faq, cat, catnome, n):
    b = [AVISO, P("<strong>Resposta rápida:</strong> " + resumo), H("O que conferir antes de comprar"), L(passos), H("Opções que selecionamos")]
    b += [produto(c, s) for c, s in prods]
    b += [H("Perguntas frequentes")] + [H(q, 3) + "\n\n" + P(r) for q, r in faq] + [FAQ_PRECO]
    b.append(P(f'Veja também: categoria <a href="{S}/{cat}/">{catnome}</a> e o <a href="{S}/melhores-produtos-mercado-livre-2026/#item-{n}">guia completo de produtos</a>.'))
    return "\n\n".join(b)

PAG = {}
PAG["como-escolher-furadeira"] = (1315, "Como Escolher Furadeira ou Parafusadeira para Usar em Casa", pagina(
    "pense primeiro no que você vai furar. Parede de tijolo ou concreto pede função de impacto. Para montar móveis e apertar parafusos, impacto não é necessário.",
    ["<strong>A parede:</strong> em tijolo e concreto, a função de impacto faz diferença. Em madeira e móveis, não precisa.",
     "<strong>Com fio ou a bateria:</strong> a bateria dá liberdade para se mover; a de tomada não depende de recarga.",
     "<strong>O kit:</strong> veja no anúncio quais brocas, bits e acessórios acompanham.",
     "<strong>Segurança:</strong> confira se não há cano ou fio atrás da parede e use óculos de proteção."],
    [("2C1ott3", "Para montar móveis e fazer pequenos reparos."), ("2fcpjy9", "Para quem quer furar parede e parafusar com a mesma ferramenta."), ("1XsrMLQ", "Para furar parede perto da tomada.")],
    [("Parafusadeira fura parede?", "Sem a função de impacto, ela sofre em tijolo e não é indicada para concreto. Em madeira, fura bem."),
     ("O que vem no kit?", "Varia em cada anúncio. Confira a lista de peças antes de comprar.")], "ferramentas-e-utilidades", "Ferramentas &amp; Utilidades", 62))
PAG["como-escolher-power-bank"] = (1316, "Como Escolher um Power Bank: Capacidade, Potência e Viagem", pagina(
    "a capacidade (mAh) diz quanta carga ele guarda e a potência (W) diz a que velocidade ele entrega. Só para celular e fone, não precisa de muita potência. Para notebook, precisa de USB-C com potência alta.",
    ["<strong>O que vai carregar:</strong> celular e acessórios pedem pouca potência. Notebook precisa aceitar carga por USB-C.",
     "<strong>Potência total não é por porta:</strong> ela se divide quando há mais de um aparelho ligado. Confira no anúncio quanto cada saída entrega.",
     "<strong>Peso:</strong> quanto maior a capacidade, mais pesado. Veja se vai na mochila ou no bolso.",
     "<strong>Viagem de avião:</strong> power bank vai na bagagem de mão, não na despachada. Confirme a regra com a companhia."],
    [("2iufXhK", "Para quem também quer carregar um notebook compatível com USB-C."), ("19EHDHC", "Para celular, fone e relógio no dia a dia.")],
    [("Quantas cargas 20.000 mAh dão?", "Depende da bateria do celular e das perdas na carga. Em geral, são algumas cargas completas, menos do que a conta direta sugere."),
     ("Carrega notebook?", "Só notebooks que carregam por USB-C e aceitam a potência fornecida. Confira o manual do seu."),
     ("Demora para recarregar o power bank?", "Depende do carregador usado. Um carregador rápido compatível reduz o tempo.")], "tecnologia-e-informatica", "Tecnologia &amp; Informática", 3))
PAG["como-escolher-creatina"] = (1317, "Como Escolher Creatina: o Que Conferir no Rótulo", pagina(
    "confira no rótulo se é creatina monohidratada, quantas doses o pacote rende e quem é o fabricante. Creapure é o nome de uma matéria-prima feita na Alemanha, também monohidratada.",
    ["<strong>Leia o rótulo:</strong> veja o tipo de creatina e se há outros ingredientes misturados.",
     "<strong>Conte as doses:</strong> divida o preço do pacote pela quantidade de doses indicada no rótulo.",
     "<strong>Confira o vendedor:</strong> veja se o anúncio é de loja oficial e se a embalagem vem lacrada.",
     "<strong>Saúde:</strong> quem tem doença nos rins, está grávida, amamenta, tem menos de 18 anos ou usa remédio contínuo deve falar antes com médico ou nutricionista."],
    [("2xfrjBa", "Para quem quer a origem da matéria-prima identificada."), ("26rEGpV", "Para quem prefere pacote grande.")],
    [("O que é Creapure?", "É o nome de uma creatina monohidratada produzida na Alemanha. O nome identifica quem fabrica a matéria-prima."),
     ("Quanto tomar?", "Siga a dose do rótulo ou a orientação do seu nutricionista.")], "esporte-e-fitness", "Esporte &amp; Fitness", 74))

# Página dos vídeos: aviso no começo, 12 em destaque, botão claro
v = raw(1290)
DEST = "2pSbGfR 2AQMZHw 2uX3fjy 2xfrjBa 18RJUMK 2d36fzn 2uZY1nW 1rFgDyC 1pFE21t 31LZ7dc 31GNnKP 32p5Qom".split()
cards = {m.group(1): m.group(0) for m in re.finditer(r'<a class="c" href="https://meli\.la/(\w+)".*?</a>', v, re.S)}
assert len(cards) == 108 and all(c in cards for c in DEST)
bloco12 = '<div class="d12"><p class="h">12 para começar</p><div class="g">' + "".join(cards[c].replace('class="c"', 'class="c d"') for c in DEST) + '</div><p class="h">Todos os 108 produtos</p></div>'
v = v.replace('.cnl-viu .z{', '.cnl-viu .h{margin:16px 0 0;color:#fcd34d;font-weight:800;font-size:17px;text-align:center}\n.cnl-viu .z{', 1)
v = v.replace('<p class="t">', '<p class="a" style="margin:4px 0 10px">Links de afiliado do Mercado Livre: posso ganhar uma comissão, sem custo extra para você.</p><p class="t">', 1)
v = re.sub(r'<p class="a">Link de afiliado:.*?</p>', '', v)
v = v.replace('</div><div class="g">', '</div>' + bloco12 + '<div class="g">', 1)
v = v.replace('>Ver produto<', '>Ver no Mercado Livre<')
v = v.replace("c=r.querySelectorAll('a.c')", "c=r.querySelectorAll('a.c:not(.d)'),d=r.querySelector('.d12')", 1).replace("z.style.display=v?'none':'block';", "z.style.display=v?'none':'block';d.style.display=(g||t.length)?'none':'block';", 1)
assert v.count("Ver produto") == 0 and "d=r.querySelector" in v and "d.style.display" in v
PAG["viu-no-video"] = (1290, "Viu no vídeo?", v)

# Início
h = raw(14)
n0 = len(h)
volta = pc.bloco("html", f'<div class="cnl-campanha-home" style="text-align:center;margin:4px 0 22px"><a href="{S}/escola-e-escritorio/?utm_source=site&amp;utm_medium=home&amp;utm_campaign=volta_as_aulas&amp;utm_content=botao_campanha" style="display:inline-block;background:#111827;color:#ffd54a;font-weight:800;font-size:18px;padding:14px 28px;border-radius:12px;text-decoration:none">🎒 Volta às aulas: mochila, estojo e agenda</a></div>')
h = h.replace("<!-- /wp:buttons -->", "<!-- /wp:buttons -->\n\n" + volta, 1)
esc = H("Como escolher antes de comprar").replace('class="wp-block-heading"', 'class="wp-block-heading has-text-align-center"') + "\n\n" + L([
    f'<a href="{S}/como-escolher-furadeira/">Furadeira ou parafusadeira para usar em casa</a>', f'<a href="{S}/como-escolher-power-bank/">Power bank: capacidade, potência e viagem</a>', f'<a href="{S}/como-escolher-creatina/">Creatina: o que conferir no rótulo</a>'])
k = h.index("Por que confiar nas nossas"); k = h.rfind("<!-- wp:heading", 0, k)
h = h[:k] + esc + "\n\n" + h[k:]
h = h.replace("Receba os alertas de Natal e novidades", "Receba os alertas de novidades")
PAG["inicio"] = (14, None, h)

# Categorias (exemplo com 2 delas; as 12 saem do gerador): avisos numa linha só e título com o que a pessoa procura
TIT = {"tecnologia-e-informatica": "Power bank, carregador, notebook e impressora", "audio-e-tv": "Fones, caixas de som, Smart TV e projetor",
       "casa-e-eletrodomesticos": "Air fryer, micro-ondas, panelas e ventilador", "bebe-e-maternidade": "Carrinho, cadeirinha, babá eletrônica e brinquedos",
       "moda-infantil-e-juvenil": "Roupa infantil: pijama, vestido, meias e praia", "casa-cama-e-decoracao": "Toalhas, espelho com LED, tapete e iluminação",
       "ferramentas-e-utilidades": "Furadeira, parafusadeira, lavadora e soquetes", "esporte-e-fitness": "Creatina, whey, halteres e roupa de treino",
       "beleza-e-saude": "Perfume, protetor facial, secador e prancha", "escola-e-escritorio": "Volta às aulas: mochila, estojo, agenda e garrafa",
       "moda-e-viagem": "Mala de bordo, relógio e kit de cuecas", "pet": "Pet: cama lavável e máquina de tosa"}
UMA = (f'<!-- wp:paragraph {{"className":"cnl-aviso"}} -->\n<p class="cnl-aviso" style="font-size:13px;margin:0 0 12px">🔒 Compra, pagamento e entrega no Mercado Livre. Links de afiliado: podemos receber comissão, sem custo extra para você. <a href="{S}/politica-de-privacidade/">Privacidade</a></p>\n<!-- /wp:paragraph -->')
GUIAS = {"esporte-e-fitness": ("como-escolher-creatina", "Como escolher creatina"), "escola-e-escritorio": None}
for slug, pid in (("escola-e-escritorio", 1265), ("esporte-e-fitness", 115)):
    c = raw(pid)
    for cl in ("cnl-aviso", "cnl-confianca", "cnl-verificado"):
        c, q = re.subn(r'<!-- wp:paragraph \{"className":"%s"\} -->\n.*?<!-- /wp:paragraph -->\n*' % cl, (lambda m: UMA + "\n\n") if cl == "cnl-aviso" else "", c, count=1, flags=re.S)
        assert q == 1, (slug, cl)
    if GUIAS[slug]:
        c = c.replace(UMA, UMA + "\n\n" + P(f'📖 <a href="{S}/{GUIAS[slug][0]}/">{GUIAS[slug][1]}: o que conferir antes de comprar</a>'), 1)
    PAG[slug] = (pid, TIT[slug], c)

for s, (pid, t, c) in PAG.items():
    open(os.path.join(AQUI, s + "_conteudo.html"), "w", encoding="utf-8", newline="").write(c)

# Páginas locais: mesma moldura do site, sem programas de medição e com links de produto desligados
def casca(u):
    return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "previa"}), timeout=60).read().decode("utf-8")
CI, CP = casca(S + "/"), casca(S + "/esporte-e-fitness/")
COOK = ('<div id="ck" style="position:fixed;left:8px;right:8px;bottom:34px;z-index:99;background:#1f2937;color:#fff;padding:7px 10px;border-radius:8px;font:13px/1.3 Arial;display:flex;gap:8px;align-items:center;max-width:560px;margin:0 auto">'
        '<span style="flex:1">Usamos cookies da Meta para medir visitas. Aceita?</span><button onclick="ck.remove()" style="background:#16a34a;color:#fff;border:0;border-radius:6px;padding:6px 10px">Aceitar</button><button onclick="ck.remove()" style="background:transparent;color:#fff;border:1px solid #9ca3af;border-radius:6px;padding:6px 10px">Recusar</button></div>')
nomes = []
for s, (pid, t, c) in PAG.items():
    pag = CI if s == "inicio" else CP
    m = re.search(r'(<div class="single-entry-summary">)(.*?)(</div>\s*<div id="comments")', pag, re.S)
    a, b = pag[:m.start(2)], pag[m.end(2):]
    tira = lambda z: re.sub(r"<noscript>.*?</noscript>", "", re.sub(r"<script\b.*?</script>", "", z, flags=re.S), flags=re.S)
    if s != "viu-no-video":
        c = tira(c)
    c = c.replace('[fluentform id="4"]', '<p><em>(formulário de e-mail, sem mudança)</em></p>')
    p = tira(a) + pc.renderiza(c) + tira(b)
    if t:
        p = re.sub(r'(<h1 class="single-title[^>]*>).*?(</h1>)', lambda q: q.group(1) + e(t) + q.group(2), p, count=1, flags=re.S)
    p = p.replace(">Presentes de Natal</a>", ">Volta às aulas</a>")
    p = re.sub(r'<div id="cnl-aviso".*?</div>', "", p, flags=re.S)
    p = re.sub(r'href="https://meli\.la/\w+"', 'href="#" onclick="return false"', p).replace('target="_blank"', "")
    p = re.sub(r'href="https://comprenolink\.net/([\w-]*)/?[^"]*"', lambda q: f'href="{(q.group(1) or "inicio")}.html"' if (q.group(1) or "inicio") in PAG else ('href="#" onclick="return false"' if "wp-content" not in q.group(0) and "wp-includes" not in q.group(0) else q.group(0)), p)
    p = re.sub(r"<title>.*?</title>", f"<title>PRÉVIA {e(t or 'Início')}</title>", p, count=1, flags=re.S)
    p = p.replace("</body>", COOK + '<div style="position:fixed;bottom:0;left:0;right:0;background:#b00020;color:#fff;text-align:center;padding:4px;font:600 12px Arial;z-index:9999">PRÉVIA: nada publicado. Botões de produto desligados.</div></body>')
    open(os.path.join(AQUI, s + ".html"), "w", encoding="utf-8").write(p)
    nomes.append((s, t or "Início"))
print(nomes)
print("comparacao restante:", {s: re.findall(r"(?i)comparativo|compare |melhor|mais vendido|líder|R\$", re.sub("<[^>]+>", " ", c)) for s, (_, _, c) in PAG.items()})
