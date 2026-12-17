"""Story Instagram 1080x1920 pour annoncer un nouveau post de la chaîne WhatsApp.
Modèle fixe (fond Kouakep, logo, bandeau), accroche variable, zone vide au milieu pour le sticker Lien.
Usage : python3 story_card.py "Série" "Accroche" "mot1,mot2 en or" sortie.png
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont
import quote_card as qc
W, H = 1080, 1920
D = os.path.dirname(os.path.abspath(__file__))
F = lambda n, s: ImageFont.truetype(os.path.join(D, 'fonts', n), s)
FMI = os.path.join(os.path.dirname(D), 'myquotes', 'fonts', 'BaiJamjuree-BoldItalic.ttf')
GOLD, WHITE, BLACK = (249, 181, 19), (255, 255, 255), (2, 25, 35)
LOGO = os.path.expanduser('~/logo-kouakep-v2.png') if os.path.exists(os.path.expanduser('~/logo-kouakep-v2.png')) else '/home/claude/logo-kouakep-v2.png'

def fond():
    p = os.path.join(D, 'assets', 'bg_1080x1920.jpg')
    if not os.path.exists(p):
        old = (qc.W, qc.H, qc.BG_IMG); qc.W, qc.H, qc.BG_IMG = W, H, p
        qc.build_bg(force=True); qc.W, qc.H, qc.BG_IMG = old
    return Image.open(p).convert('RGBA')

def wrap(d, mots, f, maxw):
    lines, cur = [], []
    for w in mots:
        t = ' '.join(cur + [w])
        if cur and d.textlength(t, font=f) > maxw: lines.append(cur); cur = [w]
        else: cur.append(w)
    lines.append(cur); return lines

def story(serie, accroche, ors, out):
    im = fond(); d = ImageDraw.Draw(im)
    d.rounded_rectangle((22, 22, W - 23, H - 23), radius=18, outline=GOLD + (230,), width=3)
    lg = Image.open(LOGO).convert('RGBA'); lw = 230
    lg = lg.resize((lw, int(lg.height * lw / lg.width)), Image.LANCZOS); im.alpha_composite(lg, (70, 270))
    # bandeau
    f1 = F('BaiJamjuree-Bold.ttf', 38); t1 = 'NOUVEAU SUR MA CHAÎNE WHATSAPP'
    y = 540; d.text(((W - d.textlength(t1, font=f1)) / 2, y), t1, font=f1, fill=GOLD)
    d.line((W / 2 - 40, y + 70, W / 2 + 40, y + 70), fill=GOLD, width=4)
    f2 = F('BaiJamjuree-Regular.ttf', 44)
    d.text(((W - d.textlength(serie, font=f2)) / 2, y + 100), serie, font=f2, fill=WHITE)
    # accroche
    ors = {o.strip().strip('.,!?:;').lower() for o in ors.split(',') if o.strip()}; accroche = qc.smart(accroche); serie = qc.smart(serie)
    sz = 120
    while True:
        f = F('BaiJamjuree-Bold.ttf', sz); lines = wrap(d, accroche.split(), f, 900)
        if len(lines) <= 3 or sz <= 80: break
        sz -= 6
    lh = int(sz * 1.15); ty = 800
    for ln in lines:
        x = (W - d.textlength(' '.join(ln), font=f)) / 2
        for w in ln:
            c = GOLD if w.strip('.,!?:;').lower() in ors else WHITE
            d.text((x, ty), w, font=f, fill=c); x += d.textlength(w + ' ', font=f)
        ty += lh
    # appel + zone du sticker (laissée vide)
    f3 = F('BaiJamjuree-Regular.ttf', 40); t3 = 'Le texte complet, juste ici'
    yc = max(ty + 60, 1130); d.text(((W - d.textlength(t3, font=f3)) / 2, yc), t3, font=f3, fill=WHITE)
    ax = W / 2; ay = yc + 70
    d.line((ax, ay, ax, ay + 50), fill=GOLD, width=5); d.polygon([(ax - 16, ay + 40), (ax + 16, ay + 40), (ax, ay + 62)], fill=GOLD)
    # hashtag
    fh = ImageFont.truetype(FMI, 34); tag = '#TheStreetSweeper'
    d.text((W - 150 - d.textlength(tag, font=fh), 1535), tag, font=fh, fill=GOLD)
    im.convert('RGB').save(out, quality=94); print(out, 'zone sticker vers y =', int(ay + 90), 'à', int(ay + 290))

if __name__ == '__main__':
    story(*sys.argv[1:5])
