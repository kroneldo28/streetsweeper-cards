"""Couverture de reel Kouakep (charte 3 + brief 6 bis), 2160 x 3840.
Fond Rich Black + motif à 43 %, cadre or, logo, photo de Ronel tirée de la vidéo
avec liseré or, petit trait or puis titre (blanc + or), #TheStreetSweeper italique or à droite.
Tout ce qui compte tient dans la bande y 285..1635 (base 1080 x 1920) que montre la grille Instagram,
sans écrit dans les zones que les grilles couvrent (vues en bas à gauche sous y 1440, icônes en haut à droite).
Usage : python3 cover_card.py video.mp4 t_seconde "LIGNE 1" "LIGNE 2" sortie.jpg x0,y0,x1,y1
(rectangle source dans l'image 1080 x 1920 de la vidéo : la boîte du call, ou la zone du visage)."""
import sys, os, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageOps
B = os.path.dirname(os.path.abspath(__file__))
FB = os.path.join(B, 'fonts', 'BaiJamjuree-Bold.ttf'); FI = os.path.join(B, 'fonts', 'BaiJamjuree-MediumItalic.ttf')
BG = os.path.join(B, 'assets', 'bg_1080x1920.jpg')
LOGO = '/home/claude/logo-kouakep-v2.png' if os.path.exists('/home/claude/logo-kouakep-v2.png') else os.path.expanduser('~/logo-kouakep-v2.png')
GOLD = (249, 181, 19); WHITE = (255, 255, 255); S = 2

def make(video, t, l1, l2, out, rect):
    tmp = '/tmp/_cover_frame.png'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', video, '-frames:v', '1', tmp], check=True)
    fr = Image.open(tmp).convert('RGB').resize((1080, 1920))
    x0, y0, x1, y1 = rect
    ph = ImageOps.fit(fr.crop((x0, y0, x1, y1)), (940 * S, 700 * S), Image.LANCZOS, centering=(0.5, 0.4))
    im = Image.open(BG).convert('RGB').resize((1080 * S, 1920 * S), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    im.paste(ph, (70 * S, 420 * S))
    d.rectangle([70 * S - 3, 420 * S - 3, 1010 * S + 2, 1120 * S + 2], outline=GOLD, width=6)
    d.rectangle([28 * S, 28 * S, (1080 - 28) * S, (1920 - 28) * S], outline=GOLD, width=4)
    lg = Image.open(LOGO).convert('RGBA'); lw = 230 * S
    lg = lg.resize((lw, int(lg.height * lw / lg.width)), Image.LANCZOS); im.paste(lg, (70 * S, 320 * S - lg.height // 2), lg)
    size = 112 * S
    while max(d.textlength(l1, font=ImageFont.truetype(FB, size)), d.textlength(l2, font=ImageFont.truetype(FB, size))) > 940 * S: size -= 4
    f = ImageFont.truetype(FB, size)
    d.rectangle([70 * S, 1165 * S, 170 * S, 1171 * S], fill=GOLD)
    y = 1190 * S
    d.text((70 * S, y), l1, font=f, fill=WHITE); d.text((70 * S, y + int(size * 1.05)), l2, font=f, fill=GOLD)
    ft = ImageFont.truetype(FI, 40 * S); tag = '#TheStreetSweeper'
    d.text((1010 * S - d.textlength(tag, font=ft), 1540 * S), tag, font=ft, fill=GOLD)
    im.save(out, quality=93)

if __name__ == '__main__':
    v, t, l1, l2, out, r = sys.argv[1:7]
    make(v, float(t), l1, l2, out, [int(x) for x in r.split(',')])
