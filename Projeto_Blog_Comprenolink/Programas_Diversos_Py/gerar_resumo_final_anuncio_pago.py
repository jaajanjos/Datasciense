# -*- coding: utf-8 -*-
r"""Resumo final do anuncio pago bf_26_entrada (1 pagina). So le dados ja conferidos em 21/12/2026.
Uso: python -X utf8 gerar_resumo_final_anuncio_pago.py
Saida: 0- Pendencias\4_Relatorio_Ativ_Claude_no_Blog (em 1_Pendencias fica so o PDF do Plano Geral, regra de 20/12)."""
import datetime as dt, glob, os, shutil
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

pdfmetrics.registerFont(TTFont('Arial', r'C:\Windows\Fonts\arial.ttf'))
pdfmetrics.registerFont(TTFont('ArialB', r'C:\Windows\Fonts\arialbd.ttf'))
pdfmetrics.registerFontFamily('Arial', normal='Arial', bold='ArialB', italic='Arial', boldItalic='ArialB')
PASTA = r'D:\Projeto_Blog_Comprenolink\0- Pendencias\4_Relatorio_Ativ_Claude_no_Blog'
agora = dt.datetime.now()
os.makedirs(os.path.join(PASTA, 'old_bkp'), exist_ok=True)
for x in glob.glob(os.path.join(PASTA, 'RESUMO_FINAL_ANUNCIO_PAGO_*.pdf')):
    shutil.move(x, os.path.join(PASTA, 'old_bkp', os.path.basename(x)))
SAIDA = os.path.join(PASTA, f'RESUMO_FINAL_ANUNCIO_PAGO_{agora:%d_%m_%Y_%Hh%M}.pdf')

AZ = colors.HexColor('#1D4ED8')
T = ParagraphStyle('t', fontName='ArialB', fontSize=17, leading=21, textColor=AZ)
H = ParagraphStyle('h', fontName='ArialB', fontSize=12, leading=15, spaceBefore=11, spaceAfter=5, textColor=AZ)
B = ParagraphStyle('b', fontName='Arial', fontSize=10, leading=14, spaceAfter=4)
C = ParagraphStyle('c', fontName='Arial', fontSize=9.5, leading=12.5)
CB = ParagraphStyle('cb', parent=C, fontName='ArialB', textColor=colors.white)
F = ParagraphStyle('f', fontName='Arial', fontSize=8, leading=10.5, textColor=colors.HexColor('#475569'))

def tab(linhas, larg):
    t = Table([[Paragraph(c, CB if i == 0 else C) for c in l] for i, l in enumerate(linhas)], colWidths=larg)
    t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, 0), AZ), ('GRID', (0, 0), (-1, -1), .4, colors.HexColor('#CBD5E1')),
                           ('VALIGN', (0, 0), (-1, -1), 'TOP'), ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#F1F5F9')])]))
    return t

e = [Paragraph('Resumo final do anúncio pago (bf_26_entrada)', T), Spacer(1, 5),
     Paragraph('<b>Resultado:</b> o anúncio custou R$ 55,37 e não gerou nenhuma venda comprovada. Está desativado na Meta e o gasto não mudou desde 28/11 (conferido na tela em 21/12/2026). Este papel serve para fechar o assunto e levar o que aprendemos para o orgânico.', B),
     Paragraph('Os números (20 a 27/11/2026)', H),
     tab([['O que', 'Quanto', 'Observação'],
          ['Gasto real', '<b>R$ 55,37</b>', 'De uma verba de R$ 240'],
          ['Visitas ao blog', '<b>120</b>', '7 foram antes de o anúncio começar (noite de 19/11); sem elas, 113'],
          ['Saídas para o Mercado Livre', '<b>12 cliques</b>', 'De 6 pessoas (aparelhos). A Meta contou 7'],
          ['Custo por clique de saída', '<b>R$ 4,61</b>', 'Pela conta da Meta, R$ 7,91. O limite combinado era R$ 3'],
          ['Vendas aprovadas / pendentes', '<b>0 / 0</b>', 'Nenhuma venda de 20 a 27/11 no painel do ML (28/11) nem no extrato de 14/12'],
          ['Comissão do anúncio', '<b>R$ 0,00</b>', 'Saldo: menos R$ 55,37']], [4.9*cm, 3.3*cm, 9.3*cm]),
     Spacer(1, 5),
     Paragraph('Somando o teste de 11 a 16/11 (R$ 49,67), o total gasto em anúncios foi <b>R$ 105,04</b>, sem venda comprovada.', B),
     Paragraph('Comissão de novembro (não veio do anúncio)', H),
     Paragraph('O extrato de 14/12 tem 3 vendas de novembro, todas de 11/11, em revisão: <b>R$ 27,58</b>. O sistema não ligou nenhuma delas ao blog. Com o prazo de cerca de 60 dias, a resposta deve sair por volta de 10/01/2027. O mês inteiro só fecha no fim de janeiro, e parte pode ser recusada.', B),
     Paragraph('5 aprendizados para o orgânico', H)]
for i, x in enumerate([
    '<b>Visita não é venda.</b> 120 visitas viraram 12 cliques e nenhuma venda. O foco é atrair quem já quer comprar.',
    '<b>A conta não fechava.</b> O clique custou R$ 4,61 e a comissão média das 5 vendas já pagas foi R$ 5,46: seria preciso vender em cerca de 8 de cada 10 cliques.',
    '<b>Um produto puxou o interesse.</b> O Tênis Olympikus Veloz 3 teve 8 dos 12 cliques. É candidato a página de decisão e Reel.',
    '<b>Contar pessoas, não só cliques.</b> 7 dos 12 cliques vieram de 2 celulares que já conheciam o blog antes do anúncio. Gente nova clicou só 5 vezes.',
    '<b>Amostra pequena não prova tudo.</b> Os números mostram que o anúncio não se pagou, mas não dizem por que ninguém comprou. No orgânico, separar os testes e esperar mais dados.'], 1):
    e.append(Paragraph(f'{i}. {x}', B))
e += [Spacer(1, 6), Paragraph(f'Gerado em {agora:%d/%m/%Y às %Hh%M}. Fontes: Gerenciador de Anúncios da Meta (só leitura, 21/12/2026); rastreador do blog (acessos_20261221_1125.csv); vendas_ml_2026-12-14.csv; painel de conversão de 21/12 12h46; DECISAO_ANUNCIO_BF_2026.md. O painel de conversão mostra 10 vendas pendentes, mas o extrato de 14/12 tem 3 em revisão; aqui vale o extrato. O arquivo LEITURA_META_bf_26_entrada.csv parou em 23/11, por isso o gasto final veio da tela da Meta.', F)]
SimpleDocTemplate(SAIDA, pagesize=A4, leftMargin=1.7*cm, rightMargin=1.7*cm, topMargin=1.4*cm, bottomMargin=1.2*cm, title='Resumo final do anúncio pago', author='Claude').build(e)
print(SAIDA)
