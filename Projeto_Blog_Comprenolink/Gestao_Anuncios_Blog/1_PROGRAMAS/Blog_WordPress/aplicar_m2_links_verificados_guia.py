#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
M2 (02/12/2026) no guia: insere/atualiza a linha "Links verificados em DD/MM/AAAA" logo depois do bloco
de confiança ("cnl-confianca"), com a data real da última verificação diária dos anúncios (coluna
verificado_em do CSV mais recente de Relatorios_Diarios_Anuncios\\anuncios_status, lida por
publicar_categorias.data_verificacao_links()). Se a verificação estiver parada há mais de 7 dias (ou não
houver CSV), NÃO publica nenhuma data velha: só avisa.

Uso:
  python aplicar_m2_links_verificados_guia.py             -> só mostra o que seria alterado (nada publicado)
  python aplicar_m2_links_verificados_guia.py --publicar  -> aplica e publica (backup automático pelo gerenciar_blog)
"""
import re
import sys

import gerenciar_blog as gb
import publicar_categorias as pc

RE_VERIF = re.compile(r'\n*<!-- wp:paragraph \{"className":"cnl-verificado"\} -->\n.*?<!-- /wp:paragraph -->', re.S)
RE_CONFIANCA = re.compile(r'<!-- wp:paragraph \{"className":"cnl-confianca"\} -->\n.*?<!-- /wp:paragraph -->', re.S)


def aplicar(conteudo, data_str):
    sem_antiga = RE_VERIF.sub("", conteudo)
    m = RE_CONFIANCA.search(sem_antiga)
    if not m:
        raise gb.Erro("Guia sem o bloco 'cnl-confianca': não sei onde inserir a linha de verificação")
    k = m.end()
    return sem_antiga[:k] + "\n\n" + pc.linha_verificados(data_str) + sem_antiga[k:]


def main():
    publicar = "--publicar" in sys.argv
    cfg = gb.carregar_config()
    data_verif = pc.data_verificacao_links()
    if not data_verif:
        print("Verificação diária dos anúncios sem CSV recente ou parada há mais de 7 dias. "
              "Não vou publicar uma data velha. Nada feito.")
        return 1
    p = gb.baixar_pagina(cfg)
    novo = aplicar(p.conteudo, data_verif)
    if novo == p.conteudo:
        print(f"Guia já mostra 'Links verificados em {data_verif}'. Nada para alterar.")
        return 0
    probs = gb.verificar(novo)
    if probs:
        raise gb.Erro("Guia ficaria inconsistente: " + "; ".join(probs))
    print(f"Vou publicar no guia: 'Links verificados em {data_verif}'.")
    if not publicar:
        print("Prévia apenas. Para publicar: python aplicar_m2_links_verificados_guia.py --publicar")
        return 0
    gb.publicar(cfg, p, novo, p.titulo)
    return 0


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:  # noqa: BLE001
        pass
    try:
        sys.exit(main())
    except gb.Erro as e:
        print("ERRO:", e)
        sys.exit(1)
