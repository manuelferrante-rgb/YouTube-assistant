# Miniature v4 del tè (Copy, 9/12, richiesta di Manuel): "IL TÈ CHE BEVI OGNI GIORNO" + sottotitolo "DI CHI SONO",
# Sadish tra i filari che guarda in camera, la raccolta, e Manuel che si vede un po'. 2 in italiano (Test e confronto)
# + 1 in inglese. Fotogrammi dal girato originale (Drive cartella del tè):
#   133721 a 112.5 s (Sadish con le foglie appena raccolte, colline larghe; scritta in basso) e a 39.5 s (Sadish con le mani tra le foglie),
#   120307 a 6.8 s (Manuel in selfie tra le colline, scontornato).
#   python3 copioni/te_miniature/v4.py   (fotogrammi in work/te/src, modello in work/models)
import sys, os
sys.path.insert(0, 'copioni/miniature_v3')
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import miniature_v3 as mv
W, H = mv.W, mv.H
S = 'work/te/src/'
OUT = 'copioni/te_miniature/v4/'
GOLD = (214, 176, 112)

def cutout(path, cx, cy, zoom):
    im = mv.crop(Image.open(path).convert('RGB'), cx, cy, zoom)
    g = mv.grade(im).convert('RGBA'); g.putalpha(mv.mask(im)); return g

def text(out, big, small, top=True):
    # fascia scura in basso, sottotitolo oro piccolo sopra, titolo enorme bianco su una riga
    # in alto, sul cielo: i volti restano liberi (titolo sopra, sottotitolo oro sotto)
    rows = np.arange(H)[:, None] if top else (H - 1 - np.arange(H))[:, None]
    g = np.zeros((H, W), np.float32); g[:] = np.clip((H * 0.42 - rows) / (H * 0.42), 0, 1) ** 1.2 * 0.72
    out = Image.composite(Image.new('RGBA', (W, H), (0, 0, 0, 255)), out, Image.fromarray((g * 255).astype('uint8')))
    d = ImageDraw.Draw(out)
    fb = mv.fit(big, mv.ANTON, W - 110, max_h=112); bb = d.textbbox((0, 0), big, font=fb)
    y = 20 - bb[1]; x = (W - (bb[2] - bb[0])) // 2 - bb[0]
    fs = mv.fit(small, mv.ANTON, int((bb[2] - bb[0]) * 0.72), max_h=50); sb = d.textbbox((0, 0), small, font=fs)
    ys = y + bb[3] + 10 - sb[1]; xs = (W - (sb[2] - sb[0])) // 2 - sb[0]
    if not top:                  # in basso: sottotitolo sopra, titolo sotto
        y = H - 34 - bb[3]; ys = y + bb[1] - 12 - sb[3]
    # due righe d'oro ai lati del sottotitolo
    lw = 70; ly = ys + (sb[1] + sb[3]) // 2
    d.line([(xs - 24 - lw, ly), (xs - 24, ly)], fill=GOLD, width=4)
    d.line([(xs + (sb[2] - sb[0]) + 24, ly), (xs + (sb[2] - sb[0]) + 24 + lw, ly)], fill=GOLD, width=4)
    mv.shadow_text(out, (xs, ys), [(small, GOLD)], fs, 6)
    mv.shadow_text(out, (x, y), [(big, mv.WHITE)], fb)
    return out

def make(name, bg, cx, cy, zoom, man_h, man_x, big, small, flip=False, man_bottom=H, top=True):
    base = mv.grade(mv.crop(Image.open(S + bg).convert('RGB'), cx, cy, zoom), flip=flip).convert('RGBA')
    m = cutout(S + 'm_6.8.png', 0.5, 0.5, 1.0)
    m = m.crop(m.getchannel('A').point(lambda v: 255 if v > 60 else 0).getbbox())
    m = m.resize((int(m.width * man_h / m.height), man_h), Image.LANCZOS)
    # ombra morbida dietro Manuel, poi Manuel; il bordo in basso sfuma nei cespugli
    a = np.asarray(m.getchannel('A'), np.float32)
    a *= np.clip((m.height - 1 - np.arange(m.height)) / 40.0, 0, 1)[:, None]
    m.putalpha(Image.fromarray(a.astype('uint8')))
    pos = (man_x, man_bottom - m.height)
    sh = Image.new('L', (W, H), 0); sh.paste(m.getchannel('A'), pos)
    s_ = Image.new('RGBA', (W, H), (0, 0, 0, 0)); s_.putalpha(sh.filter(ImageFilter.GaussianBlur(25)).point(lambda v: int(v * .45)))
    base.alpha_composite(s_); base.alpha_composite(m, pos)
    out = text(base, big, small, top)
    os.makedirs(OUT, exist_ok=True); o = OUT + name + '.jpg'
    out.convert('RGB').save(o, quality=93); return o

IT = ('IL TÈ CHE BEVI OGNI GIORNO', 'E DI CHI SONO QUESTE COLLINE?')
EN = ('THE TEA YOU DRINK EVERY DAY', 'AND WHO OWNS THESE HILLS?')
fs = [make('1_sadish_colline_it', 's_112.5.png', 0.5, 0.5, 1.0, 250, 960, *IT, man_bottom=560, top=False),
      make('2_sadish_raccolta_it', 's_39.5.png', 0.62, 0.0, 1.12, 280, 70, *IT),
      make('1_sadish_colline_en', 's_112.5.png', 0.5, 0.5, 1.0, 250, 960, *EN, man_bottom=560, top=False)]
sheet = Image.new('RGB', (W * 3 + 40, H + 20), (20, 20, 20))
for i, f in enumerate(fs): sheet.paste(Image.open(f), (10 + i * (W + 10), 10))
sheet.resize((sheet.width // 2, sheet.height // 2)).save(OUT + '00_tutte.jpg', quality=85)
print(fs)
