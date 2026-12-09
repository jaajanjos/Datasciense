#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
T4 (08/12/2026): na tabela "Escolha rápida" do guia, o nome de cada categoria vira link para a
página da categoria. Só acrescenta o link; o texto não muda.

Uso:
  python aplicar_t4_links_guia.py             -> prévia (nada publicado)
  python aplicar_t4_links_guia.py --publicar  -> publica (backup automático pelo gerenciar_blog)
"""
import sys

import gerenciar_blog as gb

LINKS = [
    ("🎧 Áudio &amp; TV", "/audio-e-tv/"),
    ("💻 Tecnologia &amp; Informática", "/tecnologia-e-informatica/"),
    ("💪 Esporte &amp; Fitness", "/esporte-e-fitness/"),
    ("🏠 Casa &amp; Eletrodomésticos", "/casa-e-eletrodomesticos/"),
    ("🔧 Ferramentas &amp; Utilidades", "/ferramentas-e-utilidades/"),
    ("🌸 Beleza &amp; Saúde", "/beleza-e-saude/"),
    ("🛋️ Casa, Cama &amp; Decoração", "/casa-cama-e-decoracao/"),
    ("🍼 Bebê &amp; Maternidade", "/bebe-e-maternidade/"),
    ("👕 Moda Infantil &amp; Juvenil", "/moda-infantil-e-juvenil/"),
]


def main():
    cfg = gb.carregar_config()
    p = gb.baixar_pagina(cfg)
    novo = p.conteudo
    feitos = 0
    for texto, url in LINKS:
        antes = f"<tr><td>{texto}</td>"
        if novo.count(antes) == 1:
            novo = novo.replace(antes, f'<tr><td><a href="{url}">{texto}</a></td>')
            feitos += 1
        else:
            print("Não alterado (já tem link ou não achado):", texto)
    print("Links a acrescentar:", feitos)
    if not feitos:
        return 0
    probs = gb.verificar(novo)
    if probs:
        raise gb.Erro("Guia ficaria inconsistente: " + "; ".join(probs))
    if "--publicar" not in sys.argv:
        print("Prévia apenas.")
        return 0
    gb.publicar(cfg, p, novo, p.titulo)
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    try:
        sys.exit(main())
    except gb.Erro as e:
        print("ERRO:", e)
        sys.exit(1)
