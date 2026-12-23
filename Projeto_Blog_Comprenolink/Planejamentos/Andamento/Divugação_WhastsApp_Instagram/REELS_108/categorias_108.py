# -*- coding: utf-8 -*-
"""Encaixa cada um dos 108 anuncios na categoria do blog (campo 'fixos' do categorias.json, por link)."""
import json, os, shutil, datetime

AQUI = os.path.dirname(os.path.abspath(__file__))
DADOS = r"D:\Projeto_Blog_Comprenolink\Gestao_Anuncios_Blog\2_DADOS\Blog_WordPress"
PROG = r"D:\Projeto_Blog_Comprenolink\Gestao_Anuncios_Blog\1_PROGRAMAS\Blog_WordPress"
T = datetime.datetime.now().strftime("%d-%m-%Y-%Hh%M")


def backup(caminho):
    pasta = os.path.join(os.path.dirname(caminho), "old_bkp")
    os.makedirs(pasta, exist_ok=True)
    nome, ext = os.path.splitext(os.path.basename(caminho))
    # .py.bak: o validador nao aceita .py em 2_DADOS/backup solto
    shutil.copy2(caminho, os.path.join(pasta, f"{nome}_{T}{ext}" + (".bak" if ext == ".py" else "")))


MAPA = {
    "tecnologia-e-informatica": {"Periféricos": [4, 7, 108], "Hardware & PCs": [6, 9],
                                 "Smartphones & Acessórios": [2, 3, 5, 8, 10]},
    "audio-e-tv": {"Projeção": [18], "TVs & Receptores": [13, 20], "Fones & Caixas de Som": [11, 12, 14, 15, 16, 17, 19]},
    "casa-e-eletrodomesticos": {"Eletroportáteis": [21, 22, 23, 25, 26], "Utensílios, Cozinha & Mesa": [24, 29, 33, 35, 40],
                                "Eletrodomésticos": [27, 28, 30], "Automação & Segurança": [1]},
    "bebe-e-maternidade": {"Passeio & Alimentação": [42, 43, 44], "Banho & Cuidados": [45, 46, 49],
                           "Brinquedos": [41, 47, 48, 50, 106]},
    "moda-infantil-e-juvenil": {"Meninas": [53, 59], "Meninos": [52], "Calcinhas & Meias": [58],
                                "Mais Moda Infantil": [51, 54, 55, 57, 60]},
    "casa-cama-e-decoracao": {"Cama & Descanso": [34], "Decoração & Iluminação": [31, 36, 37, 38],
                              "Banheiro & Área Externa": [32, 39]},
    "ferramentas-e-utilidades": {"Ferramentas Elétricas": [62, 64, 65, 66, 67, 68, 69, 101],
                                 "Ferramentas Manuais": [61, 63, 70]},
    "esporte-e-fitness": {"Suplementos": [73, 74, 75], "Treino em Casa": [71, 80], "Moda Fitness": [72, 76],
                          "Esportes & Lazer": [56, 77, 78, 79, 97, 98, 99]},
    "beleza-e-saude": {"Perfumes": [83, 85], "Skincare": [86, 88, 90], "Cuidados Pessoais": [81, 82, 84, 87, 89],
                       "Saúde": [107]},
    "escola-e-escritorio": {"Mochilas & Estojos": [91, 92, 93], "Papelaria & Garrafas": [94, 95, 96]},
    "moda-e-viagem": {"Moda & Acessórios": [102, 103], "Viagem": [100]},
    "pet": {"Pet": [104, 105]},
}
NOVAS = {
    "escola-e-escritorio": ("Escola & Escritório", "📚", "mochilas, estojos, agenda e garrafa"),
    "moda-e-viagem": ("Moda & Viagem", "🧳", "relógio, cuecas e mala de bordo"),
    "pet": ("Pet", "🐾", "cama e máquina de tosa"),
}
TEXTOS = {
    "tecnologia-e-informatica": "celular, notebook, impressora, carregadores e acessórios",
    "audio-e-tv": "TV, projetor, fones e caixas de som",
    "casa-e-eletrodomesticos": "eletrodomésticos, utensílios de cozinha e câmera",
    "bebe-e-maternidade": "passeio, alimentação, banho e brinquedos",
    "moda-infantil-e-juvenil": "roupas, calçado e acessórios infantis",
    "casa-cama-e-decoracao": "toalhas, espelho, tapete, iluminação e área externa",
    "ferramentas-e-utilidades": "ferramentas elétricas e manuais",
    "esporte-e-fitness": "suplementos, treino, moda fitness e lazer",
    "beleza-e-saude": "perfumes, pele, cabelo e cuidados pessoais",
    **{k: v[2] for k, v in NOVAS.items()},
}


def main():
    J = json.load(open(os.path.join(AQUI, "anuncios_108_rascunho.json"), encoding="utf-8"))
    link = {a["n_lista"]: a["link"] for a in J}
    todos = sorted(n for subs in MAPA.values() for ns in subs.values() for n in ns)
    assert todos == sorted(link), "mapa nao cobre os 108 exatamente uma vez"
    arq = os.path.join(DADOS, "categorias.json")
    for c in (arq, os.path.join(PROG, "gerar_esboco_categorias.py"), os.path.join(PROG, "publicar_categorias.py")):
        backup(c)
    d = json.load(open(arq, encoding="utf-8"))
    por_slug = {c["slug"]: c for c in d["categorias"]}
    for slug, (nome, emoji, _) in NOVAS.items():
        if slug not in por_slug:
            por_slug[slug] = {"nome": nome, "slug": slug, "emoji": emoji, "subcategorias": []}
            d["categorias"].append(por_slug[slug])
    for slug, subs in MAPA.items():
        c = por_slug[slug]
        for sub in subs:
            if sub not in [s["nome"] for s in c["subcategorias"]]:
                c["subcategorias"].append({"nome": sub, "palavras": []})
        t = TEXTOS[slug]
        c["intro"] = f"{t[0].upper() + t[1:]}: produtos selecionados no Mercado Livre."
        c["chamada"] = t
        c["meta_descricao"] = f"{c['nome']}: {t}. Veja os produtos selecionados e abra o anúncio no Mercado Livre."
    d["fixos"] = {link[n]: [slug, sub] for slug, subs in MAPA.items() for sub, ns in subs.items() for n in ns}
    json.dump(d, open(arq, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

    def troca(arquivo, velho, novo):
        p = os.path.join(PROG, arquivo)
        s = open(p, "rb").read().decode("utf-8")
        if novo.split("\n")[0] in s:
            return
        nl = "\r\n" if "\r\n" in s else "\n"
        velho, novo = velho.replace("\n", nl), novo.replace("\n", nl)
        assert s.count(velho) == 1, (arquivo, velho)
        open(p, "wb").write(s.replace(velho, novo).encode("utf-8"))

    troca("gerar_esboco_categorias.py", "    nome = item[\"nome\"].lower()\n    for cat in arvore[\"categorias\"]:\n",
          "    fixo = arvore.get(\"fixos\", {}).get(item.get(\"link\"))  # 23/12: categoria marcada por link\n"
          "    if fixo:\n"
          "        cat = next(c for c in arvore[\"categorias\"] if c[\"slug\"] == fixo[0])\n"
          "        return cat, next(s for s in cat[\"subcategorias\"] if s[\"nome\"] == fixo[1])\n"
          "    nome = item[\"nome\"].lower()\n    for cat in arvore[\"categorias\"]:\n")
    # data de verificacao dos links anterior a troca dos anuncios nao vale para os novos
    troca("publicar_categorias.py", "    if (datetime.now() - dt).days > 7:\n",
          "    if dt < datetime(2026, 12, 23) or (datetime.now() - dt).days > 7:  # 23/12: anuncios trocados\n")
    print("categorias ok:", len(d["fixos"]))


if __name__ == "__main__":
    main()
