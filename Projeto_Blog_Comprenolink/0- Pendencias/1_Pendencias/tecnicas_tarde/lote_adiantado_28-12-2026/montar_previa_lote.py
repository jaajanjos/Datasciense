# Prévia do lote adiantado (dono, 28/12/2026: "adiantar tudo que for possível hoje"). Não publica nada.
import sys, os, re, urllib.request
sys.dont_write_bytecode = True
sys.path.insert(0, r"D:\Projeto_Blog_Comprenolink\Gestao_Anuncios_Blog\1_PROGRAMAS\Blog_WordPress")
import publicar_categorias as pc
AQUI = os.path.dirname(os.path.abspath(__file__))
base = open(os.path.join(AQUI, "..", "lote_vendas_29-12-2026", "montar_previa_vendas.py"), encoding="utf-8").read()
exec(compile(base[:base.index("PAG = {}")].replace("AQUI = os.path.dirname(os.path.abspath(__file__))", ""), "funcoes", "exec"))
F = lambda cod, xs: IT[cod].update(beneficios=xs)
F("1sD9vaN", ["80 W RMS", "Até 10 h de bateria, segundo o anúncio", "Resistência IPX6", "2,6 kg e 33,8 cm de largura"])
F("1djNAJv", ["300 W RMS na ficha do anúncio (o título diz 350 W)", "Entradas USB, cartão, auxiliar e microfone", "Com bateria; o anúncio traz durações diferentes, confirme com o vendedor", "Não é à prova d'água"])
F("29ypLYo", ["1600 W RMS, segundo o anúncio", "Woofer de 10 polegadas", "Bluetooth, USB e rádio FM", "Funciona só na tomada, 127/220 V", "75 cm de altura e 10,5 kg"])
F("31GNnKP", ["24 litros, com 4 bolsos e lugar para garrafa", "42 x 31 x 16 cm", "Pesa 800 g vazia", "Cabe notebook de até 15,6 polegadas", "Náilon e PVC, impermeável segundo o anúncio"])
F("1rFgDyC", ["Expande de 30 para 42 litros, segundo o anúncio", "Compartimento para notebook", "Entrada USB externa", "Pesa 1 kg vazia", "Não tem bolso para garrafa"])
PAG = {}
PAG["como-escolher-caixa-de-som"] = ("Como Escolher Caixa de Som: Potência, Bateria e Água",
  "Como escolher caixa de som: watts RMS, bateria ou tomada, o que significa IPX6 e IPX7, peso e entradas para microfone e USB.", pagina(
    "decida primeiro onde vai usar. Para levar por aí, olhe bateria, peso e resistência à água. Para festa em casa, olhe a potência RMS, as entradas e se há tomada por perto.",
    ["<strong>Potência:</strong> procure o número em watts RMS, que mostra o uso contínuo. Potência de pico ou PMPO é bem maior e não serve de base.",
     "<strong>Bateria ou tomada:</strong> torres de som costumam funcionar só na tomada. Nas portáteis, veja quantas horas o anúncio informa; volume alto gasta mais.",
     "<strong>Água:</strong> IPX6 aguenta jatos de água, mas não mergulho. IPX7 aguenta até 1 metro por 30 minutos. Sem código IP, mantenha longe da água.",
     "<strong>Peso e tamanho:</strong> confira na ficha se dá para carregar sem ajuda.",
     "<strong>Entradas:</strong> para karaokê, veja se tem entrada de microfone. Para tocar sem celular, USB ou cartão."],
    [("1sD9vaN", "Para levar a passeios e churrascos."), ("1djNAJv", "Para festa em casa, com microfone e controle remoto."), ("29ypLYo", "Para som alto em lugar fixo, perto da tomada.")],
    [("Quantos watts são suficientes?", "Depende do lugar. Para um quarto, poucos watts RMS já bastam. Para área aberta ou festa, procure mais potência. Watts altos não garantem som de qualidade; leia as avaliações."),
     ("Caixa IPX6 pode cair na piscina?", "Não. IPX6 é proteção contra jatos de água. Para risco de mergulho, procure IPX7 ou IP67."),
     ("Posso ligar duas caixas juntas?", "Só se o modelo tiver essa função, chamada de TWS em muitos anúncios. Em geral, as duas precisam ser do mesmo modelo.")],
    "audio-e-tv", "Áudio &amp; TV", 12))
PAG["como-escolher-mochila-escolar"] = ("Como Escolher Mochila Escolar: Peso, Tamanho e Alças",
  "Como escolher mochila escolar: limite de 10% do peso da criança, tamanho certo, alças largas, bolsos e espaço para notebook.", pagina(
    "a mochila cheia não deve passar de 10% do peso da criança. Escolha um modelo leve, do tamanho das costas, com duas alças largas e acolchoadas.",
    ["<strong>Peso:</strong> uma criança de 30 kg deve levar no máximo 3 kg, já contando a mochila. Por isso, veja quanto ela pesa vazia.",
     "<strong>Alças:</strong> prefira largas, com pelo menos 4 cm, acolchoadas e com regulagem. Use sempre as duas.",
     "<strong>Tamanho:</strong> meça as costas e compare com a altura informada no anúncio. Mochila grande demais convida a levar peso extra.",
     "<strong>Divisões:</strong> coloque o que é mais pesado perto das costas. Bolso para garrafa evita molhar os cadernos.",
     "<strong>Chuva:</strong> confira se o anúncio diz impermeável ou só resistente à água."],
    [("31GNnKP", "Para levar material escolar e notebook. O anúncio é de modelo feminino."), ("1rFgDyC", "Para faculdade, trabalho e viagem. O anúncio indica para adultos.")],
    [("Qual o peso máximo da mochila?", "Ortopedistas recomendam até 10% do peso da criança. Se passar disso, vale separar o material por dia."),
     ("Quantos litros precisa ter?", "Depende do material. Junte cadernos, estojo, garrafa e lanche e compare com as medidas do anúncio."),
     ("Mochila com rodinhas é melhor?", "Ela tira o peso das costas, mas é mais pesada para subir escadas. Veja o caminho até a escola e se há escada.")],
    "escola-e-escritorio", "Escola &amp; Escritório", 93))
MUDA = [("Guia de produtos", "Caixa Philco: “Até 15 h de bateria”", "“Entradas USB, cartão e microfone”", "A ficha do anúncio diz 4 h; o texto diz 15 h"),
        ("Guia de produtos e página do vídeo", "“Andador Infantil Musical Educativo 3 em 1”", "“Andador infantil musical educativo”", "A ficha diz que não é 3 em 1"),
        ("Guia de produtos", "Fatos do andador: “3 em 1”, “apoio para os primeiros passos”, “frete grátis”", "“Som, luz e música”; “Quadro mágico e teclado removíveis”; “De 9 meses a 1 ano e meio, segundo o anúncio”; “Usa 2 pilhas AAA, não incluídas”", "Fatos do anúncio que ajudam a decidir"),
        ("Menu e rodapé", "Guia de Produtos 2026 / Melhores Produtos 2026", "Guia de Produtos 2027 / Melhores Produtos 2027", "Ano novo"),
        ("Botão do Início e da página Sobre", "guia de produtos de 2026", "guia de produtos de 2027", "Ano novo"),
        ("12 categorias", "Lista completa de 2026", "Lista completa de 2027", "Ano novo"),
        ("Título do guia, também no Google", "Guia de Produtos do Mercado Livre 2026", "Guia de Produtos do Mercado Livre 2027", "Ano novo; o endereço não muda")]
pag = urllib.request.urlopen(urllib.request.Request(S + "/como-escolher-creatina/", headers={"User-Agent": "previa"}), timeout=60).read().decode("utf-8")
m = re.search(r'(<div class="single-entry-summary">)(.*?)(</div>\s*<div id="comments")', pag, re.S)
tira = lambda z: re.sub(r"<noscript>.*?</noscript>", "", re.sub(r"<script\b.*?</script>", "", z, flags=re.S), flags=re.S)
def monta(tit, corpo, arq):
    p = tira(pag[:m.start(2)]) + corpo + tira(pag[m.end(2):])
    p = re.sub(r'(<h1 class="single-title[^>]*>).*?(</h1>)', lambda q: q.group(1) + tit + q.group(2), p, count=1, flags=re.S)
    p = re.sub(r'<div id="cnl-aviso".*?</div>', "", p, flags=re.S)
    p = re.sub(r'href="https://meli\.la/\w+"', 'href="#" onclick="return false"', p).replace('target="_blank"', "")
    p = re.sub(r"<title>.*?</title>", f"<title>PRÉVIA {tit}</title>", p, count=1, flags=re.S)
    p = p.replace("</body>", '<div style="position:fixed;bottom:0;left:0;right:0;background:#b00020;color:#fff;text-align:center;padding:4px;font:600 12px Arial;z-index:9999">PRÉVIA: nada publicado. Botões de produto desligados.</div></body>')
    open(os.path.join(AQUI, arq), "w", encoding="utf-8").write(p)
tudo = '<h2>Parte 1 de 3: textos que mudam</h2>' + "".join(f'<div style="border:1px solid #E5E7EB;border-radius:12px;padding:12px 14px;margin:10px 0"><p style="margin:0 0 6px"><strong>{o}</strong></p><p style="margin:0 0 4px;color:#b00020">Antes: {a}</p><p style="margin:0 0 4px;color:#166534">Depois: {d}</p><p style="margin:0;font-size:14px">Por quê: {q}</p></div>' for o, a, d, q in MUDA)
for k, (s, (t, meta, c)) in enumerate(PAG.items(), 2):
    open(os.path.join(AQUI, s + "_conteudo.html"), "w", encoding="utf-8", newline="").write(c)
    open(os.path.join(AQUI, s + "_meta.txt"), "w", encoding="utf-8").write(t + "\n" + meta)
    tudo += f'<hr style="margin:40px 0;border:0;border-top:6px solid #ffd54a"><h2>Parte {k} de 3: página nova</h2><p style="font-size:26px;font-weight:800;line-height:1.2">{t}</p>' + pc.renderiza(c)
    print(s, len(t), len(meta), re.findall(r"meli\.la/\w+", c), re.findall(r"(?i)R\$|mais vendid|líder|garantid", re.sub("<[^>]+>", " ", c)))
monta("Prévia: o que vai mudar hoje", tudo, "ABRIR_PREVIA_LOTE.html")
