#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
M7 (01/12/2026) no guia: adiciona width/height nos <img> dos itens que já têm a tag literal
(<img decoding="async" src="..." alt="...">, sem width/height ainda). Os itens com bloco dinâmico
do plugin Hostinger (imagem só injetada no navegador) não têm <img> no HTML e ficam registrados
como "não aplicável" (não dá para saber a dimensão sem o navegador renderizar).

Uso:
  python aplicar_m7_guia.py             -> só mostra quantos itens seriam alterados (nada publicado)
  python aplicar_m7_guia.py --publicar  -> aplica e publica (backup automático pelo gerenciar_blog)
"""
import re
import sys

import gerenciar_blog as gb

RE_IMG = re.compile(r'<img decoding="async" src="([^"]+)" alt="([^"]*)">')


def aplicar(conteudo):
    alteradas, estimadas = [], []

    def troca(m):
        url = m.group(1)
        w, h, estimado = gb.dimensoes_imagem(url)
        if estimado:
            estimadas.append(url)
        alteradas.append(url)
        return f'<img decoding="async" src="{url}" alt="{m.group(2)}" width="{w}" height="{h}">'

    novo = RE_IMG.sub(troca, conteudo)
    return novo, alteradas, estimadas


def main():
    publicar = "--publicar" in sys.argv
    cfg = gb.carregar_config()
    p = gb.baixar_pagina(cfg)
    total_itens = len(gb.secoes(p.conteudo))
    sem_img = total_itens - len(RE_IMG.findall(p.conteudo))
    novo, alteradas, estimadas = aplicar(p.conteudo)
    print(f"Itens no guia: {total_itens}")
    print(f"Imagens <img> literais encontradas: {len(alteradas)}")
    print(f"Itens sem <img> literal (bloco dinâmico do plugin, não aplicável): {sem_img}")
    if estimadas:
        print(f"Dimensão NÃO lida da imagem (usada a proporção do cartão 220x160) em {len(estimadas)} imagem(ns):")
        for u in estimadas:
            print("  -", u)
    if novo == p.conteudo:
        print("Nada para alterar (já tem width/height ou nenhuma imagem compatível).")
        return 0
    probs = gb.verificar(novo)
    if probs:
        raise gb.Erro("Guia ficaria inconsistente: " + "; ".join(probs))
    if not publicar:
        print("Prévia apenas. Para publicar: python aplicar_m7_guia.py --publicar")
        return 0
    gb.publicar(cfg, p, novo, p.titulo)
    return 0


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    try:
        sys.exit(main())
    except gb.Erro as e:
        print("ERRO:", e)
        sys.exit(1)
