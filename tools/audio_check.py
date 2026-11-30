#!/usr/bin/env python3
"""Controllo del fondo nel mix prima di consegnare (Manuel, 27/10: niente rumori continui sotto la voce).

Per ogni finestra di 5 s guarda le PAUSE (i tratti più bassi, dove non c'è voce) e decide se quello che resta è rumore vero
o musica (Manuel 30/11: sul lungo di arthunkal la versione vecchia segnalava come "fondo" 35 finestre su 46, quasi tutte musica).
  - livello del fondo: 10° percentile del livello a 50 ms (come prima);
  - RONZIO: righe strette a 50/60 Hz e multipli (rete elettrica, ventilatori, frigo), sopra i vicini di almeno 8 dB;
  - musica o rumore: nelle pause si misura quanta energia sta in picchi stretti (note) rispetto allo spettro liscio.
    La musica (piano, archi, voci cantate) è fatta di picchi; vento, traffico, folla, soffio e strada sono larghi e piatti;
  - BASSI: sotto 70 Hz (rombo tipo camion/vento), come prima.
Segnala solo RUMORE (fondo largo sopra soglia), RONZIO e BASSI. La musica sopra soglia è scritta ("musica") ma non conta.
    python3 tools/audio_check.py video_o_wav [--plan plan.json] [--floor -42] [--low -40] [--tonal 0.12] [-v]
Tarato il 30/11 su prove con voce vera + rumore rosa, traffico, vento, ronzio e la musica di Montaggio: il rumore ha quota
tonale <= 0.07, la musica >= 0.12 quando si sente nelle pause. Sul lungo di arthunkal: da 35 finestre su 46 a 0 con --plan
(restano solo apertura e arrivo, suono vero senza voce).
"""
import argparse, subprocess
import numpy as np

ap = argparse.ArgumentParser()
ap.add_argument("src"); ap.add_argument("--floor", type=float, default=-42); ap.add_argument("--low", type=float, default=-40)
ap.add_argument("--tonal", type=float, default=0.12, help="quota di energia in picchi oltre la quale il fondo è musica")
ap.add_argument("-v", action="store_true", help="scrive anche le misure di ogni finestra")
ap.add_argument("--plan", help="piano del montaggio (PLAN=plan.json python3 projects/<video>/build.py ...): giudica il fondo "
                "solo dove qualcuno parla; l'apertura col suono vero e i tratti di sola musica non sono rumore sotto la voce")
a = ap.parse_args()
SR = 16000
N, HOP = 4096, 1024                      # 256 ms: righe a 3.9 Hz, abbastanza per separare 50 e 60 Hz


def pcm(af):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", a.src, "-map", "0:a:0", "-ac", "1", "-ar", str(SR),
                                         "-af", af, "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)


def db50(x):
    h = SR // 20
    n = len(x) // h
    return 20 * np.log10(np.sqrt((x[:n * h].reshape(n, h) ** 2).mean(1)) + 1e-9)


def smooth(p, w):
    """Mediana mobile in frequenza: lo spettro "liscio" sotto i picchi."""
    pad = np.pad(p, w, mode="edge")
    idx = np.arange(len(p))[:, None] + np.arange(2 * w + 1)[None, :]
    return np.median(pad[idx], axis=1)


x = pcm("anull")
low = db50(pcm("lowpass=f=70,lowpass=f=70"))
H = SR // 100                                            # livello a 20 ms ogni 10 ms: prende anche le pause brevi
nf = max(0, (len(x) - 2 * H) // H + 1)
lev = np.array([10 * np.log10((x[i * H:i * H + 2 * H] ** 2).mean() + 1e-12) for i in range(nf)])
NS = 512                                                 # spettro corto (32 ms) dentro le pause: note sì, parole vicine no
ws = np.hanning(NS).astype(np.float32)
fs_ = np.fft.rfftfreq(NS, 1 / SR)
bs = (fs_ >= 180) & (fs_ <= 5000)
NL = 4096                                                # spettro lungo (righe a 3.9 Hz) per il ronzio
fl_ = np.fft.rfftfreq(NL, 1 / SR)


def hum_db(seg):
    """Ronzio della rete: almeno 3 delle prime 6 righe di 50 o 60 Hz stabili per 5 s, 10 dB sopra i vicini.
    Una nota musicale o una voce non fanno un pettine esatto e fermo di multipli di 50/60 Hz."""
    if len(seg) < NL:
        return 0.0
    n = len(seg) // NL
    p = (np.abs(np.fft.rfft(seg[:n * NL].reshape(n, NL) * np.hanning(NL), axis=1)) ** 2).mean(0)
    best = 0.0
    for h in (50, 60):
        ups = []
        for k in range(1, 7):
            j = int(round(h * k / (SR / NL)))
            near = np.r_[p[j - 10:j - 2], p[j + 3:j + 11]].mean()
            ups.append(10 * np.log10((p[j - 1:j + 2].max() + 1e-15) / (near + 1e-15)))
        best = max(best, sorted(ups)[-3])              # la terza riga più forte
    return best


def analyse(t0, t1):
    """-> (fondo dB, quota tonale nelle pause, ronzio dB). Fondo = 3° percentile del livello a 20 ms (le pause vere,
    anche brevi, tra le parole); le pause = i fotogrammi entro 3 dB dal fondo."""
    i0, i1 = int(t0 * 100), min(nf, int(t1 * 100))
    if i1 - i0 < 20:
        return None, 0.0, 0.0
    e = lev[i0:i1]
    fl = float(np.percentile(e, 2))
    q = np.where(e <= fl + 3)[0] + i0
    ps = []
    for i in q:
        c = i * H + H
        if c - NS // 2 >= 0 and c + NS // 2 <= len(x):
            ps.append(np.abs(np.fft.rfft(x[c - NS // 2:c + NS // 2] * ws)) ** 2)
    tonal = 0.0
    if ps:
        p = np.mean(ps, 0)
        sm = smooth(p, 4)
        pb, sb = p[bs], sm[bs]
        tonal = float(np.clip(pb - 2.5 * sb, 0, None).sum() / (pb.sum() + 1e-12))
    return fl, tonal, hum_db(x[int(t0 * SR):int(t1 * SR)])


SPEECH = None
if a.plan:
    import json
    pl = json.load(open(a.plan))
    SPEECH = [(sh["t"], sh["t"] + sh["d"]) for sh in pl["shots"] if sh.get("norm")]
    SPEECH += [(v["t"], v["t"] + (v["b"] - v["a"]) / v["speed"]) for v in pl["vos"]]


def voice_share(t0, t1):
    if SPEECH is None:
        return 1.0
    cov = sum(max(0.0, min(b, t1) - max(a_, t0)) for a_, b in SPEECH)
    return min(1.0, cov / (t1 - t0))


bad, n = 0, 0
T = len(x) / SR
t0 = 0.0
while t0 < T - 0.5:
    n += 1
    fl, tonal, hum = analyse(max(0.0, t0 - 2.5), t0 + 7.5)      # 10 s intorno: più probabile trovare una pausa vera
    j = int(t0 * 20)
    lo = np.percentile(low[j:j + 100], 50) if j < len(low) else -99
    tags = []
    if hum > 10:
        tags.append("RONZIO")
    if fl is not None and fl > a.floor:
        if voice_share(t0, t0 + 5) < 0.3:
            tags.append("(senza voce)")                    # suono vero o musica da soli: scelta di montaggio, non rumore
        else:
            tags.append("(musica)" if tonal >= a.tonal else "RUMORE")
    if lo > a.low:
        tags.append("BASSI")
    bad += any(t in ("RONZIO", "RUMORE", "BASSI") for t in tags)
    fs = f"{fl:6.1f} dB" if fl is not None else "   -   "
    extra = f"  tonale {tonal:4.2f}  righe {hum:4.1f} dB" if a.v else ""
    print(f"{int(t0 // 60)}:{t0 % 60:04.1f}  fondo {fs}  bassi {lo:6.1f} dB{extra}  {' '.join(tags)}")
    t0 += 5
print(f"finestre segnalate: {bad} su {n} (la musica sopra soglia non conta)")
