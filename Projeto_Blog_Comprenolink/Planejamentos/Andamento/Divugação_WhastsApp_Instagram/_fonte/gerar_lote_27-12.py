# -*- coding: utf-8 -*-
"""Lote de 30 Reels de 27/12/2026 a 10/01/2027 (13h30 e 20h). Gera em REELS_NOVO_BLOG\\19_LOTE_27-12_a_10-01.
Textos ajustados so neste lote (sem comparativo, sem promessa, sem frete)."""
import datetime as dt, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gerar_reels_novo as g

def f(nome=None, selo=None, desc=None, bens=None):
    d = {}
    if nome: d["nome"] = nome
    if desc: d["desc"] = desc
    if bens: d["beneficios"] = bens
    return d, selo

AJ = {
 9: f(selo="25.000 mAh", desc="Power bank Anker de 25.000 mAh e 165 W, com tela digital que mostra a carga."),
 25: f(selo="90 bar", desc="Lavadora de pressão Vonder LAV 1300, de 90 bar, para calçada, carro e quintal.",
       bens=["90 bar de pressão", "Leve e fácil de manusear", "127 V ou 220 V: escolha na compra", "Marca Vonder"]),
 65: f(bens=["Conexão Bluetooth", "Entrada óptica e USB", "Barra de som para TV"]),
 70: f(bens=["Fura e parafusa com impacto", "Acessórios na maleta", "Bateria recarregável (3 a 5 h)", "Marca Vonder"]),
 90: f(nome="Cobertor Queen Sherpa Dupla Face", selo="Dupla Face com Sherpa", desc="Cobertor queen dupla face com sherpa macio, com opções de cor no anúncio.",
       bens=["Dupla face com sherpa", "Tamanho queen", "Opções de cor no anúncio"]),
 125: f(bens=["13 peças para os cuidados diários", "Estojo organizador", "Cor rosa"]),
 176: f(nome="Teclado e Mouse sem Fio Logitech MK270"),
 178: f(nome="Amazon Fire TV Stick 4K Select"),
 179: f(nome="Soundbar JBL Cinema SB595", desc="Soundbar JBL Cinema SB595 com 220 W de potência, 3.1.2 canais e Bluetooth."),
 182: f(nome="Cafeteira Dolce Gusto Mini Me 110 V"),
 183: f(nome="Liquidificador Oster OLIQ610 1400 W"),
 184: f(nome="Ventilador de Mesa Mondial 40 cm 127 V", desc="Ventilador de mesa Mondial Super Power de 40 cm com 6 pás, modelo VSP-40-B, em 127 V."),
 185: f(nome="Nível a Laser Verde 12 Linhas", bens=["12 linhas em verde", "Função autonivelante", "Suporte, tripé e controle remoto"]),
 186: f(nome="Jogo de Chaves Tramontina 12 Peças"),
 188: f(nome="Colchonete de Yoga e Pilates 10 mm"),
 189: f(nome="Garrafa Térmica Inox 1000 ml"),
 193: f(nome="Secador Taiff Black Ion 2000 W"),
 194: f(nome="Prancha Cerâmica Taiff 180°"),
 198: f(bens=["2 toalhas de banho e 2 de rosto", "100% algodão felpudo", "Marca Camesa"]),
 209: f(desc="Smartwatch de 49 mm com Bluetooth e GPS, para chamadas, notificações e treinos.",
        bens=["Bluetooth e GPS", "Tamanho de 49 mm", "Bateria de até 30 horas (segundo o anúncio)"]),
 211: f(selo="Com Cadarço", desc="Tênis masculino Olympikus Veloz 3, com cadarço para ajuste e sola antiderrapante.",
        bens=["Ajuste por cadarço", "Sola antiderrapante", "Marca Olympikus"]),
}
for n, (dados, selo) in AJ.items():
    g.FICHA_FIXA[n] = dados
    if selo: g.SELO_FATO[n] = selo

# ordem intercalada por categoria (13h30, 20h de cada dia)
ORDEM = [2,183, 70,66, 176,182, 25,193, 178,198, 188,209, 9,184, 186,140, 179,29, 189,90,
         185,194, 180,69, 98,211, 65,125, 210,128]

if __name__ == "__main__":
    ini = dt.date(2026, 12, 27)
    so = [int(a) for a in sys.argv[1:]]
    for i, n in enumerate(ORDEM):
        if so and n not in so: continue
        dia = ini + dt.timedelta(days=i // 2)
        pref = f"{i+1:02d}_{dia:%d-%m}_{'13h30' if i % 2 == 0 else '20h00'}_"
        print(g.gera("19_LOTE_27-12_a_10-01", n, pref))
