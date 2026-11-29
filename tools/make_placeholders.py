"""Generate original, anonymous REGENS placeholder PNGs. Requires Pillow.
These are graphic placeholders, not likenesses or final AI art.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = Path(__file__).resolve().parents[1] / 'content' / 'regens'
FONT_DIR = Path('/usr/share/fonts/truetype/dejavu')
REG = str(FONT_DIR / 'DejaVuSans.ttf')
BOLD = str(FONT_DIR / 'DejaVuSans-Bold.ttf')
font = lambda n: ImageFont.truetype(BOLD, n)
small = lambda n: ImageFont.truetype(REG, n)
W, H = 1920, 1080

def background():
    im = Image.new('RGB', (W, H), (8, 10, 11))
    d = ImageDraw.Draw(im)
    for y in range(H):
        t = y / H
        d.line((0, y, W, y), fill=(int(11+12*t), int(14+8*t), int(15+4*t)))
    glow = Image.new('RGBA', (W,H)); g = ImageDraw.Draw(glow)
    g.ellipse((880,-500,2100,900), fill=(144,98,39,35))
    glow = glow.filter(ImageFilter.GaussianBlur(120))
    return Image.alpha_composite(im.convert('RGBA'), glow)

def figure(layer, x, y, scale, color):
    d = ImageDraw.Draw(layer)
    def box(a,b,c,e): return (int(x+a*scale), int(y+b*scale), int(x+c*scale), int(y+e*scale))
    def poly(points): return [(int(x+a*scale),int(y+b*scale)) for a,b in points]
    d.ellipse(box(-57,0,57,125), fill=color)
    d.polygon(poly([(-35,116),(-90,137),(-145,270),(-98,292),(-70,225),(-73,450),(72,450),(70,220),(112,298),(151,272),(93,140),(35,116)]), fill=color)
    d.polygon(poly([(-73,440),(72,440),(95,540),(-90,540)]), fill=color)

def decorate(im, label, number):
    d = ImageDraw.Draw(im)
    d.line((90,80,1830,80), fill=(165,128,66,255), width=2)
    d.text((90,100), 'FL27  /  REGENS', font=font(32), fill=(228,207,155,255))
    d.text((90,147), 'THE GAME REMEMBERS', font=small(19), fill=(155,151,135,255))
    d.text((90,795), 'REGEN  /  LEGEND', font=small(25), fill=(190,161,105,255))
    d.text((90,842), label, font=font(42), fill=(238,229,205,255))
    d.text((90,905), 'PLACEHOLDER ART  /  REPLACE WITH YOUR POSTER', font=small(19), fill=(153,151,140,255))
    d.line((90,981,1830,981), fill=(138,108,61,255), width=2)
    d.text((90,1000), 'A DIFFERENT ERA. A FAMILIAR FEELING.', font=small(17), fill=(154,149,131,255))
    d.text((1750,1000), number, font=font(17), fill=(182,154,102,255))
    return im

def make_card(label, number):
    im = background()
    layer = Image.new('RGBA',(W,H))
    figure(layer, 1260, 80, 1.65, (202,177,125,45))
    figure(layer, 1450, 390, 1.06, (177,157,119,180))
    im = Image.alpha_composite(im, layer)
    d = ImageDraw.Draw(im)
    d.line((1000,240,1790,240), fill=(144,117,72,90), width=2)
    d.line((940,290,1700,290), fill=(144,117,72,60), width=1)
    return decorate(im, label, number).convert('RGB')

def main():
    cards = []
    for line in (ROOT / 'pairs.txt').read_text(encoding='utf-8').splitlines():
        if line.startswith('pair='):
            a = line[5:].split('|')
            cards.append((a[0], a[1], a[2]))
    (ROOT/'cards').mkdir(parents=True, exist_ok=True)
    (ROOT/'intro').mkdir(parents=True, exist_ok=True)
    make_card('YOUR ART GOES HERE', '--').save(ROOT/'cards'/'placeholder.png', optimize=True)
    for i,(current, legend, name) in enumerate(cards, 1):
        make_card(current.upper() + '  /  ' + legend.upper(), f'{i:02}').save(ROOT/'cards'/name, optimize=True)
    for i in range(1,8):
        im = background()
        d = ImageDraw.Draw(im)
        d.line((110,130,1810,130), fill=(149,116,63,255), width=2)
        d.text((110,180), 'FL27', font=small(42), fill=(201,178,130,255))
        d.text((105,235), 'REGENS', font=font(155), fill=(230,211,166,255))
        d.text((115,447), 'THE GAME REMEMBERS', font=small(29), fill=(171,157,125,255))
        # Seven pre-rendered frames suggest a reveal; no runtime drawing APIs.
        for j in range(3):
            x = 890 + j*245 + max(0, (5-i)*115)
            y = 265 + j*55
            d.rounded_rectangle((x,y,x+210,y+355), radius=8, fill=(35,34,28,255), outline=(169,134,75,255), width=3)
            d.ellipse((x+75,y+55,x+135,y+115), fill=(104,94,72,255))
            d.polygon([(x+105,y+115),(x+48,y+160),(x+45,y+300),(x+165,y+300),(x+160,y+160)], fill=(104,94,72,255))
        d.text((110,920), 'A DIFFERENT ERA. A FAMILIAR FEELING.', font=small(22), fill=(151,143,124,255))
        im.convert('RGB').save(ROOT/'intro'/f'{i:03}.png', optimize=True)
    print(f'Generated {len(cards)} cards, 1 fallback and 7 intro frames')

if __name__ == '__main__': main()
