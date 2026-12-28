# Prévia da página "Como escolher air fryer" (dono pediu para hoje, 28/12/2026). Não publica nada.
import sys, os, re, urllib.request
sys.dont_write_bytecode = True
sys.path.insert(0, r"D:\Projeto_Blog_Comprenolink\Gestao_Anuncios_Blog\1_PROGRAMAS\Blog_WordPress")
import publicar_categorias as pc
AQUI = os.path.dirname(os.path.abspath(__file__))
# Reaproveita as funções do lote anterior (só o trecho de funções, antes das páginas)
base = open(os.path.join(AQUI, "..", "lote_vendas_29-12-2026", "montar_previa_vendas.py"), encoding="utf-8").read()
exec(compile(base[:base.index("PAG = {}")].replace("AQUI = os.path.dirname(os.path.abspath(__file__))", ""), "funcoes", "exec"))
IT["2pzB7H1"]["beneficios"] = ["6 litros, com um cesto", "1900 W, em 127 V ou 220 V (escolha no anúncio)", "Temperatura de 80 a 200 °C", "34,2 cm de largura, 42,6 cm de comprimento e 32,8 cm de altura"]
SLUG, TIT = "como-escolher-air-fryer", "Como Escolher Air Fryer: Tamanho, Tomada e Limpeza"
META = "Como escolher air fryer: quantos litros para a sua casa, voltagem e tomada certas, espaço na bancada e limpeza do cesto."
CORPO = pagina(
    "escolha pelo número de pessoas, pela tomada e pelo espaço na bancada. Para uma ou duas pessoas, 3 a 4 litros costumam bastar. Para quatro pessoas, procure de 4 a 5 litros ou mais.",
    ["<strong>Tamanho:</strong> o ar precisa circular em volta da comida. Com o cesto cheio demais, ela demora mais e doura menos.",
     "<strong>Voltagem:</strong> muitos modelos são vendidos em 127 V ou em 220 V, não nas duas. Veja se a sua tomada é 127 V ou 220 V antes de escolher no anúncio.",
     "<strong>Tomada:</strong> um aparelho de 1900 W em 127 V puxa cerca de 15 ampères e pede tomada de 20 A. Não use extensão nem benjamim.",
     "<strong>Espaço:</strong> meça a bancada e deixe folga atrás e dos lados para o ar quente sair. Siga a distância pedida no manual.",
     "<strong>Limpeza:</strong> cesto removível e antiaderente facilita. Lave com esponja macia para não riscar."],
    [("2pzB7H1", "Para família ou para quem quer preparar mais de uma vez só."),
     ("26DP8Bo", "Se o que você mais faz é esquentar e descongelar, o micro-ondas atende melhor do que a air fryer.")],
    [("Fritadeira elétrica e air fryer são a mesma coisa?", "Nem sempre. A air fryer assa com ar quente e usa pouco ou nenhum óleo. Algumas fritadeiras elétricas são de imersão e precisam de óleo. Leia no anúncio se é “sem óleo”."),
     ("Precisa colocar óleo?", "Na maioria das receitas, não. Um fio de óleo ajuda a dourar alimentos frescos, como batata cortada em casa."),
     ("Quantos litros para 4 pessoas?", "Em geral, de 4 a 5 litros. Se você costuma fazer frango inteiro ou porções grandes, prefira 5 litros ou mais."),
     ("Air fryer substitui o forno?", "Para porções pequenas, muitas vezes sim. Para assados grandes ou várias formas, o forno continua melhor.")],
    "casa-e-eletrodomesticos", "Casa &amp; Eletrodomésticos", 21)
open(os.path.join(AQUI, SLUG + "_conteudo.html"), "w", encoding="utf-8", newline="").write(CORPO)
pag = urllib.request.urlopen(urllib.request.Request(S + "/como-escolher-creatina/", headers={"User-Agent": "previa"}), timeout=60).read().decode("utf-8")
m = re.search(r'(<div class="single-entry-summary">)(.*?)(</div>\s*<div id="comments")', pag, re.S)
tira = lambda z: re.sub(r"<noscript>.*?</noscript>", "", re.sub(r"<script\b.*?</script>", "", z, flags=re.S), flags=re.S)
p = tira(pag[:m.start(2)]) + pc.renderiza(CORPO) + tira(pag[m.end(2):])
p = re.sub(r'(<h1 class="single-title[^>]*>).*?(</h1>)', lambda q: q.group(1) + TIT + q.group(2), p, count=1, flags=re.S)
p = re.sub(r'<div id="cnl-aviso".*?</div>', "", p, flags=re.S)
p = re.sub(r'href="https://meli\.la/\w+"', 'href="#" onclick="return false"', p).replace('target="_blank"', "")
p = re.sub(r"<title>.*?</title>", f"<title>PRÉVIA {TIT}</title>", p, count=1, flags=re.S)
p = p.replace("</body>", '<div style="position:fixed;bottom:0;left:0;right:0;background:#b00020;color:#fff;text-align:center;padding:4px;font:600 12px Arial;z-index:9999">PRÉVIA: nada publicado. Botões de produto desligados.</div></body>')
open(os.path.join(AQUI, "ABRIR_PREVIA_AIR_FRYER.html"), "w", encoding="utf-8").write(p)
print(len(CORPO), "links", re.findall(r"meli\.la/\w+", CORPO), "proibidas:", re.findall(r"(?i)R\$|mais vendid|líder|garantid|comparativ", CORPO))
