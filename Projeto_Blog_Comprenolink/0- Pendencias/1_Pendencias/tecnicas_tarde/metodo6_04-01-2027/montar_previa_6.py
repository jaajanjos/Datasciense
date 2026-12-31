# -*- coding: utf-8 -*-
"""Prévia dos 6 primeiros produtos do método de venda (04/01/2027). Só arquivo local: não publica nada.
Fatos lidos nos anúncios do Mercado Livre em 30/12/2026. Sem preço nos textos do blog e dos vídeos.
Uso: python -X utf8 montar_previa_6.py"""
import html
import os

AQUI = os.path.dirname(os.path.abspath(__file__))
IMG = "https://http2.mlstatic.com/"
E = html.escape

P = [
 dict(nome="Mochila grande para notebook", tema="Volta às aulas", img=IMG+"D_NQ_NP_682529-MLB114508614713_072026-O-mochila-viagem-executiva-grande-notebook-feminina-masculina.webp",
  conf="Ativo. Nota 4,9 com 6.547 avaliações. Passa nos 7 critérios.",
  titulo="Mochila expansível: cabe notebook de 17 polegadas?",
  resp="Cabe. O anúncio informa espaço para notebook de até 17,3 polegadas e para tablet de até 15,6.",
  texto=["Ela começa com 30 litros e, abrindo o zíper de expansão, chega a 42 litros. Fechada, mede 45 x 32 x 12 cm. Expandida, passa a 22 cm de profundidade.",
         "Abre por inteiro, como uma mala, e tem alça para prender na mala de rodinhas."],
  bom="Quem leva notebook grande e às vezes viaja com a mesma mochila.",
  ruim="A ficha informa que não há bolso para garrafa. Uma avaliação que elogia a mochila avisa que a costura não parece feita para muito peso todos os dias.",
  dica="Vai de avião? Confira a medida aceita pela companhia antes de expandir.",
  v=[("Cabe notebook de 17 polegadas nesta mochila?", "Notebook entrando no compartimento", "O anúncio diz que sim: até 17,3 polegadas."),
     ("Ela tem 30 litros. Olha quando abre este zíper.", "Mochila fechada, depois expandida", "Vai de 30 para 42 litros."),
     ("Antes de comprar esta mochila, saiba disto.", "Lateral da mochila", "A ficha diz que não tem bolso para garrafa. Se isso importa para você, melhor saber antes.")]),
 dict(nome="Garrafa térmica infantil escolar", tema="Volta às aulas", img=IMG+"D_NQ_NP_934528-MLB123978721619_122026-O-garrafa-termica-infantil-escolar-aco-inox-304-c-alca-pippo.webp",
  conf="Ativo. Nota 4,9 com 1.133 avaliações. Passa nos 7 critérios.",
  titulo="Garrafa térmica infantil de 350 ml: serve para a escola?",
  resp="Serve para quem busca uma garrafa pequena, com canudo e trava. O fabricante informa bebida fria por até 24 horas.",
  texto=["Tem parede dupla de aço inox, canudo e alça de silicone. O fabricante informa que é livre de BPA.",
         "A trava ajuda a evitar que ela abra dentro da mochila."],
  bom="Criança pequena, que precisa de garrafa leve e fácil de segurar.",
  ruim="São 350 ml. Para período integral ou criança maior, talvez seja preciso encher de novo na escola. A alça não sai.",
  dica="O anúncio traz duas medidas de altura, 19 e 21 cm. Confira se cabe na lancheira.",
  v=[("350 ml dá para a manhã inteira na escola?", "Garrafa ao lado de um copo comum", "Para criança pequena, pode dar. No período integral, talvez precise encher de novo."),
     ("Garrafa que abre dentro da mochila? Olha a trava.", "Mão fechando a trava", "Ela tem trava para evitar abertura sem querer."),
     ("Três coisas para olhar na garrafa do seu filho.", "Canudo, trava e alça, um de cada vez", "Material, trava e tamanho. Esta é de inox, tem trava e leva 350 ml.")]),
 dict(nome="Estojo box com divisórias", tema="Volta às aulas", img=IMG+"D_NQ_NP_894608-MLA99157614272_112025-O.webp",
  conf="Ativo. Nota 4,9 com 27.934 avaliações. Passa nos 7 critérios.",
  titulo="Estojo box de 100 lápis: é grande demais para a mochila?",
  resp="Ele mede cerca de 21 x 16 x 8 cm. É quase o tamanho de um caderno pequeno, só que mais alto.",
  texto=["O anúncio informa capacidade para até 100 lápis e canetas, com 24 elásticos para separar o material.",
         "É de poliéster, fecha com zíper e tem alça de mão."],
  bom="Quem usa muitos lápis de cor e canetas e quer ver tudo ao abrir.",
  ruim="Ocupa espaço. Para quem leva só duas canetas e uma borracha, é exagero.",
  dica="Vem vazio: o lápis e as canetas das fotos não acompanham.",
  v=[("Cabem mesmo 100 lápis neste estojo?", "Colocando os lápis, câmera de cima", "O anúncio diz 100. Olha quantos couberam aqui."),
     ("O estojo do seu filho vive bagunçado?", "Estojo aberto, com tudo separado", "Este tem 24 elásticos para prender cada lápis no lugar."),
     ("Este estojo não é para todo mundo.", "Estojo entrando na mochila", "Ele tem 21 por 16 por 8 centímetros. Meça a mochila antes.")]),
 dict(nome="Protetor facial L'Oréal FPS 60", tema="Cuidado pessoal", img=IMG+"D_NQ_NP_614537-MLA99931423657_112025-O.webp",
  conf="Ativo. Nota 4,8 com 6.650 avaliações. Passa nos 7 critérios.",
  titulo="Protetor facial com cor: como acertar o tom?",
  resp="O anúncio é do tom médio, com 40 g. Compradores contam que ele pode ficar um pouco claro em algumas peles.",
  texto=["Tem FPS 60 e foi feito para pele oleosa. O fabricante informa efeito matte por 12 horas e resistência à água.",
         "A linha tem outros tons. Veja a cor escolhida antes de fechar a compra."],
  bom="Quem tem pele oleosa e quer protetor e um pouco de cobertura no mesmo passo.",
  ruim="Só pela tela é difícil acertar o tom, e a cobertura é leve.",
  dica="Reaplique conforme o rótulo. Quem tem alergia ou trata a pele deve falar antes com o dermatologista.",
  v=[("Protetor com cor: e se o tom ficar errado?", "Um pouco no dorso da mão, espalhando", "Este é o tom médio. Compare com o seu antes de escolher."),
     ("Pele oleosa e protetor que brilha?", "Rosto ou mão logo depois de aplicar", "O fabricante informa efeito matte por 12 horas."),
     ("Protetor e base leve no mesmo tubo?", "Tubo na mão e textura", "Ele é FPS 60 e tem cor. A cobertura é leve.")]),
 dict(nome="Creatina Dark Lab 1 kg", tema="Cuidado pessoal", img=IMG+"D_NQ_NP_603981-MLA115262802698_082026-O.webp",
  conf="Ativo. Nota 4,9 com 607.476 avaliações. Passa nos 7 critérios.",
  titulo="Creatina de 1 kg: quanto tempo dura?",
  resp="São 333 porções de 3 g. Com uma porção por dia, dura cerca de 11 meses.",
  texto=["É creatina monohidratada em pó, sem sabor. O preparo informado é de 3 g em 150 ml de água ou outra bebida.",
         "Antes de comprar tanto, veja a validade na embalagem."],
  bom="Quem já usa creatina todo dia e quer comprar poucas vezes no ano.",
  ruim="Um quilo é muito para quem ainda vai experimentar. E o pacote é do tipo envelope: precisa ficar bem fechado.",
  dica="Só para adultos. O anúncio não indica para grávidas nem para quem amamenta, e avisa que pode conter leite, amendoim, soja e ovo. Em dúvida, fale com um profissional de saúde.",
  v=[("Um quilo de creatina dura quanto tempo?", "Pacote na mesa e a medida de 3 g", "São 333 porções. Uma por dia dá uns 11 meses."),
     ("3 gramas é quanto, na prática?", "Medida rasa caindo no copo", "O anúncio indica uma medida rasa em 150 ml de água."),
     ("Não compre 1 kg de creatina sem ver isto.", "Mão mostrando a validade no pacote", "Confira a validade e a lista de alérgicos antes.")]),
 dict(nome="Escova Philco Soft Brush", tema="Cuidado pessoal", img=IMG+"D_NQ_NP_612037-MLA96134249037_102025-O.webp",
  conf="Ativo. Nota 4,8 com 9.344 avaliações. ATENÇÃO: o preço subiu e passou R$ 0,92 do corte de R$ 100. Será conferido de novo em 04/01.",
  titulo="Escova secadora Philco: cuidado com a voltagem",
  resp="Ela não é bivolt. Na hora da compra é preciso escolher a voltagem, então confira a tomada da sua casa antes.",
  texto=["Tem 1200 W, duas temperaturas, ar frio e duas velocidades. O cabo gira e tem 1,8 m.",
         "Uma pessoa de cabelo longo e cheio contou, na avaliação, que levou de 35 a 40 minutos, com o cabelo úmido."],
  bom="Quem quer secar e modelar em casa com um aparelho só.",
  ruim="É grande, com quase 44 cm, e pesa 690 g. Não é prática para levar na bolsa.",
  dica="Tire o excesso de água com a toalha antes de começar.",
  v=[("Errar a voltagem pode queimar a escova.", "Etiqueta da voltagem no aparelho", "Esta não é bivolt. Confira a tomada antes de escolher."),
     ("Quanto tempo leva para secar um cabelo longo?", "Relógio e escova em uso", "Uma avaliação conta de 35 a 40 minutos, com o cabelo úmido."),
     ("Seca e modela ao mesmo tempo?", "Uma mecha antes e depois", "Ela tem duas temperaturas e ar frio para finalizar.")]),
]
CAL = [("Seg 04/01", "Destaque novo no Início e página da mochila", "Seu “pode”"),
       ("Qui 07/01", "Gravar os 2 primeiros vídeos (15 min)", "Produtos que você tem em casa"),
       ("Seg 11/01", "Página da garrafa e 2 vídeos na semana", "Nada"),
       ("Seg 18/01", "Página do estojo, 2 vídeos e 1ª leitura dos números", "Nada"),
       ("Seg 25/01", "Página do protetor e 2 vídeos", "Nada"),
       ("Sex 29/01", "Balanço: manter, mudar ou trocar cada produto", "Decidir junto"),
       ("Seg 01/02", "Página da creatina e 2 vídeos", "Nada"),
       ("Seg 08/02", "Página da escova e 2 vídeos", "Nada"),
       ("Sex 26/02", "Resultado do teste de 8 semanas", "Decidir junto")]


def card(p):
    return (f'<div class="c"><span class="f"><img src="{E(p["img"])}" alt="{E(p["nome"])}"></span>'
            f'<span class="n">{E(p["nome"])}</span><span class="b">Ver no Mercado Livre</span></div>')


def produto(i, p):
    rot = "".join(f'<tr><td>{k}</td><td><b>{E(a)}</b></td><td>{E(b)}</td><td>{E(c)}</td></tr>' for k, (a, b, c) in enumerate(p["v"], 1))
    return (f'<section id="p{i}"><h2>{i}. {E(p["nome"])} <small>{p["tema"]}</small></h2><p class="conf">{E(p["conf"])}</p>'
            f'<h3>Página do blog</h3><article><p class="af">Este blog participa do programa de Afiliados do Mercado Livre. Posso receber comissão se você comprar pelo link, sem custo a mais para você.</p>'
            f'<h4>{E(p["titulo"])}</h4><img class="g" src="{E(p["img"])}" alt="{E(p["nome"])}"><p><b>{E(p["resp"])}</b></p>'
            + "".join(f"<p>{E(t)}</p>" for t in p["texto"]) +
            f'<p><b>Para quem serve:</b> {E(p["bom"])}</p><p><b>Ponto fraco:</b> {E(p["ruim"])}</p><p><b>Antes de comprar:</b> {E(p["dica"])}</p>'
            f'<span class="bt">Ver preço e frete no Mercado Livre</span></article>'
            f'<h3>3 vídeos de 15 a 20 segundos</h3><div class="r"><table><tr><th></th><th>Começo</th><th>O que mostrar</th><th>O que falar</th></tr>{rot}</table></div></section>')


CSS = """body{font:17px/1.5 system-ui,Arial,sans-serif;color:#111827;background:#f3f4f6;margin:0}main{max-width:860px;margin:auto;padding:16px}
section,.cx{background:#fff;border-radius:14px;padding:18px;margin:0 0 18px}h1{font-size:26px}h2{font-size:21px;margin:0 0 8px}h2 small{font-size:14px;color:#4b5563;font-weight:400}
h3{font-size:17px;margin:18px 0 8px}h4{font-size:20px;margin:6px 0}.d{background:#111827;border-radius:14px;padding:12px;display:grid;grid-template-columns:repeat(auto-fill,minmax(130px,1fr));gap:8px}
.c{background:#fff;border-radius:12px;padding:8px;display:flex;flex-direction:column}.f{aspect-ratio:1;display:block}.f img{width:100%;height:100%;object-fit:contain}.n{font-size:14px;font-weight:700;margin:7px 0;flex:1;line-height:1.3}
.b,.bt{background:#fcd34d;border-radius:20px;text-align:center;font-weight:700}.b{font-size:13px;padding:8px}.bt{display:inline-block;padding:11px 20px}article{border:1px solid #d1d5db;border-radius:12px;padding:14px}
.af{font-size:14px;color:#4b5563}.g{display:block;height:200px;max-width:100%;object-fit:contain;margin:8px auto}.conf{background:#ecfdf5;padding:8px 12px;border-radius:8px;font-size:15px}
table{border-collapse:collapse;width:100%;font-size:15px}td,th{border:1px solid #d1d5db;padding:8px;text-align:left;vertical-align:top}.r{overflow-x:auto}.al{background:#fef3c7}"""
linhas = "".join(f"<tr><td>{a}</td><td>{E(b)}</td><td>{E(c)}</td></tr>" for a, b, c in CAL)
doc = f"""<!doctype html><html lang="pt-BR"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Prévia dos 6 produtos</title><style>{CSS}</style><main>
<h1>Prévia: 6 produtos, 6 páginas e 18 vídeos</h1><p>Nada disto está no ar. Os botões estão desligados. Os dados foram lidos nos anúncios em 30/12/2026.</p>
<div class="cx"><h2>1º passo: destaque no Início</h2><p>Os 12 produtos de hoje dão lugar a estes 6. Os outros continuam no blog.</p><h3>6 produtos para começar</h3><div class="d">{''.join(card(p) for p in P)}</div></div>
<div class="cx al"><h2>Correção junto com o lote</h2><p>Creatina Dark Lab: o blog diz “Sem glúten e lactose”, como na ficha do anúncio. Mas a descrição do mesmo anúncio avisa que <b>pode conter leite</b>. Trocar por <b>“Sem glúten; pode conter leite”</b>.</p></div>
<div class="cx"><h2>Calendário</h2><div class="r"><table><tr><th>Quando</th><th>O que</th><th>De você</th></tr>{linhas}</table></div></div>
{''.join(produto(i, p) for i, p in enumerate(P, 1))}</main></html>"""
txt = doc.lower()
for ruim in ("mais vendido", "melhor preço", "garantido", "líder", "oferta do mês", "—", "meli.la"):
    assert ruim not in txt, ruim
with open(os.path.join(AQUI, "PREVIA_6_PRODUTOS.html"), "w", encoding="utf-8") as f:
    f.write(doc)
print("ok", len(P), "produtos", sum(len(p["v"]) for p in P), "roteiros")
