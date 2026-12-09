#!/usr/bin/env python3
"""TRAILER del tè nel formato nuovo (Manuel 9/12, regola in regole/pianificazione.md, note del 21/11 e del 9/12).

    python3 projects/te/trailer.py v|h        (v = 1080x1920 Short/Reel, h = 1920x1080 da condividere)
Un video a sé, 20-30 s, molto animato, che racconta in breve tutto il lungo senza dare il finale. Stile del trailer di
arthunkal (immagini forti, musica, scritte grandi Anton bianche), sottotitoli come nei reel. In fila (Manuel 9/12):
le colline a oltre 1.500 metri; "nel 1877 affittate per 3.000 rupie"; Sadish tra i filari, due-tre foglie; 26-29 chili al
giorno; le raccoglitrici che nel 2015 bloccano Munnar; il chai. Chiusura: sigla corta (logo e "Questo è Voci Vere") con
"Video completo sul canale". Motore: projects/arthunkal/rifacimento.py (Edit, voce pulita, tagli sulla voce vera).
Girato in work/te/raw (Drive 1D0vC10Ej5Uo8cns93a8aeiYJi-kU-JMw), voiceover pulito work/te/vo/vo_te_pulito.wav
(Drive montati/te/audio), parole in work/te/tr_trailer.json (tools/transcribe_segments.py).
"""
import glob, json, os, subprocess, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, f"{ROOT}/tools"); sys.path.insert(0, f"{ROOT}/projects/arthunkal")
import rifacimento as rf
from doc_render import run, dur_of

WT = f"{ROOT}/work/te"
OUT = f"{WT}/out_trailer"
os.makedirs(OUT, exist_ok=True)
rf.OUT = OUT
MUSICA = f"{ROOT}/projects/te/audio/musica_te_luce.flac"
VO = f"{WT}/vo/vo_te_pulito.wav"
DEF = rf.DEF


def C(tag):
    m = glob.glob(f"{WT}/raw/DJI_20261026{tag}_*")
    assert len(m) == 1, (tag, m)
    return m[0]


# parole (sottotitoli): riconoscimento corretto a mano dove sbaglia
_T = json.load(open(f"{WT}/tr_trailer.json"))
FIX = {"Moonnar,": "Munnar,", "Monnara": "Munnar", "raccor": "raccoglitrici", "editrici": None}


def words_of(src):
    for k, v in _T.items():
        if os.path.basename(k) == os.path.basename(src):
            out = []
            for s_ in v:
                for w, t in s_["words"]:
                    w = FIX.get(w, w)
                    if w:
                        out.append((w, t + (100.0 if k.endswith("vo11.wav") else 0.0)))
            return out
    return []


rf.words_of = words_of


def sigla_corta(W, H):
    """Gli ultimi 3.4 s della sigla con la frase della missione: da "Questo è" al logo (Manuel 9/12)."""
    out = f"{OUT}/sigla_corta_{W}x{H}.mp4"
    if os.path.exists(out):
        return out
    full = f"{ROOT}/work/sigla_studio/sigla_D_M_te_{W}x{H}.mp4"
    if not os.path.exists(full):
        clips = [(C("115803"), 1.0), (C("133721"), 72.0), (C("142545"), 1.0), (C("135527"), 3.0), (C("134442"), 1.0),
                 (C("115958"), 0.5), (C("142447"), 2.0), (C("132930"), 1.0)]
        env = dict(os.environ, SIGLA_W=str(W), SIGLA_H=str(H), SIGLA_MISSIONE="1", SIGLA_TAG="M_te",
                   SIGLA_CLIPS=";".join(f"{c}@{a}" for c, a in clips))
        subprocess.run(["python3", f"{ROOT}/projects/sigla_studio/varianti.py", "D"], env=env, check=True)
    m = json.load(open(f"{ROOT}/assets/voce/sigla_missione.json"))
    a = 0.30 + m["questo"] - 0.12
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.3f}", "-i", full, "-c:v", "libx264", "-crf", "14", "-preset", "medium",
         "-c:a", "pcm_s16le", out])
    return out


def trailer(W, H):
    e = rf.Edit(W, H, f"te_trailer_{W}x{H}")
    e.cam_speed = 1.12
    e.collect_words = True
    v = H > W
    tl = e.tl
    # scritte grandi (Manuel 9/12): nel verticale lo stile "Big" dei reel (Anton 190, si stringe da solo se non ci sta)
    big = (lambda t0, t1, txt: e.tags.append((t0, t1, txt, "Big", 420))) if v else \
          (lambda t0, t1, txt: e.title(t0, t1, txt.replace(r"\N", ": " if txt[:4].isdigit() and "KG" not in txt else " "), "Alto"))
    cx_m = 0.45 if v else 0.5

    # 1. il primo secondo: le colline, "OLTRE 1.500 METRI" e Manuel che lo dice
    e.b(C("115803"), 1.0, 0.9, speed=1.25)
    e.cam(C("115233"), [(12.0, 13.6, (C("114701"), 1.0)), (13.6, 15.3)], cx=cx_m, zooms=[1.0])
    big(0.0, 3.2, r"OLTRE\N1.500 METRI")
    # 2. la storia: 1877, 3.000 rupie
    t2 = e.t
    e.cam(C("115233"), [(41.5, 43.2), (43.2, 45.75, (C("132930"), 1.0))], cx=cx_m,      # fino a "rupie"
          zooms=[1.12])
    big(t2 + 0.5, e.t - 0.2, r"1877\N3.000 RUPIE")
    # 3. Sadish tra i filari: due, tre foglie (le sue mani)
    e.say(C("133721"), [(72.0, 74.65), (76.85, 79.1, (C("135527"), 3.0))], speed=1.05, lift=True, cx=0.6, zooms=[1.0],
          subs=[(72.0, 74.65, "Questo è il metodo di raccolta: due, tre foglie."),
                (76.85, 79.1, "Due, tre foglie: quelle di buona qualità.")])
    # 4. 26-29 chili al giorno
    t4 = e.t
    e.say(C("134520"), [(13.3, 15.95, (C("115958"), 0.5))], speed=1.05, lift=True, pad=(0.04, 0.1),
          subs=[(13.3, 15.95, "Da ventisei a ventinove chili al giorno.")])
    big(t4 + 0.2, e.t - 0.1, r"26-29 KG\NAL GIORNO")
    # 5. il 2015: le raccoglitrici bloccano Munnar (voiceover), tagli veloci tra le colline
    t5 = e.t
    f, d = rf.piece("vo11t", [(VO, [(101.72, 107.75)])], speed=1.05)
    tl.vos.append(dict(file=f, a=0, b=d, speed=1.0, t=t5 + 0.05, raw=True))
    for w, t in words_of(f"{WT}/vo/vo11.wav"):
        if 101.7 <= t < 107.7:
            e.words_.append((w, t5 + 0.05 + (t - 101.72) / 1.05 + 0.04))
    n = 5
    for (k, a) in [("135033", 0.5), ("135012", 1.0), ("113517", 0.5), ("134520", 30.0), ("115553", 0.5)][:n]:
        e.b(C(k), a, (d + 0.15) / n, speed=1.2)
    big(t5 + 0.1, t5 + 2.6, "2015")
    # 6. il chai
    e.cam(C("141707"), [(0.5, 1.72, (C("142447"), 2.5)), (2.2, 3.55, (C("142545"), 0.4))], zooms=[1.0])
    t_s = e.t
    rf.music(tl, "", 0, 0) if False else None
    tl.music(0.0, t_s + 0.2, MUSICA, offset=20.0, level=0.16, fin=0.3, fout=0.5, duck=False, norm=False)
    # 7. sigla corta e "Video completo sul canale"
    sc = sigla_corta(W, H)
    tl.clip(sc, audio=True)
    if v:
        e.tags.append((t_s + 1.0, e.t, "VIDEO COMPLETO SUL CANALE", "Tag", 1500))
    else:
        e.title(t_s + 1.0, e.t, "VIDEO COMPLETO SUL CANALE", "Promessa")
    if not v:                                                     # orizzontale: le parole di Manuel a frasi brevi
        ws = sorted(e.words_, key=lambda x: x[1]); e.words_ = []
        chunk = []
        for i, (w, t) in enumerate(ws):
            chunk.append((w, t))
            end = ws[i + 1][1] if i + 1 < len(ws) else t + 0.6
            if len(chunk) >= 5 or w[-1] in ".,!?" or end - t > 0.7:
                tl.subs.append((chunk[0][1], min(end, t + 0.8), " ".join(x for x, _ in chunk)))
                chunk = []
    out = f"{OUT}/VociVere_te_trailer_{W}x{H}.mp4"
    e.render(out)
    return out


if __name__ == "__main__":
    for w in sys.argv[1:] or ["v", "h"]:
        if w == "v":
            trailer(1080, 1920)
        elif w == "h":
            trailer(1920, 1080)
