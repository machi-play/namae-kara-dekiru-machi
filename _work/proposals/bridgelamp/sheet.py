#!/usr/bin/env python3
"""python3 sheet.py shotdir out.jpg : 現在 vs each variant. Rows: winter day, summer day, night (shots {w,s,n}{variant}_{col}.png); columns: close-up, the user's angle, far view.
Each shot is scaled to the column width and cropped (centre) to the cell height, never squashed."""
import sys
from PIL import Image, ImageDraw, ImageFont
d, out = sys.argv[1], sys.argv[2]
FN = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
F, G, S = ImageFont.truetype(FN, 30), ImageFont.truetype(FN, 24), ImageFont.truetype(FN, 22)
COLS = ['近く', 'ふだん見る角度', '遠く']
VARS = [(0, '現在'), (1, '和風の灯具'), (2, '洋風の灯具')]
ROWS = [('w', '冬の昼'), ('s', '夏の昼'), ('n', '冬の夜')]
W, H, LW, TH, GH = 400, 300, 150, 56, 66
nc = len(COLS) * len(VARS)
SH = Image.new('RGB', (LW + W * nc, TH + GH + H * len(ROWS)), '#f6f3ec'); D = ImageDraw.Draw(SH)
D.text((14, 14), '橋の上の明かり（冬川・川・夜川）', fill='#24231f', font=F)
for vi, (v, vt) in enumerate(VARS):
    x0 = LW + vi * len(COLS) * W
    D.text((x0 + 10, TH), vt, fill='#24231f', font=F)
    for ci, ct in enumerate(COLS): D.text((x0 + ci * W + 10, TH + 38), ct, fill='#24231f', font=S)
for ri, (r, rt) in enumerate(ROWS):
    y = TH + GH + ri * H
    D.text((14, y + H // 2 - 14), rt, fill='#24231f', font=G)
    for vi, (v, _) in enumerate(VARS):
        for ci in range(len(COLS)):
            im = Image.open(f'{d}/{r}{v}_{ci}.png').convert('RGB'); h = round(im.height * W / im.width)
            im = im.resize((W, h), Image.LANCZOS); top = max(0, (h - H) // 2); im = im.crop((0, top, W, top + H))
            SH.paste(im, (LW + (vi * len(COLS) + ci) * W, y))
for i in range(1, nc): D.line([(LW + i * W, TH + GH), (LW + i * W, SH.height)], fill='#f6f3ec', width=8 if i % len(COLS) == 0 else 3)
for j in range(1, len(ROWS)): D.line([(LW, TH + GH + j * H), (SH.width, TH + GH + j * H)], fill='#f6f3ec', width=3)
SH.save(out, quality=90); print(SH.size)
