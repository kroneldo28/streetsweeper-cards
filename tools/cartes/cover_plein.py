"""Couverture plein cadre (vidéos filmées en bonne qualité), 2160 x 3840.
Même règles que cover_card.py (logo, cadre or, petit trait or, titre blanc puis or, #TheStreetSweeper italique or à droite,
tout dans la bande y 285..1635, rien d'écrit sous y 1440 à gauche), mais l'image de la vidéo remplit tout le fond au lieu du motif.
cover_card.py (photo dans un cadre sur le motif) reste réservé aux calls avec partage d'écran (qualité faible).
Usage : python3 cover_plein.py video.mp4 t_seconde "LIGNE 1" "LIGNE 2" sortie.jpg"""
import sys, os, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
B = os.path.dirname(os.path.abspath(__file__))
FB = os.path.join(B, 'fonts', 'BaiJamjuree-Bold.ttf'); FI = os.path.join(B, 'fonts', 'BaiJamjuree-MediumItalic.ttf')
LOGO = os.path.join(B, 'assets', 'logo.png')
GOLD = (249, 181, 19); WHITE = (255, 255, 255); S = 2; BLACK = (2, 25, 35)

def make(video, t, l1, l2, out, dy=0):
    tmp = f'/tmp/_cover_plein_{os.getpid()}.png'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', video, '-frames:v', '1', tmp], check=True)
    im = Image.open(tmp).convert('RGB').resize((1080 * S, 1920 * S), Image.LANCZOS)
    if dy:  # remonter l'image (dy négatif, en px de la base 1080x1920) pour garder le visage au-dessus du titre
        from PIL import ImageFilter
        bg = im.filter(ImageFilter.GaussianBlur(40 * S)); bg = ImageEnhance.Brightness(bg).enhance(0.5); bg.paste(im, (0, dy * S)); im = bg
    im = ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.08)).enhance(1.04).convert('RGBA')
    ov = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for y in range(0, 560 * S):  # haut sombre pour le logo
        d.line((0, y, im.width, y), fill=BLACK + (int(170 * (1 - y / (560 * S)) ** 1.5),))
    for y in range(900 * S, 1920 * S):  # bas sombre pour le titre
        d.line((0, y, im.width, y), fill=BLACK + (int(225 * min(1, (y - 900 * S) / (330 * S))),))
    im = Image.alpha_composite(im, ov); d = ImageDraw.Draw(im)
    d.rectangle([28 * S, 28 * S, (1080 - 28) * S, (1920 - 28) * S], outline=GOLD, width=4)
    lg = Image.open(LOGO).convert('RGBA'); lw = 230 * S
    lg = lg.resize((lw, int(lg.height * lw / lg.width)), Image.LANCZOS); im.alpha_composite(lg, (70 * S, 320 * S - lg.height // 2))
    size = 112 * S
    while max(d.textlength(l1, font=ImageFont.truetype(FB, size)), d.textlength(l2, font=ImageFont.truetype(FB, size))) > 940 * S: size -= 4
    f = ImageFont.truetype(FB, size)
    d.rectangle([70 * S, 1165 * S, 170 * S, 1171 * S], fill=GOLD)
    y = 1190 * S
    d.text((70 * S, y), l1, font=f, fill=WHITE, stroke_width=3, stroke_fill=BLACK)
    d.text((70 * S, y + int(size * 1.05)), l2, font=f, fill=GOLD, stroke_width=3, stroke_fill=BLACK)
    ft = ImageFont.truetype(FI, 40 * S); tag = '#TheStreetSweeper'
    d.text((1010 * S - d.textlength(tag, font=ft), 1540 * S), tag, font=ft, fill=GOLD)
    im.convert('RGB').save(out, quality=93)

if __name__ == '__main__':
    v, t, l1, l2, out = sys.argv[1:6]
    make(v, float(t), l1, l2, out, int(sys.argv[6]) if len(sys.argv) > 6 else 0)
