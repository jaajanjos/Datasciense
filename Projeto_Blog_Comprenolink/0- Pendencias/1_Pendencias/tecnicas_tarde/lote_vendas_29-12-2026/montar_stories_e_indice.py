# Stories novos (sem comparar produtos) e página de abertura da prévia. Não publica nada.
import sys, os, html
sys.dont_write_bytecode = True
AQUI = os.path.dirname(os.path.abspath(__file__))
F = r"D:\Projeto_Blog_Comprenolink\Planejamentos\Andamento\Divugação_WhastsApp_Instagram\_fonte"
sys.path[:0] = [F, r"D:\Projeto_Blog_Comprenolink\Gestao_Anuncios_Blog\1_PROGRAMAS\Blog_WordPress"]
import gerenciar_blog as g
IT = {x["n"]: x for x in g.itens(g.baixar_pagina(g.carregar_config()).conteudo)}
os.chdir(F)
from PIL import Image, ImageDraw
import gerar_reels_novo as r
ST = [("como-escolher-furadeira", "Vai furar a parede?", 65, ["Tijolo ou concreto: com impacto", "Móveis e madeira: sem impacto", "Confira o que vem no kit"]),
      ("como-escolher-power-bank", "Power bank: qual serve?", 3, ["mAh é a carga que ele guarda", "W é a velocidade da carga", "No avião, só na bagagem de mão"]),
      ("como-escolher-creatina", "Creatina: leia o rótulo", 74, ["É monohidratada?", "Quantas doses rende?", "Vem lacrada, de loja oficial?"])]
for slug, tit, n, pts in ST:
    img = Image.new("RGB", (r.W, r.H), r.ESCURO)
    d = r.topo(img)
    tam = 88
    while d.textlength(tit, font=r.fonte("arialbd.ttf", tam)) > r.W - 100:
        tam -= 4
    r.gr.texto_centro(d, 320, tit, r.fonte("arialbd.ttf", tam), r.AMARELO, larg=r.W - 80)
    d.rounded_rectangle([250, 480, 830, 960], radius=36, fill=r.CARTAO)
    f = r.recorta(r.foto(IT[n])); f.thumbnail((500, 420))
    img.paste(f, ((r.W - f.width) // 2, 720 - f.height // 2))
    for k, t in enumerate(pts):
        y = 1020 + k * 125
        d.rounded_rectangle([90, y, r.W - 90, y + 100], radius=24, fill=r.CARTAO)
        d.text((r.W / 2, y + 50), t, font=r.fonte("arialbd.ttf", 44), fill=r.TEXTO, anchor="mm")
    d.text((r.W / 2, 1480), "comprenolink.net  •  link no perfil", font=r.fonte("arialbd.ttf", 48), fill=r.AMARELO, anchor="mm")
    d.text((r.W / 2, 1600), "Link de afiliado: posso ganhar comissão,", font=r.fonte("arial.ttf", 34), fill=r.BORDA, anchor="mm")
    d.text((r.W / 2, 1645), "sem custo extra para você.", font=r.fonte("arial.ttf", 34), fill=r.BORDA, anchor="mm")
    img.save(os.path.join(AQUI, f"STORY_{slug}.jpg"), quality=92)
PG = [("inicio", "Início", "Botão de Volta às aulas, 3 guias de escolha, alertas sem Natal"),
      ("viu-no-video", "Página dos vídeos", "Aviso no começo, 12 em destaque, botão Ver no Mercado Livre"),
      ("escola-e-escritorio", "Volta às aulas", "Entra no menu no lugar de Presentes de Natal"),
      ("esporte-e-fitness", "Exemplo de categoria", "3 avisos viram 1 linha; título com o que a pessoa procura. Vale para as 12"),
      ("como-escolher-furadeira", "Como escolher furadeira", "Substitui Furadeira ou Parafusadeira"),
      ("como-escolher-power-bank", "Como escolher power bank", "Substitui Anker ou Baseus"),
      ("como-escolher-creatina", "Como escolher creatina", "Substitui Creapure ou Monohidratada")]
cx = "".join(f'<section><h2>{html.escape(t)}</h2><p>{html.escape(d)}<br><a href="{s}.html" target="_blank">Abrir em tela cheia</a></p><iframe src="{s}.html" loading="lazy" title="{html.escape(t)}"></iframe></section>' for s, t, d in PG)
sx = "".join(f'<img src="STORY_{s[0]}.jpg" alt="{html.escape(s[1])}">' for s in ST)
open(os.path.join(AQUI, "ABRIR_PREVIA_VENDAS.html"), "w", encoding="utf-8").write(
    '<!doctype html><html lang="pt-BR"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Prévia do lote de vendas</title>'
    '<style>body{font-family:Arial;margin:0;padding:20px;background:#eef1f5;color:#1F2A44}main{display:flex;flex-wrap:wrap;gap:22px}section{width:380px}h1{margin:0 0 6px}h2{margin:0 0 4px;font-size:19px}section p{min-height:62px;margin:0 0 8px;font-size:14px;line-height:1.4}iframe{width:375px;height:700px;border:1px solid #9aa4b2;border-radius:16px;background:#fff}.s img{width:240px;margin:0 14px 14px 0;border-radius:12px}</style>'
    '<h1>Prévia do lote de vendas</h1><p>Como fica no celular. Nada foi publicado; os botões de produto estão desligados de propósito.</p><main>' + cx + '</main><h2 style="margin-top:28px">Stories novos, sem comparar produtos</h2><div class="s">' + sx + "</div></html>")
