# -*- coding: utf-8 -*-
"""ETAPA 4b - Leva as trocas de anúncios para a página /viu-no-video/ (26/12/2026, pedido do dono).

Lê as trocas publicadas em historico_substituicoes.csv. Se a página ainda tiver o link antigo, troca SÓ aquele
cartão (link, nome e foto iguais aos do guia) e atualiza o anuncios_108_rascunho.json. Os outros cartões não mudam.
Faz cópia da página e do arquivo antes. Não trata retirada de anúncio (só troca).

Uso:  python 4b_viu_no_video.py              (publica)
      python 4b_viu_no_video.py --simular    (só mostra o que mudaria)
      python 4b_viu_no_video.py --pagina arquivo.html   (teste com uma cópia antiga; nunca publica)
"""
import csv
import glob
import html
import json
import os
import re
import sys
from datetime import datetime

import comum

RE_CARTAO = re.compile(r'<a class="c(?: d)?" href="([^"]*)".*?</a>', re.S)


def trocas_publicadas():
    """link antigo -> link novo (só trocas reais publicadas no guia)."""
    if not os.path.exists(comum.ARQ_HISTORICO):
        return {}
    with open(comum.ARQ_HISTORICO, encoding="utf-8-sig", newline="") as f:
        return {r["link_antigo"]: r["link_novo"] for r in csv.DictReader(f, delimiter=";")
                if r["modo"] == "real" and r["resultado"].startswith("publicado")}


def destino(link, trocas, no_guia):
    """Segue a cadeia de trocas (A->B->C) até o link que está no guia hoje."""
    vistos = set()
    while link in trocas and link not in vistos:
        vistos.add(link)
        link = trocas[link]
        if link in no_guia:
            return link
    return None


def novo_cartao(velho, item):
    nome = html.escape(item["nome"])
    link = html.escape(item["link"])
    s = velho
    for padrao, valor in ((r'(<a class="c(?: d)?" href=")[^"]*', link), (r'( data-n=")[^"]*', nome),
                          (r'( src=")[^"]*', html.escape(item["imagem"])), (r'( alt=")[^"]*', nome),
                          (r'(<span class="n">)[^<]*', nome)):
        s, n = re.subn(padrao, lambda m: m.group(1) + valor, s, count=1)
        if n != 1:
            raise ValueError(f"cartão da /viu-no-video/ fora do formato esperado ({padrao})")
    return s


def main(slug="viu-no-video"):
    teste = sys.argv[sys.argv.index("--pagina") + 1] if "--pagina" in sys.argv else None
    simular = "--simular" in sys.argv or bool(teste)
    c = comum.cfg()
    comum.abrir_log("atualiza")
    comum.titulo(f"ETAPA 4b - Página {slug}" + (" [SIMULAÇÃO]" if simular else ""))
    trocas = trocas_publicadas()

    pasta_prog = os.path.dirname(c["gerenciar_blog"])
    sys.path.insert(0, pasta_prog)
    import gerenciar_blog as gb
    cfg = gb.carregar_config()
    pagina = gb.requisitar(cfg, "GET", "/wp-json/wp/v2/pages?slug=" + slug + "&context=edit&_fields=id,content")[0]
    atual = pagina["content"]["raw"]
    if teste:
        with open(teste, encoding="utf-8") as f:
            atual = f.read()

    velhos = [link for link in (html.unescape(m.group(1)) for m in RE_CARTAO.finditer(atual)) if link in trocas]
    if not velhos:
        comum.log(f"{slug}: já está em dia: nenhum cartão com anúncio trocado.")
        return 0
    guia = {i["link"]: i for i in gb.itens(gb.baixar_pagina(cfg).conteudo)}

    feitos, falhas = {}, 0
    for velho in velhos:
        if velho in guia:   # o anúncio voltou a estar no guia: não mexe
            continue
        novo = destino(velho, trocas, guia)
        if not novo or not guia[novo]["imagem"]:
            comum.log(f"  ATENÇÃO: {velho} foi trocado, mas não achei o anúncio novo (com foto) no guia. Confira à mão.")
            falhas += 1
            continue
        feitos[velho] = guia[novo]
        comum.log(f"  item {guia[novo]['n']}: {velho} -> {novo} ({guia[novo]['nome']})")
    if not feitos:
        return 1 if falhas else 0

    conteudo = RE_CARTAO.sub(lambda m: novo_cartao(m.group(0), feitos[html.unescape(m.group(1))])
                             if html.unescape(m.group(1)) in feitos else m.group(0), atual)
    if len(RE_CARTAO.findall(conteudo)) != len(RE_CARTAO.findall(atual)):
        comum.log("ERRO: a quantidade de cartões mudaria. Nada publicado.")
        return 1
    if simular:
        comum.log(f"Simulação: {len(feitos)} cartão(ões) mudariam. Nada publicado.")
        return 1 if falhas else 0

    pasta_bkp = os.path.join(gb.PASTA_DADOS, "backups")
    os.makedirs(pasta_bkp, exist_ok=True)
    bkp = os.path.join(pasta_bkp, f"{slug}_{datetime.now():%Y-%m-%d_%Hh%M%S}.html")
    with open(bkp, "w", encoding="utf-8", newline="") as f:
        f.write(atual)
    comum.log(f"Cópia da página: {bkp}")
    gb.requisitar(cfg, "POST", f"/wp-json/wp/v2/pages/{pagina['id']}", {"content": conteudo})
    depois = gb.requisitar(cfg, "GET", f"/wp-json/wp/v2/pages/{pagina['id']}?context=edit&_fields=content")["content"]["raw"]
    for velho, item in feitos.items():
        if velho in depois or item["link"] not in depois:
            comum.log(f"  FALHOU na conferência: {velho} -> {item['link']}")
            falhas += 1
    comum.log("Publicado e conferido." if not falhas else "Publicado com falhas: veja acima.")

    # o arquivo dos 108 (usado para refazer a página e os vídeos) acompanha a troca
    padrao = os.path.join(c["raiz_projeto"], "Planejamentos", "Andamento", "*", "REELS_108", "anuncios_108_rascunho.json")
    for arq in glob.glob(padrao):
        dados = comum.ler_json(arq)
        mudou = False
        for a in dados:
            if a["link"] in feitos:
                item = feitos[a["link"]]
                a.update({k: item[k] for k in ("nome", "link", "desc", "beneficios", "titulo_anuncio", "imagem")})
                a.pop("imagem_limpa", None)   # foto trocada do anúncio antigo
                mudou = True
        if mudou:
            comum.gravar_json(arq, dados)
            comum.log(f"Atualizado (com cópia em old_bkp): {arq}")
    comum.log("OBRIGATÓRIO AGORA (regra do dono, 26/12): gerar vídeo e legenda novos e trocar no Instagram e no Facebook.")
    return 1 if falhas else 0


if __name__ == "__main__":
    paginas = ("viu-no-video",) if "--pagina" in sys.argv else ("viu-no-video", "inicio")
    sys.exit(max([main(p) for p in paginas]))
