# -*- coding: utf-8 -*-
"""Prepara os 108 Reels so para o Facebook em videos_facebook/ (nao publica nada):
troca direta entre as telas, sininho suave e legenda nova. Nao altera os originais.
Uso: python -X utf8 preparar_facebook.py
"""
import glob, json, math, os, struct, subprocess, wave

AQUI = os.path.dirname(os.path.abspath(__file__))
SAIDA = os.path.join(AQUI, "videos_facebook")
DUR, TAXA = 11.0, 44100
LISTA = "https://comprenolink.net/viu-no-video/"


def sininho(arq):
    am = [0.0] * int(DUR * TAXA)
    # (instante, nota): dois toques, pausa longa, mais um toque
    for ini, f in ((0.5, 1046.5), (0.85, 1318.5), (6.6, 1046.5)):
        # parciais de sino; o eco (atraso, forca) da a sensacao de distancia
        for atraso, forca in ((0.0, 1.0), (0.23, 0.45), (0.47, 0.22)):
            p = int((ini + atraso) * TAXA)
            for k in range(len(am) - p):
                t = k / TAXA
                if t > 4:
                    break
                env = min(1.0, t / 0.02)
                am[p + k] += forca * env * (math.sin(2 * math.pi * f * t) * math.exp(-1.6 * t)
                                            + 0.25 * math.sin(2 * math.pi * f * 2.76 * t) * math.exp(-4 * t))
    pico = max(abs(a) for a in am)
    vol = 10 ** (-24 / 20) / pico  # bem baixo: pico em -24 dB
    for k in range(int(0.6 * TAXA)):
        am[-1 - k] *= k / (0.6 * TAXA)
    with wave.open(arq, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(TAXA)
        w.writeframes(b"".join(struct.pack("<h", int(a * vol * 32767)) for a in am))


def main():
    os.makedirs(SAIDA, exist_ok=True)
    som = os.path.join(SAIDA, "sininho.wav")
    sininho(som)
    itens = json.load(open(os.path.join(AQUI, "anuncios_108_rascunho.json"), encoding="utf-8"))
    corte = ("[0:v]split=3[a][b][c];[a]trim=0:4.5,setpts=PTS-STARTPTS[x];[b]trim=5.0:8.0,setpts=PTS-STARTPTS[y];"
             "[c]trim=8.5:12,setpts=PTS-STARTPTS[z];[x][y][z]concat=n=3:v=1:a=0[v]")
    feitos = 0
    for a in itens:
        n = a["n_lista"]
        pastas = glob.glob(os.path.join(AQUI, "videos", "%03d_*" % n))
        assert len(pastas) == 1, (n, pastas)
        leg = open(os.path.join(pastas[0], "2_LEGENDA_REELS.txt"), encoding="utf-8-sig").read().replace("\r\n", "\n")
        velha = "👉 Link na bio para ver o produto."
        assert leg.count(velha) == 1, (n, "linha da bio")
        leg = "%s\n👆 Acesse a lista aqui\n%s" % (LISTA, leg.replace(velha, "👉 Ver o produto: " + a["link"]).strip())
        assert leg.endswith("comprenolink.net")
        base = os.path.join(SAIDA, os.path.basename(pastas[0]))
        with open(base + ".txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(leg)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", os.path.join(pastas[0], "reels.mp4"), "-i", som,
                        "-filter_complex", corte, "-map", "[v]", "-map", "1:a", "-c:v", "libx264", "-crf", "20",
                        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart",
                        base + ".mp4"], check=True)
        feitos += 1
    print("prontos:", feitos)


if __name__ == "__main__":
    main()
