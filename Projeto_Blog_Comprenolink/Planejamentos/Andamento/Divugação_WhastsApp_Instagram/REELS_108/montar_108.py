# -*- coding: utf-8 -*-
"""Rascunho dos 108 anuncios a partir do CSV do garimpo. So dados da lista; nada e publicado.
Falta por item: foto (URL) e pontos fortes vistos no anuncio -> preencher FALTA_FOTO_E_PONTOS_108.csv e rodar de novo."""
import csv, json, os, re

AQUI = os.path.dirname(os.path.abspath(__file__))
ARQ = r"D:\Projeto_Blog_Comprenolink\0- Pendencias\1_Pendencias\Arqs_CSV\GARIMPO_ML_AFILIADOS_22-12-2026.csv"
AVISO = ("Publi: contém link de afiliado. Posso ganhar uma comissão, sem custo extra para você. "
         "Preços e estoque podem mudar no Mercado Livre.")
PROIBIDO = re.compile(r"R\$|mais vendid|melhor|l[íi]der|oferta do m|garantid|fr[ée]te gr|#|—", re.I)
COMPL = os.path.join(AQUI, "FALTA_FOTO_E_PONTOS_108.csv")


def le(p):
    with open(p, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, delimiter=";"))


compl = {r["Nº"]: r for r in le(COMPL)} if os.path.exists(COMPL) else {}
itens, legendas, alertas = [], [], []
for r in le(ARQ):
    n, nome, c = r["Nº"], r["Produto"].strip(), compl.get(r["Nº"], {})
    pontos = [p.strip() for p in (c.get("Pontos fortes (separar com |)") or "").split("|") if p.strip()][:4]
    selos = [s for s, ok in (("Loja oficial", "Loja oficial" in r["Vendedor"]), ("Full", r["Entrega"].startswith("Full"))) if ok]
    desc = f"{nome}. Veja fotos, ficha técnica e avaliações no anúncio do Mercado Livre."
    item = {"n_lista": int(n), "categoria": r["Categoria"], "nome": nome, "link": r["Link meli.la"].strip(),
            "selo": "", "desc": desc, "beneficios": pontos, "ideal": [], "titulo_anuncio": nome,
            "imagem": (c.get("URL da foto") or "").strip(), "selos_ml": selos,
            "botao": "Ver preço e frete no Mercado Livre", "status_no_blog": r["Status no blog"],
            "pronto": bool((c.get("URL da foto") or "").strip() and pontos)}
    bens = "".join(f"✅ {p}\n" for p in pontos) or "[FALTAM OS PONTOS FORTES]\n"
    leg = (f"{nome}\n\n{desc}\n\n{bens}\n👉 Link na bio para ver o produto.\n\n{AVISO}\n\ncomprenolink.net")
    for t in [nome, desc] + pontos:
        if PROIBIDO.search(t):
            alertas.append((n, t))
    if not re.match(r"https://meli\.la/\w+$", item["link"]):
        alertas.append((n, "link: " + item["link"]))
    itens.append(item)
    legendas.append(f"===== {n}. {r['Categoria']} =====\n{leg}\n")

json.dump(itens, open(os.path.join(AQUI, "anuncios_108_rascunho.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
open(os.path.join(AQUI, "legendas_reels_108_rascunho.txt"), "w", encoding="utf-8-sig").write("\n".join(legendas))
if not os.path.exists(COMPL):
    with open(COMPL, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["Nº", "Produto", "Link do anúncio", "URL da foto", "Pontos fortes (separar com |)"])
        for r in le(ARQ):
            w.writerow([r["Nº"], r["Produto"], r["Link do anúncio"], "", ""])
links = [i["link"] for i in itens]
print("itens", len(itens), "| prontos", sum(i["pronto"] for i in itens), "| links repetidos", len(links) - len(set(links)),
      "| com Loja oficial", sum("Loja oficial" in i["selos_ml"] for i in itens), "| com Full", sum("Full" in i["selos_ml"] for i in itens))
print("alertas", alertas)
print(legendas[0])
