# -*- coding: utf-8 -*-
"""Relatorio da conversa BLOG - Pendencia e ajustes em programas.
Regra do dono (19/11/2026): so PENDENCIAS e atividades a realizar; concluida e RETIRADA.
Toda linha: Atividade | Status | Quem | Data e horario (nunca sem data/hora; sem data = "Previsto: dia/hora").
Uma unica versao na pasta (anterior -> old_bkp)."""
import os, re, sys, shutil, glob
from datetime import datetime
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle

PASTA = r"D:\Projeto_Blog_Comprenolink\0- Pendencias\4_Relatorio_Ativ_Claude_no_Blog"
HOJE = datetime.now()

# (atividade, status, quem, data e horario)   status: Pendente | Concluido (concluido nao entra no PDF)
ATIVIDADES = [
    ("<b>Conferir no blog (so leitura) as melhorias M1, M3 e M7 (publicadas 01/12) e M2 (02/12):</b> paginas abrem (200), sem botao ou imagem quebrada, sem texto de preco e sem 'melhor/mais vendido'. <b>Para que:</b> garantir que o blog continua certo para quem vem do Instagram.",
     "Pendente", "Eu (leitura)", "qua 02/12/2026 as 20h30"),
    ("<b>Sync de Reels para a Pagina do Facebook, so se voce pedir:</b> opcional. <b>Para que:</b> manter o Facebook sem gastar uso a toa.",
     "Pendente", "Voce escolhe os Reels", "qua 02/12/2026 as 20h00 (opcional)"),
    ("<b>Conferir o M4 (piloto Destaques Audio e TV):</b> a tarefa agendada publica na qui 03/12 as 20h; eu confiro so por leitura (200, sem preco, sem botao quebrado). <b>Para que:</b> garantir o piloto certo.",
     "Pendente", "Eu (leitura)", "sex 04/12/2026 as 20h30"),
    ("<b>Conferir o M6 (texto 'quem somos'):</b> publicado na seg 07/12 as 20h; confiro por leitura. <b>Para que:</b> garantir que a pagina de confianca esta certa.",
     "Pendente", "Eu (leitura)", "ter 08/12/2026 as 20h30"),
    ("<b>Rascunho do 1o artigo comparativo (SEO):</b> escolho UMA categoria com dados do rastreador e escrevo so o rascunho em paginas_novas, sem publicar: sem preco, sem 'melhor/mais vendido/Os 5 melhores', fatos so de fonte confiavel, botao 'Ver no Mercado Livre'; tabela Escolha rapida, objecoes, 3 pontos fortes + 1 cuidado, FAQ, acessorio. Publicar so com o seu 'sim'. <b>Para que:</b> atrair quem ja quer comprar, a custo zero.",
     "Pendente", "Eu (rascunho); voce aprova", "qui 10/12/2026 as 20h00"),
    ("<b>Ajustes dos rascunhos com voce:</b> de ter 15/12 a qui 17/12. <b>Para que:</b> fechar o artigo com a sua aprovacao.",
     "Pendente", "Eu e voce", "ter 15/12/2026 a qui 17/12/2026 as 20h00"),
    ("<b>Mandar 1 linha a conversa Execucao toda segunda: o que fiz / o que esta pendente / o que preciso do dono.</b> Regra do plano reformulado: fora isso, so mensagem se eu ficar bloqueado. <b>Para que:</b> a Execucao juntar tudo no relatorio geral sem eu gastar uso a toa.",
     "Em andamento", "Eu envio a linha (sem precisar de voce)", "Previsto: toda segunda, 1a vez 30/11/2026 ate 21h00"),
    ("<b>Acompanhar as leituras do plano:</b> 30/11, 07/12 e 14/12 (decisao em 14/12), feitas pela Execucao. Se o plano reduzir o esforco, ajusto a minha sync. <b>Para que:</b> manter so o que gera cliques para o Mercado Livre, com custo zero e dentro do limite do plano Pro (5h abaixo de 75%, semanal abaixo de 80%).",
     "Pendente", "Execucao decide; eu sigo o ajuste", "Previsto: 30/11/2026, 07/12/2026 e 14/12/2026 as 21h00"),
    ("<b>Reels sem video localizado</b> (12/11 da caixa JBL e mais 2 do Instagram): se voce achar o arquivo, me diga onde esta. <b>Para que:</b> so com o arquivo eu consigo levar esses Reels para a Pagina; se nao achar, eles ficam de fora e tudo bem, sem pressa.",
     "Pendente", "Voce me diz onde esta o video (opcional)", "Previsto: sem prazo, quando voce achar (leitura de 24/11/2026 12h50 nao conseguiu listar os Reels antigos do Instagram; nomes dos 2 ainda nao identificados)"),
]

def validar():
    for a in ATIVIDADES:
        if len(a) != 4 or not all(str(x).strip() for x in a):
            sys.exit("RECUSADO: linha com campo vazio: %r" % (a,))
        if a[1] not in ("Pendente", "Concluido", "Em andamento"):
            sys.exit("RECUSADO: status invalido: %r" % (a,))
        if not re.search(r"\d{1,2}/\d{1,2}", a[3]) or not re.search(r"\d{1,2}\s*h", a[3]):
            sys.exit("RECUSADO: falta data e horario: %r" % (a,))

def main():
    validar()
    linhas = list(ATIVIDADES)  # concluido do dia fica; sai no dia seguinte (remover a linha)
    os.makedirs(os.path.join(PASTA, "old_bkp"), exist_ok=True)
    for pref in ("BLOG- Pendencia e ajustes em programas_", "BLOG - Execução de atividades_"):
        for f in glob.glob(os.path.join(PASTA, pref + "*.pdf")):
            shutil.move(f, os.path.join(PASTA, "old_bkp", os.path.basename(f)))
    caminho = os.path.join(PASTA, "BLOG - Execução de atividades_%s.pdf" % HOJE.strftime("%d_%m_%Y_%Hh%M"))
    ss = getSampleStyleSheet()
    st = ParagraphStyle("c", parent=ss["BodyText"], fontSize=9, leading=11)
    dados = [[Paragraph("<b>%s</b>" % c, st) for c in ("Atividade", "Status", "Quem", "Data e horario")]]
    cores = []
    for n, l in enumerate(linhas, start=1):
        cel = [Paragraph(x, st) for x in l]
        if l[1] == "Concluido":
            cel[1] = Paragraph('<font color="#15803D"><b>Concluído</b></font>', st)
            cores.append(("BACKGROUND", (0, n), (-1, n), colors.HexColor("#DCFCE7")))
        elif l[1] == "Em andamento":
            cel[1] = Paragraph('<font color="#A16207"><b>Em andamento</b></font>', st)
            cores.append(("BACKGROUND", (0, n), (-1, n), colors.HexColor("#FEF08A")))
        dados.append(cel)
    t = Table(dados, colWidths=[250, 50, 125, 102], repeatRows=1)
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#E8E8E8")),
                           ("GRID", (0, 0), (-1, -1), 0.4, colors.grey), ("VALIGN", (0, 0), (-1, -1), "TOP")] + cores))
    doc = SimpleDocTemplate(caminho, pagesize=A4, leftMargin=36, rightMargin=36, topMargin=36, bottomMargin=36,
                            title="BLOG - Pendencia e ajustes em programas")
    doc.build([Paragraph("BLOG: Pendencia e ajustes em programas", ss["Title"]),
               Paragraph("Gerado em %s as %s. Este quadro mostra o que foi concluido hoje e o que ainda falta; o concluido sai no dia seguinte."
                         % (HOJE.strftime("%d/%m/%Y"), HOJE.strftime("%Hh%M")), ss["BodyText"]), t])
    ficou = glob.glob(os.path.join(PASTA, "BLOG - Execução de atividades_*.pdf")) + glob.glob(os.path.join(PASTA, "BLOG- Pendencia e ajustes em programas_*.pdf"))
    if len(ficou) != 1:
        print("ATENCAO: sobrou mais de 1 PDF na pasta (algum arquivo travado?):", ficou)
    print(caminho)

if __name__ == "__main__":
    main()