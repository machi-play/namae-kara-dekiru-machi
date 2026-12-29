#!/usr/bin/env python3
"""pk2/sheet.jpg: rows 0 現在 / 案A / 中間, two views (こちらから / 反対から) of 都子が丘 2000-05-01, then the same for 彩虹台 2000-07-01.
Shots (1600x1200, DSF 2) from w/shot2.js; each is scaled to the cell width, then cropped to the cell height (never squashed)."""
from PIL import Image, ImageDraw
from PIL import ImageFont
import pathlib
H = pathlib.Path(__file__).parent
SH = H / 'w' / 'shots'
F = lambda n: ImageFont.truetype('/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf', n)
CW, CH, PAD, LW = 560, 420, 10, 250
ROWS = [('v0', '0\n現在'), ('v1', '案A\n段々の住宅地'), ('v2', '中間\n案Aの家を半分ぐらい')]
TOWNS = [('miyako', '丘の上の町（都子が丘）の上の段：0 現在／案A／中間', {'v1': 6, 'v2': 2}),
         ('saiko', 'もうひとつの丘の上の町（彩虹台）', {'v1': 10, 'v2': 5})]

def cell(p):
    im = Image.open(p).convert('RGB').crop((150, 0, 1450, 1200))  # the town's width (sides of open sky off), still uniform scale below
    h = round(im.height * CW / im.width)
    im = im.resize((CW, h), Image.LANCZOS)
    t = 40  # crop from near the top: the town, not the rock under it
    return im.crop((0, t, CW, t + CH))

TT, HH = 56, 40
blk = TT + HH + len(ROWS) * (CH + PAD)
W = LW + 2 * (CW + PAD) + PAD
img = Image.new('RGB', (W, len(TOWNS) * blk + PAD), '#f6f3ee')
d = ImageDraw.Draw(img)
y = 0
for tag, title, n in TOWNS:
    d.text((16, y + 14), title, fill='#2a2622', font=F(28))
    for k, lab in enumerate(['こちらから', '反対から']):
        d.text((LW + k * (CW + PAD) + 8, y + TT + 6), lab, fill='#2a2622', font=F(22))
    yy = y + TT + HH
    for v, lab in ROWS:
        txt = lab + (f'\n（上の段の家\n　{n[v]}けん）' if v in n else '\n（上の段の家\n　0けん）')
        d.multiline_text((14, yy + CH // 2 - 50), txt, fill='#2a2622', font=F(22), spacing=8)
        for k, s in enumerate('ab'):
            img.paste(cell(SH / f'{v}_{tag}_{s}.png'), (LW + k * (CW + PAD), yy))
        yy += CH + PAD
    y += blk
img.save(H / 'sheet.jpg', quality=90)
print('sheet', img.size)
