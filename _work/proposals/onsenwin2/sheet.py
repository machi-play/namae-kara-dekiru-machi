#!/usr/bin/env python3
"""sheet.py out.jpg "title" "col1|col2|..." "row label=a.png,b.png,..." ...  : one row per variant, one column per view;
each shot is scaled to cover its cell (to the cell's width, or to its height if it would then be too short) and cropped about its centre, never squashed."""
import os, sys
from PIL import Image, ImageDraw, ImageFont
F = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
out, title, cols = sys.argv[1], sys.argv[2], sys.argv[3].split('|')
rows = [a.split('=', 1) for a in sys.argv[4:]]
W, H, LW, TH, CH, G = 640, 480, 250, 60, 40, 10
img = Image.new('RGB', (LW + len(cols) * (W + G) + G, TH + CH + len(rows) * (H + G) + G), '#f6f3ee')
d = ImageDraw.Draw(img)
d.text((14, 12), title, font=ImageFont.truetype(F, 32), fill='#2a2622')
f, fr = ImageFont.truetype(F, 24), ImageFont.truetype(F, 28)
for ci, c in enumerate(cols):
    d.text((LW + ci * (W + G) + 6, TH + 6), c, font=f, fill='#2a2622')
for ri, (lab, ps) in enumerate(rows):
    y = TH + CH + ri * (H + G)
    d.multiline_text((12, y + H // 2 - 40), lab.replace('\\n', '\n'), font=fr, fill='#2a2622', spacing=6)
    for ci, p in enumerate(ps.split(',')):
        im = Image.open(p).convert('RGB')
        k = max(W / im.width, H / im.height)
        im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
        l, t = (im.width - W) // 2, (im.height - H) // 2
        img.paste(im.crop((l, t, l + W, t + H)), (LW + ci * (W + G), y))
img.save(out, quality=88)
print(out, img.size)
