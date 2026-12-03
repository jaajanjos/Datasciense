# -*- coding: utf-8 -*-
"""Relatorio diario da conversa BLOG - Ajustes Instagram.
REGRA ATUAL (dono, 19/11/2026 noite): o PDF mostra SO pendencias e atividades a realizar.
Concluido sai do relatorio (a lista EXECUTADO abaixo e apenas arquivo interno, nao e impressa). Uma unica versao na pasta (anterior -> old_bkp)."""
import os, re, shutil, glob
from datetime import datetime
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle

PASTA = r"D:\Projeto_Blog_Comprenolink\0- Pendencias\4_Relatorio_Ativ_Claude_no_Blog"
HOJE = datetime.now()
HOJE_S = HOJE.strftime("%d/%m/%Y")

# (data DD/MM/AAAA, atividade, situacao)  -> aparece so se data == hoje
# EXECUTADO do novo plano (dono, 25/11/2026: o PDF mostra o que executamos e o que falta). (atividade, resultado, quem, data)
EXECUTADO = [
    ("Plano geral da virada para o organico elaborado e distribuido as conversas (Execucao, 1- PY, Pendencia)",
     "Aprovado pelo dono; versoes ajustadas ate a rampa de Reels (2, 3 e 5 por dia).", "Claude + dono", "24/11/2026"),
    ("Regra de agendamento dos Reels definida",
     "Aprovada pelo dono: manter o ja agendado; dias com Reel de 19h05 = so o novo das 13h30; demais 13h30 e 20h00.", "Claude + dono", "25/11/2026"),
    ("Pasta REELS_NOVO_BLOG criada (01_AMOSTRA, 02_LOTE_29-11_a_06-12) e conversas avisadas",
     "Pasta aprovada pelo dono; so esta conversa grava nela.", "Claude", "25/11/2026"),
    ("Estilo visual dos Reels definido (limpo, igual ao blog) e amostra feita",
     "Amostra aprovada pelo dono. Gerador novo: _fonte/gerar_reels_novo.py.", "Claude + dono", "25/11/2026"),
    ("Lote 1 gerado: 16 Reels (29/11 a 06/12), legenda so comprenolink.net, sem hashtag e sem termos proibidos",
     "Aprovado pelo dono ('nota 1000'); antecipado de qui 26/11. Uso do plano antes: 5h=49%, semanal=44%.", "Claude + dono", "25/11/2026"),
    ("Link da bio do Instagram com rastreio (UTM)", "Dono deu o 'sim'; a troca fica para sex 27/11.", "Dono", "25/11/2026"),
    ("PDFs renomeados para o prefixo 'BLOG- Ajustes Instagram' e geradores ajustados", "36 arquivos renomeados; backups em old_bkp.", "Claude", "25/11/2026"),
    ("Conferencia dos Reels de ter 24/11 no Meta (so leitura)",
     "Os 5 Reels (11h00, 13h30, 16h00, 18h00, 20h01) sairam no horario. Legenda conferida em 1 amostra (18h00): termina so em comprenolink.net, sem hashtag (e a legenda antiga, com 'Comente BLACK'). Feita as ~20h, 30 min depois do previsto.", "Claude", "25/11/2026"),
    ("Calendario mensal do Instagram lido (nov, dez e jan) para saber os dias com Reel de 19h05",
     "Ja agendado: 19h00+19h05 em 26 a 30/11, 02 e 04/12; so 19h05 em 07, 09, 11, 14, 16, 18, 21 e 23/12. Livres: 01, 03, 05, 06, 08, 10, 12, 13, 15, 17, 19, 20, 22 e 24 a 26/12; janeiro vazio. A lista semanal do Meta para em 02/12 (nao serve para isso); vale o calendario mensal.", "Claude", "25/11/2026"),
    ("Distribuicao do lote 1 conferida com a orquestradora",
     "12 dos 16 Reels: so 13h30 em 29/11, 30/11, 02/12 e 04/12; 13h30 e 20h00 em 01/12, 03/12, 05/12 e 06/12. Os 4 que sobram entram no lote seguinte.", "Claude + orquestradora", "25/11/2026"),
    ("5 Reels corrigidos (faixa de destaque vazia) e 5 destaques comparativos trocados por fato da ficha",
     "Itens 14, 35, 12, 67, 47 sem faixa vazia; itens 5, 10, 15, 21, 39 com destaque factual. Originais em old_bkp; 1 quadro de cada conferido; aprovado pela mentoria.", "Claude", "27/11/2026"),
    ("Lote 1 AGENDADO no Meta: 12 Reels, so Instagram, legenda so comprenolink.net",
     "Conferido no Planner: 13h30 em 29/11, 30/11, 02/12, 04/12; 13h30 e 20h00 em 01/12, 03/12, 05/12, 06/12. Nenhum Reel antigo tocado. Uso do plano: antes 5h=32%/sem=66%, depois 5h=42%/sem=67%. Dono confirmou: executada com sucesso.", "Claude", "27/11/2026"),
    ("Link da bio do Instagram TROCADO e testado (so o link)",
     "Dono trocou no celular, guiado passo a passo. Antes: comprenolink.net. Agora: comprenolink.net/?utm_source=instagram&utm_medium=bio&utm_campaign=organico_reels. Conferido no perfil blogcomprenolink e testado: o clique abre o blog (Achados do Mercado Livre por categoria).", "Dono + Claude", "27/11/2026"),
    ("Quadro dos Reels antigos (19h05) enviado a mentoria, com proposta por lote",
     "Troca antigo por novo so com o 'sim' do dono; hoje o dono disse 'nao trocar hoje'.", "Claude", "27/11/2026"),
    ("Legenda corrigida nos 12 Reels: 11 agendados do lote 1 + Reel publicado hoje (Fone QCY)",
     "Estavam sem legenda (metodo de colar texto nao gravava). Agora digitada de verdade e conferida no Meta/Instagram; termina so em comprenolink.net. Trocadas so 2 palavras pela politica (Headset 'Essencial'->'Boa opcao'; Panela 'otima'->'boa').", "Claude", "29/11/2026"),
    ("Posts e Reels antigos com 'Comente BLACK/NATAL' retirados",
     "Apagados 4 posts de feed BLACK (JBL, Lavadora, Cama Box, Air Fryer; web nao tem Arquivar). Eliminados no calendario do Instagram 8 itens de 29/11 a 04/12 e 8 Reels antigos de 07 a 23/12, e a foto JBL 02/12 com falha. Tudo com 'sim' do dono; conferido.", "Claude + dono", "29/11/2026"),
    ("Validacao dos 20 produtos do proximo agendamento no Mercado Livre e no blog",
     "Todos 'Ativo' (HTTP 200, verificacao de hoje 10h43) e no guia do blog.", "Claude", "29/11/2026"),
    ("Lote 1 completo e lote 2 AGENDADOS no Meta (so Instagram, com legenda)",
     "32 Reels de 29/11 a 17/12: lote 1 (16) + lote 2 (16, itens 19,23,28,30,38,41,43,45,46,50,56,59,60,68,71,72). Conferido na lista do Meta.", "Claude", "29/11/2026"),
    ("Lote 3 gerado e AGENDADO no Meta (12 Reels, so Instagram, com legenda)",
     "Itens 20,26,27,52,55,95,97,99,101,81,172,88 em 16/12 (13h30 e 20h), 18, 19, 20, 21 e 22/12 (13h30 e 20h). Produtos ativos no ML. Palavras trocadas pela politica: 'Super confortavel'->'Confortavel', 'Otimo'->'Bom', 'Energia maxima'->'Energia'. Conferido na lista do Meta. Total agendado: 44 Reels, de 29/11 a 22/12.", "Claude", "29/11/2026"),
    ("Dias 23 e 24/12 AGENDADOS no Meta (4 Reels, so Instagram, com legenda)",
     "23/12: Capas de Travesseiro 13h30 e Solitarios de Vidro 20h; 24/12: Caixa de Som Inteligente 13h30 e Parafusadeira 20h. Conferido na lista do Meta. Total agendado: 48 Reels, de 29/11 a 24/12.", "Claude", "29/11/2026"),
]

# REGRA (dono): TODA linha tem O QUE E, PARA QUE SERVE, Status, Quem e QUANDO (data + horario). Linguagem simples.
# (o que e, para que serve, status, quem, quando)  -- 'Previsto' = data/hora sugerida, vale ate o dono mudar.
PENDENCIAS = [
    # NOVA DIRETRIZ (dono, 29/11, via mentoria): atividade em todo dia util, sem dia ocioso, 1 por noite, 'Uso estimado' antes e conferencia depois; sab/dom sem atividade (so o que publica sozinho no Meta); limite 80% da semana (salvo ordem do dono).
    ("Agendar os ultimos 4 Reels (ja gerados) e conferir os lotes 1 a 3: Travesseiro 25/12 13h30, Mini Bike 25/12 20h, Air Fryer 26/12 13h30 e Caixa Philco 26/12 20h. O Meta travou o envio em 0% (limite temporario); so Instagram, legenda digitada.",
     "Cobrir 24 a 26/12 sem dia sem Reel.",
     "Pendente", "Claude", "Ter 01/12/2026, 10h00 (se o Meta permitir)"),
    ("Leitura dos numeros do Instagram (alcance, salvamentos, cliques) e 1 linha a mentoria; em 14/12 decide ritmo (fase 2).",
     "Aprender com o organico, sem custo.",
     "Previsto", "Claude", "Seg 30/11, 07/12 e 14/12/2026, 20h00"),
    ("Conferencia diaria, so leitura, de legenda e horario dos Reels publicados; e validacao semanal dos produtos no Mercado Livre (etapa 1 do atualiza_automatica).",
     "Garantir que nada saia sem legenda nem com produto fora do ar.",
     "Previsto", "Claude (so leitura)", "Todo dia util 20h30; validacao no ML toda segunda"),
    ("CONFERIR no Meta e no Instagram que os 52 Reels agendados estao com legenda e horario certos e sem item antigo 'Comente...' restante (nao ha mais lotes a gerar).",
     "Fechar a sexta sem retrabalho e sem promessa de Direct.",
     "Previsto", "Claude", "Sex 04/12/2026, 20h00"),
    ("RASCUNHO do KIT SOCIAL do 1o artigo comparativo: roteiro de Reels de 15 a 30 s mostrando so o produto com fatos da ficha (sem selos comparativos e sem preco), legenda terminando so em comprenolink.net, e texto do Pin do Pinterest apontando so para o blog. So rascunho, sem publicar e sem Reddit; a conversa A escreve o artigo.",
     "Preparar a proxima fase de divulgacao do artigo.",
     "Previsto", "Claude", "Qui 10/12 e Sex 11/12/2026, 20h00"),
    ("Conferir os Reels agendados ate 26/12 e propor os lotes de 27/12 em diante com a fase 2 (ritmo), conforme a leitura de 14/12. Natal pago NUNCA.",
     "Manter o ciclo sem dia ocioso depois de 26/12.",
     "Previsto", "Claude + dono", "Sex 18/12/2026, 20h00"),
]

def tabela(linhas, cab, larg):
    """Cores (dono, 25/11): Concluido = linha #DCFCE7 + status verde negrito; Em andamento = #FEF08A + ambar negrito; pendente sem cor."""
    st = getSampleStyleSheet()["BodyText"]; st.fontSize = 9; st.leading = 11
    dados = [[Paragraph("<b>%s</b>" % c, st) for c in cab]]
    cores = []
    for i, l in enumerate(linhas, start=1):
        cel = [Paragraph(x, st) for x in l]
        for k, c in enumerate(cab):
            if c == "Status":
                t_ = re.sub("<[^>]+>", "", str(l[k]))
                if t_.startswith("Concluido") or t_.startswith("Concluído"):
                    cel[k] = Paragraph('<font color="#166534"><b>%s</b></font>' % t_, st); cores.append((i, "#DCFCE7"))
                elif t_.startswith("Em andamento"):
                    cel[k] = Paragraph('<font color="#A16207"><b>%s</b></font>' % t_, st); cores.append((i, "#FEF08A"))
        dados.append(cel)
    t = Table(dados, colWidths=larg, repeatRows=1)
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#E8E8E8")),
                           ("GRID", (0, 0), (-1, -1), 0.4, colors.grey),
                           ("VALIGN", (0, 0), (-1, -1), "TOP")]))
    for i, c in cores:
        t.setStyle(TableStyle([("BACKGROUND", (0, i), (-1, i), colors.HexColor(c))]))
    return t

def banner_urgente(ss):
    """Faixa de destaque (dono, 20/11/2026): execucao obrigatoria, urgente e o que impacta."""
    verm = colors.HexColor("#C00000")
    st = ParagraphStyle("urg", parent=ss["BodyText"], fontSize=10.5, leading=14, textColor=verm)
    tit = ParagraphStyle("urgt", parent=ss["Heading2"], textColor=colors.white, alignment=1, spaceAfter=0, spaceBefore=0)
    topo = Paragraph("ATENCAO: EXECUCAO OBRIGATORIA E URGENTE", tit)
    corpo = [Paragraph("<b>VIRADA PARA O ORGANICO EM DOMINGO 29/11. PROXIMO PASSO: QUARTA 25/11.</b>", st),
             Spacer(1, 4),
             Paragraph("<b>Plano vigente (orquestracao: Execucao):</b> Reels em rampa, 2 por dia na fase 1 (29/11 a 06/12), 3 na fase 2 so se uso do plano < 60% e cliques subindo, 5 so com evidencia. "
                       "Gerar toda quinta, agendar toda sexta 14h00 as 16h00. Plano geral: 0- Pendencias/1_Pendencias/PLANO_GERAL_VIRADA_ORGANICO_29_11_2026_*.pdf", st),
             Spacer(1, 4),
             Paragraph("<b>Anuncio pago:</b> nunca mais; nada e alterado nele por esta conversa. WhatsApp fora; so com venda comprovada e evidencia.", st)]
    t = Table([[topo], [corpo]], colWidths=[525])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), verm),
                           ("BACKGROUND", (0, 1), (-1, 1), colors.HexColor("#FDE7E9")),
                           ("BOX", (0, 0), (-1, -1), 2.5, verm),
                           ("LEFTPADDING", (0, 0), (-1, -1), 10), ("RIGHTPADDING", (0, 0), (-1, -1), 10),
                           ("TOPPADDING", (0, 0), (-1, -1), 8), ("BOTTOMPADDING", (0, 0), (-1, -1), 8)]))
    return t


def main():
    os.makedirs(os.path.join(PASTA, "old_bkp"), exist_ok=True)
    for padrao in ("BLOG- Ajustes no WhatsApp e Instagram_*.pdf", "BLOG- Ajustes Instagram_*.pdf", "RELATORIO_WHATSAPP_INSTAGRAM_*.pdf"):
        for f in glob.glob(os.path.join(PASTA, padrao)):
            shutil.copy2(f, os.path.join(PASTA, "old_bkp", os.path.basename(f)))
            try:
                os.remove(f)
            except PermissionError:
                print("AVISO: feche o PDF anterior para ele sair da pasta (copia ja esta em old_bkp):", os.path.basename(f))
    nome = "BLOG- Ajustes Instagram_%s.pdf" % HOJE.strftime("%d_%m_%Y_%Hh%M")
    caminho = os.path.join(PASTA, nome)
    ss = getSampleStyleSheet()
    h = ParagraphStyle("h", parent=ss["Heading2"], spaceBefore=10)
    doc = SimpleDocTemplate(caminho, pagesize=A4, leftMargin=36, rightMargin=36, topMargin=36, bottomMargin=36,
                            title="Relatorio WhatsApp e Instagram")
    el = [Paragraph("Relatorio - BLOG: Ajustes Instagram", ss["Title"]),
          Paragraph("Gerado em %s as %s. Mostra o que ja executamos e o que falta executar (pedido do dono, 25/11)." % (HOJE_S, HOJE.strftime("%Hh%M")), ss["BodyText"]),
          Spacer(1, 6),
          Paragraph("O que ja executamos", h),
          tabela([(a_, r_, "Concluido", q_, d_) for a_, r_, q_, d_ in EXECUTADO if d_ == HOJE_S], ["Atividade", "Resultado", "Status", "Quem", "Data"], [170, 165, 58, 70, 62]),
          Paragraph("O que falta executar (em ordem de data)", h)]
    for l in PENDENCIAS:
        if len(l) != 5 or not all(str(x).strip() for x in l):
            raise SystemExit("ERRO: toda linha precisa de o que e, para que serve, status, quem e data+horario: %r" % (l,))
    el.append(tabela([(o, sv, "<b>%s</b>" % st, q, "<b>%s</b>" % qd) for o, sv, st, q, qd in PENDENCIAS],
                     ["Atividade", "Para que serve", "Status", "Quem", "Data e horario"], [165, 110, 62, 80, 108]))
    doc.build(el)
    print(caminho)

if __name__ == "__main__":
    main()

