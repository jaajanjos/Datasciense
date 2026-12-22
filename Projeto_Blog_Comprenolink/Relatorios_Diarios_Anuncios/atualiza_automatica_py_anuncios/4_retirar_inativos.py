# -*- coding: utf-8 -*-
"""Retira do guia do blog todo anúncio PAUSADO ou INATIVO e pede ao Claude para LISTAR (o dono exclui) as publicações
desses produtos no Facebook e no Instagram (ordem do dono, 22/12/2026: retirar, não substituir).
O blog ganha backup antes de publicar; a exclusão nas redes não tem volta (ordem do dono, 22/12).

Uso:  python 4_retirar_inativos.py             (executa)
      python 4_retirar_inativos.py --simular   (só mostra o que faria)
"""
import csv
import importlib.util
import os
import re
import subprocess
import sys
from datetime import datetime

import comum

ARQ_RETIRADOS = os.path.join(comum.AQUI, "retirados.csv")
ARQ_REDES = os.path.join(comum.AQUI, "redes_pendentes.json")
ROTEIRO_REDES = os.path.join(comum.AQUI, "roteiro_arquivar_redes.md")
# só retira o que o ML confirma como fora do ar; "erro ao conferir" nunca retira
RE_FORA = re.compile(r"pausad|removid|indispon|inativ|finalizad|encerrad", re.I)


def carregar_blog(caminho):
    spec = importlib.util.spec_from_file_location("gerenciar_blog", caminho)
    gb = importlib.util.module_from_spec(spec)
    sys.path.insert(0, os.path.dirname(caminho))
    spec.loader.exec_module(gb)
    return gb


def registrar(item, nome, link, situacao, resultado):
    novo = not os.path.exists(ARQ_RETIRADOS)
    if not novo:
        comum.old_bkp(ARQ_RETIRADOS)
    with open(ARQ_RETIRADOS, "a", encoding="utf-8-sig" if novo else "utf-8", newline="") as f:
        w = csv.writer(f, delimiter=";")
        if novo:
            w.writerow(["data", "item", "nome", "link", "situacao_ml", "resultado"])
        w.writerow([datetime.now().strftime("%Y-%m-%d %H:%M"), item, nome, link, situacao, resultado])


def retirar_do_blog(c, pendentes, simular):
    gb = carregar_blog(c["gerenciar_blog"])
    cfg_wp = gb.carregar_config()
    falhas, retirados = 0, []
    for p in pendentes:
        if not RE_FORA.search(p.get("situacao_ml") or ""):
            comum.log(f"  item {p['item']}: situação '{p.get('situacao_ml')}' não é pausado/inativo. Mantido.")
            continue
        itens = gb.itens(gb.baixar_pagina(cfg_wp).conteudo)   # relê: a numeração muda a cada retirada
        alvo = next((i for i in itens if i["link"] == p["link_antigo"]), None)
        if alvo is None:
            comum.log(f"  item {p['item']}: já não está no guia.")
            continue
        comum.log(f"  Retirando item {alvo['n']}: {alvo['nome']} ({p['situacao_ml']})")
        cmd = [sys.executable, "-X", "utf8", c["gerenciar_blog"], "remover", str(alvo["n"])]
        if simular:
            comum.rodar(cmd, cwd=os.path.dirname(c["gerenciar_blog"]), tempo_limite=600)
            continue
        codigo = comum.rodar(cmd + ["--aplicar"], cwd=os.path.dirname(c["gerenciar_blog"]), tempo_limite=600)
        sumiu = codigo == 0 and not any(i["link"] == p["link_antigo"] for i in gb.itens(gb.baixar_pagina(cfg_wp).conteudo))
        resultado = "retirado do blog" if sumiu else "FALHOU ao retirar"
        comum.log(f"  item {p['item']}: {resultado}")
        registrar(p["item"], alvo["nome"], p["link_antigo"], p["situacao_ml"], resultado)
        if sumiu:
            retirados.append({"nome": alvo["nome"], "titulo_no_ml": p.get("titulo_no_ml", ""), "link": p["link_antigo"]})
        else:
            falhas += 1
    return falhas, retirados


def arquivar_redes(c, simular):
    fila = comum.ler_json(ARQ_REDES, []) or []
    if not fila:
        comum.log("Facebook/Instagram: nada a excluir.")
        return 0
    comum.log(f"Facebook/Instagram: {len(fila)} produto(s) para localizar as publicações.")
    if simular:
        return 0
    instrucao = (f"Siga exatamente o roteiro do arquivo {ROTEIRO_REDES}. A pasta de trabalho é {comum.AQUI}. "
                 f"A lista de produtos está em {ARQ_REDES}.")
    env_limpo = [k for k in os.environ if k.startswith(("ANTHROPIC_", "CLAUDE")) or k in ("USE_LOCAL_OAUTH", "USE_STAGING_OAUTH")]
    for v in env_limpo:
        os.environ.pop(v, None)
    cmd = [c.get("claude_exe") or "claude", "-p", instrucao, "--chrome", "--add-dir", comum.AQUI,
           "--allowedTools", "mcp__claude-in-chrome", "Read", "Write", "Edit", "ToolSearch",
           "--permission-mode", "acceptEdits"]
    codigo = comum.rodar(cmd, cwd=comum.AQUI, tempo_limite=int(c.get("claude_tempo_limite_min", 90)) * 60)
    resta = comum.ler_json(ARQ_REDES, []) or []
    if resta:
        comum.log(f"ATENÇÃO: {len(resta)} produto(s) ainda não excluído(s) nas redes (ficam na fila):")
        for r in resta:
            comum.log(f"   {r['nome']}: {r.get('motivo', 'sem motivo registrado')}")
    return 1 if codigo or resta else 0


def main():
    simular = "--simular" in sys.argv
    c = comum.cfg()
    comum.abrir_log("atualiza")
    comum.titulo("ETAPA 3/4 - Retirar anúncios pausados ou inativos (blog, Facebook e Instagram)"
                 + (" [SIMULAÇÃO]" if simular else ""))
    pend = comum.ler_json(comum.ARQ_PENDENCIAS)
    if pend is None:
        comum.log("ERRO: rode a etapa 2 primeiro.")
        return 1
    if str(pend.get("ultima_verificacao_ml", ""))[:10] != datetime.now().strftime("%Y-%m-%d"):
        comum.log("PARADO: a última verificação no ML não é de hoje. Rode a opção 1 ou a 4.")
        return 1
    falhas, retirados = retirar_do_blog(c, pend.get("pendentes") or [], simular)
    if retirados:
        fila = comum.ler_json(ARQ_REDES, []) or []
        fila += [r for r in retirados if r["link"] not in {f["link"] for f in fila}]
        comum.gravar_json(ARQ_REDES, fila)
        comum.log("Atualizando as páginas de categorias...")
        auto = os.path.join(os.path.dirname(c["gerenciar_blog"]), "atualizar_categorias_auto.py")
        falhas += bool(comum.rodar([sys.executable, "-X", "utf8", auto], cwd=os.path.dirname(auto), tempo_limite=900))
    comum.log(f"{len(retirados)} anúncio(s) retirado(s) do blog.")
    falhas += arquivar_redes(c, simular)
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
