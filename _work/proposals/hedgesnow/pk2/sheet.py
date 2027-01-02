#!/usr/bin/env python3
"""python3 sheet.py shotdir out.jpg : grid of shots {row}_{col}.png (cols: city hall near, a little away, park ring hedge, heart garden round bushes) (rows r0 r1 r2 = 現在 / 案1 / 案2), each scaled to the column width and cropped (centre) to the cell height, never squashed"""
import sys
from PIL import Image, ImageDraw, ImageFont
d, out = sys.argv[1], sys.argv[2]
FN = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
F, G = ImageFont.truetype(FN, 30), ImageFont.truetype(FN, 26)
COLS = ['近く', '少しはなれて', 'ほかの生垣（公園）', '丸い植えこみ（ハート広場）']
ROWS = [('r0', '0\n現在'), ('r1', '案1\n上にふんわり'), ('r2', '案2\n雪の多い日')]
W, H, LW, TH = 480, 360, 200, 100
S = Image.new('RGB', (LW + W * len(COLS), TH + H * len(ROWS)), '#f6f3ec'); D = ImageDraw.Draw(S)
D.text((14, 12), '冬の生垣・植えこみの雪（府野 1月 昼／公園は冬浜 12月／ハート広場は雪菜が丘 1月）', fill='#24231f', font=F)
for i, t in enumerate(COLS): D.text((LW + i * W + 8, 60), t, fill='#24231f', font=G)
for j, (r, t) in enumerate(ROWS):
    y = TH + j * H
    for k, ln in enumerate(t.split('\n')): D.text((12, y + H // 2 - 34 + k * 34), ln, fill='#24231f', font=G)
    for i in range(len(COLS)):
        im = Image.open(f'{d}/{r}_{i}.png').convert('RGB'); h = round(im.height * W / im.width)
        im = im.resize((W, h), Image.LANCZOS); top = max(0, (h - H) // 2); im = im.crop((0, top, W, top + H))
        S.paste(im, (LW + i * W, y))
for i in range(1, len(COLS)): D.line([(LW + i * W, TH), (LW + i * W, S.height)], fill='#f6f3ec', width=4)
for j in range(1, len(ROWS)): D.line([(LW, TH + j * H), (S.width, TH + j * H)], fill='#f6f3ec', width=4)
S.save(out, quality=90); print(S.size)
