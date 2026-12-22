# -*- coding: utf-8 -*-
"""Lote SMART 22/12/2026: monta 3 paginas de decisao + previas + Stories. Nao publica (com --rascunho cria/atualiza RASCUNHO no WordPress)."""
import sys, os, re, html, json
AQUI=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,r"D:\Projeto_Blog_Comprenolink\Gestao_Anuncios_Blog\1_PROGRAMAS\Blog_WordPress")
import gerenciar_blog as g
cfg=g.carregar_config(); guia=g.baixar_pagina(cfg)
IT={}
for x in g.itens(guia.conteudo):
    d=x if isinstance(x,dict) else g.ler_item(x); IT[d["n"]]=d
e=lambda t: html.escape(t,quote=True)
SITE="https://comprenolink.net"; GUIA=SITE+"/melhores-produtos-mercado-livre-2026/"
def P(t): return f"<!-- wp:paragraph -->\n<p>{t}</p>\n<!-- /wp:paragraph -->"
def H(t,n=2): return f'<!-- wp:heading {{"level":{n}}} -->\n<h{n} class="wp-block-heading">{t}</h{n}>\n<!-- /wp:heading -->'
def U(xs): return '<!-- wp:list -->\n<ul class="wp-block-list">'+"\n".join(f"<!-- wp:list-item -->\n<li>{x}</li>\n<!-- /wp:list-item -->" for x in xs)+"</ul>\n<!-- /wp:list -->"
REL='target="_blank" rel="sponsored nofollow noopener"'
def tabela(cab,linhas):
    return ("<!-- wp:table -->\n<figure class=\"wp-block-table\"><table><thead><tr>"+"".join(f"<th>{c}</th>" for c in cab)+"</tr></thead><tbody>"
        +"".join("<tr>"+"".join(f"<td>{c}</td>" for c in l)+"</tr>" for l in linhas)+"</tbody></table></figure>\n<!-- /wp:table -->")
def cartao(n,nome,selos):
    d=IT[n]; w,h,_=g.dimensoes_imagem(d["imagem"]); s=""
    if selos:
        s='<p style="margin:0 0 10px">'+" ".join(f'<span style="display:inline-block;background:#E8F5E9;color:#1B5E20;border-radius:8px;padding:3px 10px;font-size:13px;font-weight:700">{x}</span>' for x in selos)+'<br><small style="color:#6B7280">Visto no anúncio em 22/12/2026. Pode mudar conforme o CEP.</small></p>'
    c=(f'<div style="border:1px solid #E5E7EB;border-radius:14px;padding:16px;margin:14px 0;text-align:center;background:#fff">'
       f'<a href="{e(d["link"])}" {REL}><img decoding="async" loading="lazy" src="{e(d["imagem"])}" alt="{e(nome)}" width="{w}" height="{h}" style="max-width:220px;height:auto"></a>'
       f'<p style="font-weight:700;margin:10px 0">{e(nome)}</p>{s}'
       f'<a href="{e(d["link"])}" {REL} style="display:inline-block;background:#0B5FA5;color:#fff!important;border-radius:10px;padding:12px 18px;font-weight:700;text-decoration:none!important">Ver preço e frete no Mercado Livre</a></div>')
    return f"<!-- wp:html -->\n{c}\n<!-- /wp:html -->"
AVISO=P("<strong>Publicidade:</strong> esta página tem links de afiliado. Se você comprar por eles, o comprenolink.net pode receber uma comissão, sem custo extra para você.")
def fim(cat,slug,n): return "\n\n".join([H("O preço está na página?",3),P("Não. Preço, frete e estoque mudam com frequência; confira na página do produto antes de comprar."),
    P(f'Veja também: categoria <a href="{SITE}/{slug}/">{cat}</a> e o <a href="{GUIA}#item-{n}">guia completo de produtos</a>.'),
    P("<em>Publicidade • Contém links de afiliado: posso receber comissão sem custo extra para você.</em>")])
def faq(qs): return "\n\n".join([H("Perguntas frequentes")]+[H(q,3)+"\n\n"+P(a) for q,a in qs])
PAG=[]
PAG.append(dict(slug="whey-ou-creatina",titulo="Whey ou Creatina: Qual Comprar Primeiro para o Seu Treino",
 meta="Whey ou creatina? Entenda para que serve cada um, quem precisa de qual e veja duas opções do nosso guia, lado a lado.",
 story=("Whey ou creatina?","Qual comprar primeiro para o seu treino",18,44,"Creatina","Kit com whey"),
 corpo=[AVISO,P("<strong>Resposta rápida:</strong> se você já come proteína suficiente nas refeições, comece pela creatina. Se é difícil bater a proteína do dia só com comida, comece pelo whey. Um não substitui o outro."),
 H("Comparativo rápido"),tabela(["","Creatina","Whey"],[["O que é","Composto que ajuda na energia dos esforços curtos e intensos","Proteína do leite em pó"],["Para que serve","Apoiar força e desempenho na musculação","Completar a proteína do dia"],["Como se usa","Todo dia, em dose pequena","Quando falta proteína nas refeições"],["Indicado para","Quem já treina com regularidade","Quem tem rotina corrida ou come pouca proteína"]]),
 H("Como decidir"),U(["<strong>Olhe o prato primeiro:</strong> ovos, carnes, leite, feijão e iogurte já dão proteína. Se isso falta no seu dia, o whey ajuda.","<strong>Olhe o treino:</strong> a creatina faz sentido para quem treina com regularidade. Ela age pelo uso diário, não por uma dose isolada.","<strong>Lactose:</strong> o whey concentrado tem lactose. Quem tem intolerância deve conferir o rótulo; a creatina pura não tem.","<strong>Saúde:</strong> se você tem doença nos rins, está grávida, amamenta, tem menos de 18 anos ou toma remédio de uso contínuo, fale antes com médico ou nutricionista."]),
 H("Creatina Dux Creapure 300 g"),P("Creatina monohidratada Creapure, sem sabor, em pote de 300 g. Mistura em água, suco ou vitamina."),cartao(18,"Creatina Dux Creapure 300 g, sem sabor",["Frete grátis"]),U(["<strong>Ponto forte:</strong> só creatina, sem sabor, combina com qualquer bebida.","<strong>Bom saber:</strong> quem não gosta de pó pode comparar com a versão em goma na página <a href=\""+SITE+"/creatina-goma-ou-po/\">creatina em goma ou em pó</a>."]),
 H("Kit Bodybuilders: whey 2 kg, creatina, BCAA e coqueteleira"),P("O anúncio reúne um pote de 2 kg sabor baunilha, creatina de 100 g, BCAA de 100 g e coqueteleira."),cartao(44,"Kit Bodybuilders com whey 2 kg baunilha",["Full","Frete grátis"]),U(["<strong>Ponto forte:</strong> junta whey e creatina numa compra só.","<strong>Bom saber:</strong> o anúncio tem mais de uma opção de conteúdo. Confira a opção marcada e a tabela nutricional, principalmente a proteína por porção."]),
 H("Qual escolher?"),U(["<strong>Já come proteína suficiente e treina:</strong> creatina.","<strong>Falta proteína no dia a dia:</strong> whey.","<strong>Quer testar os dois de uma vez:</strong> o kit."]),
 faq([("Posso tomar whey e creatina juntos?","Sim, pessoas saudáveis costumam usar os dois, inclusive na mesma bebida. Siga a dose do rótulo."),("Whey ou creatina emagrece?","Nenhum dos dois emagrece sozinho. O resultado depende da alimentação e do treino como um todo."),("A creatina faz inchar?","Ela pode aumentar um pouco a água dentro dos músculos, e o peso na balança pode subir no começo.")]),fim("Esporte &amp; Fitness","esporte-e-fitness",18)]))
PAG.append(dict(slug="tablet-ou-notebook-para-estudar",titulo="Tablet ou Notebook para Estudar: Qual Escolher em 2027",
 meta="Tablet ou notebook para estudar? Compare digitação, leitura, programas e transporte e veja duas opções do nosso guia.",
 story=("Tablet ou notebook?","Qual escolher para estudar",171,173,"Tablet","Notebook"),
 corpo=[AVISO,P("<strong>Resposta rápida:</strong> para escrever trabalhos, usar planilhas e programas do curso, escolha o notebook. Para ler PDF, ver aula e carregar pouco peso, o tablet resolve."),
 H("Comparativo rápido"),tabela(["","Tablet","Notebook"],[["Escrever textos longos","Melhora com teclado à parte","Teclado completo já incluso"],["Ler PDF e assistir aula","Leve e fácil de segurar","Funciona bem, mas pesa mais"],["Programas do curso","Só aplicativos de celular e tablet","Programas completos de computador"],["Levar na mochila","Ocupa pouco espaço","Pede compartimento próprio"]]),
 H("Como decidir"),U(["<strong>Veja a lista de programas do curso:</strong> engenharia, arquitetura, design e programação costumam pedir programas de computador. Aí o notebook é o caminho.","<strong>Pense no que você mais faz:</strong> digitar pede notebook; ler, marcar texto e assistir pede tablet.","<strong>Concurso e EAD:</strong> para videoaula e PDF o tablet atende; para redação e simulados longos, o teclado faz falta.","<strong>Some os acessórios:</strong> teclado, caneta e capa do tablet podem ser vendidos à parte. Confira o que vem na caixa."]),
 H("Tablet Samsung Galaxy Tab A11+ 11″"),P("Tela de 11 polegadas, 128 GB de espaço, 6 GB de RAM e Android 16, com conexão Wi-Fi."),cartao(171,"Tablet Samsung Galaxy Tab A11+ 128 GB, 6 GB de RAM",["Full","Frete grátis"]),U(["<strong>Ponto forte:</strong> tela grande para PDF e videoaula.","<strong>Bom saber:</strong> esta versão é só Wi-Fi. Fora de casa, vai precisar de rede ou do celular como roteador."]),
 H("Notebook ASUS Vivobook 15 Core i5"),P("Intel Core i5 de 13ª geração, 8 GB de RAM, SSD de 512 GB e tela Full HD de 15,6 polegadas."),cartao(173,"Notebook ASUS Vivobook 15, Core i5, 8 GB, SSD 512 GB",["Frete grátis"]),U(["<strong>Ponto forte:</strong> roda programas de computador e tem espaço para os arquivos do curso.","<strong>Bom saber:</strong> confira no anúncio qual sistema vem instalado antes de comprar."]),
 H("Qual escolher?"),U(["<strong>Faculdade com muitos trabalhos escritos:</strong> notebook.","<strong>Leitura, videoaula e revisão:</strong> tablet.","<strong>Só pode comprar um e está em dúvida:</strong> notebook, porque faz quase tudo que o tablet faz."]),
 faq([("Tablet substitui notebook na faculdade?","Depende do curso. Para ler e assistir, sim. Para programas específicos e textos longos, costuma fazer falta o computador."),("8 GB de RAM bastam para estudar?","Para navegador, textos, planilhas e videoaula, sim. Programas pesados de 3D ou edição pedem mais."),("Dá para usar teclado no tablet?","Sim, há teclados Bluetooth. Confira a compatibilidade com o modelo.")]),fim("Tecnologia &amp; Informática","tecnologia-e-informatica",171)]))
PAG.append(dict(slug="monitor-24-ou-27-polegadas",titulo="Monitor 24 ou 27 Polegadas: Qual Tamanho Escolher",
 meta="Monitor 24 ou 27 polegadas? Veja a distância certa, a nitidez em Full HD e duas opções do nosso guia para jogo e trabalho.",
 story=("Monitor 24 ou 27?","Qual tamanho cabe na sua mesa",14,78,"24 polegadas","27 polegadas"),
 corpo=[AVISO,P("<strong>Resposta rápida:</strong> mesa rasa e olhos perto da tela pedem 24 polegadas. Mesa funda, filmes e duas janelas lado a lado pedem 27."),
 H("Comparativo rápido"),tabela(["","24 polegadas (23,8″)","27 polegadas"],[["Distância confortável","Cerca de 50 a 70 cm","Cerca de 70 a 90 cm"],["Nitidez em Full HD","Mais nítido: cerca de 93 pontos por polegada","Menos nítido: cerca de 82 pontos por polegada"],["Jogos competitivos","A tela inteira cabe no olhar","Pede mais movimento dos olhos"],["Filmes e trabalho","Atende bem uma janela por vez","Mais conforto com duas janelas"]]),
 H("Como decidir"),U(["<strong>Meça a mesa:</strong> do encosto da cadeira até a parede. Com menos de 60 cm de profundidade, o de 24 fica mais confortável.","<strong>Full HD em 27:</strong> de perto, letras pequenas parecem menos definidas. Mais longe, a diferença some.","<strong>Conexão:</strong> os dois modelos abaixo usam HDMI. Confira a saída do seu computador.","<strong>100 Hz:</strong> os dois têm 100 Hz, mais fluidos que os 60 Hz comuns."]),
 H("Monitor AOC 23,8″ 24B30HM2"),P("Full HD, 100 Hz, tempo de resposta de 1 ms, painel VA e entrada HDMI."),cartao(14,"Monitor AOC 23,8″ 100 Hz 24B30HM2",["Frete grátis"]),U(["<strong>Ponto forte:</strong> imagem nítida em mesa pequena.","<strong>Bom saber:</strong> painel VA tem preto mais escuro; a cor pode mudar um pouco vista de lado."]),
 H("Monitor LG 27″ 27MS500"),P("Full HD, 100 Hz, painel IPS e duas entradas HDMI."),cartao(78,"Monitor LG 27″ IPS 100 Hz 27MS500",["Full","Frete grátis"]),U(["<strong>Ponto forte:</strong> tela maior, cor estável de lado e duas entradas HDMI para ligar computador e videogame.","<strong>Bom saber:</strong> em Full HD, prefira usar a partir de 70 cm de distância."]),
 H("Qual escolher?"),U(["<strong>Mesa pequena ou jogo de tiro:</strong> 24 polegadas.","<strong>Filmes, séries e duas janelas:</strong> 27 polegadas.","<strong>Computador e videogame na mesma tela:</strong> o de 27, pelas duas entradas HDMI."]),
 faq([("Monitor de 27 em Full HD fica ruim?","Não, mas de muito perto dá para notar os pontos da imagem. A partir de 70 cm incomoda menos."),("24 polegadas serve para trabalhar?","Sim. Para textos, planilhas e reuniões uma janela por vez, atende bem."),("Preciso de placa de vídeo para 100 Hz?","Para trabalho e vídeos, a maioria dos computadores recentes atende. Em jogos, depende da placa.")]),fim("Tecnologia &amp; Informática","tecnologia-e-informatica",78)]))
PROIB=re.compile(r"R\$|mais vendid|\bmelhor(?!a )|(?<!mercado)l[ií]der|garantid|oferta",re.I)
ok=True
for p in PAG:
    p["conteudo"]="\n\n".join(p["corpo"]); t=html.unescape(re.sub(r"<[^>]+>"," ",p["conteudo"]))+p["titulo"]+p["meta"]
    m=PROIB.findall(t); ok&=not m
    print(p["slug"],"palavras",len(t.split()),"| titulo",len(p["titulo"]),"| descricao",len(p["meta"]),"| proibidas",m)
    open(os.path.join(AQUI,p["slug"]+"_conteudo.html"),"w",encoding="utf-8").write(p["conteudo"])
    open(os.path.join(AQUI,"PREVIA_"+p["slug"]+".html"),"w",encoding="utf-8").write('<!doctype html><html lang="pt-BR"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>'+p["titulo"]+'</title><style>body{font-family:Arial;max-width:760px;margin:20px auto;padding:0 14px;line-height:1.55;color:#1F2A44}table{border-collapse:collapse;width:100%}td,th{border:1px solid #ddd;padding:8px;text-align:left}figure{margin:0;overflow-x:auto}</style><p style="background:#FFF3B0;padding:8px">PRÉVIA: ainda não publicada. <a href="ABRIR_PREVIA_DO_LOTE.html">Voltar ao lote</a></p><h1>'+p["titulo"]+"</h1>"+p["conteudo"])
if not ok: sys.exit("PALAVRA PROIBIDA: nada mais foi feito")
if "--stories" in sys.argv:
    F=r"D:\Projeto_Blog_Comprenolink\Planejamentos\Andamento\Divugação_WhastsApp_Instagram\_fonte"
    sys.path.insert(0,F); os.chdir(F)
    from PIL import Image,ImageDraw; import gerar_reels_novo as r
    for p in PAG:
        a,b,n1,n2,l1,l2=p["story"]; img=Image.new("RGB",(r.W,r.H),r.ESCURO); d=r.topo(img)
        r.gr.texto_centro(d,320,a,r.fonte("arialbd.ttf",88),r.AMARELO,larg=r.W-160)
        r.gr.texto_centro(d,470,b,r.fonte("arial.ttf",50),r.CARTAO,larg=r.W-200)
        for k,(n,l) in enumerate(((n1,l1),(n2,l2))):
            x0=60+k*490; d.rounded_rectangle([x0,640,x0+470,1240],radius=36,fill=r.CARTAO)
            f=r.recorta(r.foto(IT[n])); f.thumbnail((410,440)); img.paste(f,(x0+(470-f.width)//2,665+(440-f.height)//2))
            d.text((x0+235,1180),l,font=r.fonte("arialbd.ttf",44),fill=r.TEXTO,anchor="mm")
        d.text((r.W/2,1370),"Compare antes de escolher",font=r.fonte("arialbd.ttf",56),fill=r.CARTAO,anchor="mm")
        d.text((r.W/2,1480),"comprenolink.net  •  link no perfil",font=r.fonte("arialbd.ttf",48),fill=r.AMARELO,anchor="mm")
        d.text((r.W/2,1600),"Link de afiliado: posso ganhar comissão,",font=r.fonte("arial.ttf",34),fill=r.BORDA,anchor="mm")
        d.text((r.W/2,1645),"sem custo extra para você.",font=r.fonte("arial.ttf",34),fill=r.BORDA,anchor="mm")
        img.save(os.path.join(AQUI,"STORY_"+p["slug"]+".jpg"),quality=92)
    lin="".join(f'<h2>{p["titulo"]}</h2><p><a href="PREVIA_{p["slug"]}.html">Abrir a página</a></p><img src="STORY_{p["slug"]}.jpg" width="240">' for p in PAG)
    open(os.path.join(AQUI,"ABRIR_PREVIA_DO_LOTE.html"),"w",encoding="utf-8").write('<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>Prévia do lote</title><body style="font-family:Arial;max-width:760px;margin:20px auto;padding:0 14px"><h1>Lote SMART: 3 páginas + 3 Stories</h1><p>Nada disto está publicado. Falta o seu "pode".</p>'+lin)
    open(os.path.join(AQUI,"LEGENDAS_STORIES.txt"),"w",encoding="utf-8").write("\n\n".join(f'{p["story"][0]} {p["story"][1]}.\nLink de afiliado.\ncomprenolink.net' for p in PAG))
if "--rascunho" in sys.argv:
    for p in PAG:
        ach=g.requisitar(cfg,"GET",f"/wp-json/wp/v2/pages?slug={p['slug']}&status=publish,draft&context=edit")
        if ach and ach[0]["status"]!="draft": sys.exit("ja publicada: "+p["slug"])
        r_=g.requisitar(cfg,"POST","/wp-json/wp/v2/pages"+(f"/{ach[0]['id']}" if ach else ""),{"title":p["titulo"],"slug":p["slug"],"content":p["conteudo"],"status":"draft","comment_status":"closed","aioseo_meta_data":{"description":p["meta"]}})
        v=g.requisitar(cfg,"GET",f"/wp-json/wp/v2/pages/{r_['id']}?context=edit")
        print("rascunho",v["id"],v["status"],v["slug"],"conteudo igual:",v["content"]["raw"].strip()==p["conteudo"].strip(),"| descricao:",bool((v.get("aioseo_meta_data") or {}).get("description")))
