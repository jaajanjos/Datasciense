# -*- coding: utf-8 -*-
"""ETAPA 1 - Verifica no Mercado Livre a situação de todos os anúncios do guia (ativo/pausado/removido) e gera o
relatorio_acessos_anuncios_AAAA-MM-DD_HHhMM.html em Relatorios_Diarios_Anuncios\\_historico_relatorios.

Reaproveita o 3_relatorio_acessos_anuncios.py do painel (o mesmo código do .exe), sem copiar nada.
Uso:  python 1_verificar_e_relatorio.py                 (verifica tudo agora no ML: ~10 min com 213 anúncios)
      python 1_verificar_e_relatorio.py --sem-verificar (usa a última verificação gravada; rápido)
"""
import glob
import os
import sys
import time

import comum


def main():
    sem_verificar = "--sem-verificar" in sys.argv
    c = comum.cfg()
    comum.abrir_log("atualiza")
    comum.titulo("ETAPA 1 - Verificar anúncios no ML e gerar o relatório de acessos")
    pasta_hist = os.path.join(c["pasta_relatorios"], "_historico_relatorios")
    inicio = time.time() - 2
    cmd = [sys.executable, "-X", "utf8", c["programa_relatorio"],
           "--sem-verificar-anuncios" if sem_verificar else "--verificar-anuncios"]
    codigo = comum.rodar(cmd, cwd=c["pasta_fontes_painel"], tempo_limite=60 * 60)
    # o nome do arquivo só tem hora e minuto (pode ser sobrescrito no mesmo minuto): vale o arquivo gravado agora
    novos = sorted(a for a in glob.glob(os.path.join(pasta_hist, "relatorio_acessos_anuncios_*.html"))
                   if os.path.getmtime(a) >= inicio)
    if codigo != 0 or not novos:
        comum.log("ERRO: o relatório de acessos não foi gerado (veja as mensagens acima).")
        return 1
    comum.log(f"Relatório gerado: {novos[-1]}")
    # dono, 10/12/2026: fica só o último relatório; os anteriores vão para old_bkp
    comum.rodar([sys.executable, "-X", "utf8", os.path.join(c["pasta_fontes_painel"], "7_limpar_historico.py")],
                cwd=c["pasta_fontes_painel"], tempo_limite=10 * 60)
    return 0


if __name__ == "__main__":
    sys.exit(main())
