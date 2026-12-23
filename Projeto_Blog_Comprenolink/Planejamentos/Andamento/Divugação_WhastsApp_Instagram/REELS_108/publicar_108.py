# -*- coding: utf-8 -*-
"""Troca os anuncios do guia (pagina 5) pelos 108 novos. Sem --publicar so grava a previa local."""
import json, os, re, sys, urllib.request

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, r"D:\Projeto_Blog_Comprenolink\Gestao_Anuncios_Blog\1_PROGRAMAS\Blog_WordPress")
import base64
import gerenciar_blog as gb  # noqa: E402

PUBLICAR = "--publicar" in sys.argv
ARQ_FOTOS = os.path.join(AQUI, "fotos_no_blog.json")


def envia_foto(cfg, caminho, nome):
    token = base64.b64encode(f'{cfg["usuario"]}:{cfg["senha_aplicativo"]}'.encode()).decode()
    with open(caminho, "rb") as f:
        dados = f.read()
    req = urllib.request.Request(cfg["site"] + "/wp-json/wp/v2/media", data=dados, method="POST", headers={
        "User-Agent": "ManutencaoBlog/1.0", "Authorization": "Basic " + token, "X-WP-Auth": "Basic " + token,
        "Content-Type": "image/png", "Content-Disposition": f'attachment; filename="{nome}"'})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.load(r)["source_url"]


def main():
    cfg = gb.carregar_config()
    J = json.load(open(os.path.join(AQUI, "anuncios_108_rascunho.json"), encoding="utf-8"))
    fotos = json.load(open(ARQ_FOTOS, encoding="utf-8")) if os.path.exists(ARQ_FOTOS) else {}
    for a in J:
        n = str(a["n_lista"])
        if a.get("imagem_limpa"):
            if n not in fotos and PUBLICAR:
                fotos[n] = envia_foto(cfg, os.path.join(AQUI, a["imagem_limpa"]), f"cnl-produto-{int(n):03d}.png")
                json.dump(fotos, open(ARQ_FOTOS, "w", encoding="utf-8"), indent=1)
                print("foto enviada", n)
            a["imagem"] = fotos.get(n, a["imagem"])

    g = gb.baixar_pagina(cfg)
    s = g.conteudo
    secs = gb.secoes(s)
    cabeca, fim = s[:secs[0]["ini"]], s[secs[-1]["fim"]:]
    # banner antigo (post de 3 fones que nao estao mais no blog)
    cabeca = re.sub(r'<!-- wp:html -->\s*<style>(?:(?!<!-- /wp:html -->).)*?/fones-bluetooth/.*?<!-- /wp:html -->\s*', "", cabeca, flags=re.S)
    # data de verificacao antiga e termo que nao usamos
    cabeca = re.sub(r'<!-- wp:paragraph \{"className":"cnl-verificado"\} -->.*?<!-- /wp:paragraph -->\s*', "", cabeca, flags=re.S)
    fim = fim.replace(", com a proteção do Compra Garantida", "").replace("Black Friday e Natal", "Natal")
    meio = "".join(gb.montar_secao(a["n_lista"], a, True) for a in J)
    novo = cabeca + meio + fim
    prob = gb.verificar(novo)
    lidos = gb.itens(novo)
    assert not prob, prob
    assert [x["link"] for x in lidos] == [a["link"] for a in J], "links nao conferem"
    novo, titulo = gb.normalizar(novo, g.titulo)
    with open(os.path.join(AQUI, "previa_guia_108.html"), "w", encoding="utf-8") as f:
        f.write(novo)
    print("itens no guia:", len(g.conteudo and gb.itens(g.conteudo)), "->", len(lidos), "| banner fones:", "/fones-bluetooth/" in novo)
    if PUBLICAR:
        gb.publicar(cfg, g, novo, titulo)


if __name__ == "__main__":
    main()
