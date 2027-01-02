#!/usr/bin/env python3
"""python3 sheet.py shotdir out.jpg : grid of shots shotdir/r{row}/{tag}_0.png (rows r0..r4 = 現在 / 案1..案4; columns: stadium planter, park flower box,
tower bed, hall tree box, stadium planter at night), each scaled to the column width and cropped (centre) to the cell height, never squashed"""
import sys
from PIL import Image, ImageDraw, ImageFont
d, out = sys.argv[1], sys.argv[2]
FN = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
F, G = ImageFont.truetype(FN, 30), ImageFont.truetype(FN, 26)
COLS = [('st', 'スタジアム前の花壇'), ('pk', '公園の花壇'), ('tw', 'タワーの広場の植えこみ'), ('hl', '市役所前の木の植えます'), ('sn', 'スタジアム前の花壇（夜）')]
ROWS = [('r0', '現在'), ('r1', '案1\nパンジーと\nビオラ'), ('r2', '案2\nシクラメン'), ('r3', '案3\nクリスマス\nローズと水仙'), ('r4', '案4\n寒椿の\n植えこみ')]
W, H, LW, TH = 480, 340, 190, 100
S = Image.new('RGB', (LW + W * len(COLS), TH + H * len(ROWS)), '#f6f3ec'); D = ImageDraw.Draw(S)
D.text((14, 12), '冬も花が咲く小さな花壇（1月の昼と夜）', fill='#24231f', font=F)
for i, (_, t) in enumerate(COLS): D.text((LW + i * W + 8, 60), t, fill='#24231f', font=G)
for j, (r, t) in enumerate(ROWS):
    y = TH + j * H
    ls = t.split('\n')
    for k, ln in enumerate(ls): D.text((12, y + H // 2 - 17 * len(ls) + k * 34), ln, fill='#24231f', font=G)
    for i, (c, _) in enumerate(COLS):
        im = Image.open(f'{d}/{r}/{c}_0.png').convert('RGB'); h = round(im.height * W / im.width)
        im = im.resize((W, h), Image.LANCZOS); top = max(0, (h - H) // 2); im = im.crop((0, top, W, top + H))
        S.paste(im, (LW + i * W, y))
for i in range(1, len(COLS)): D.line([(LW + i * W, TH), (LW + i * W, S.height)], fill='#f6f3ec', width=4)
for j in range(1, len(ROWS)): D.line([(LW, TH + j * H), (S.width, TH + j * H)], fill='#f6f3ec', width=4)
S.save(out, quality=90); print(S.size)
