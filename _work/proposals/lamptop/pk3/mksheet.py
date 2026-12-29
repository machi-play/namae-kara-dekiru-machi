#!/usr/bin/env python3
# sheet.jpg: one row per card (現在 / 向きのある光 / 少し弱く / はっきり弱く), columns: night lamp close-up, night street with cars (behind / ahead),
# winter night car, dusk car, dusk lamp; shots from scratchpad/lt3/shot.js (DSF 2), labels in IPA Gothic
from PIL import Image, ImageDraw, ImageFont
import os
D = '/tmp/claude-0/s/053378638906/scratchpad/lt3/shots/'
ROWS = [('v0', '0 現在'), ('v3', '向きのある光'), ('v5', '少し弱く'), ('v6', 'はっきり弱く')]
COLS = [('夜', 'lamp', '夜・街灯の近く'), ('夜', 'car', '夜・車のうしろから'), ('夜', 'carf', '夜・車の前から'),
        ('冬の夜', 'car', '冬の夜・車'), ('夕方', 'car', '夕方・車'), ('夕方', 'lamp', '夕方・街灯の近く')]
TW, TH, LW, HH = 560, 400, 170, 44
F = ImageFont.truetype('/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf', 24)
im = Image.new('RGB', (LW + TW * len(COLS), HH + TH * len(ROWS)), '#1c1a17')
d = ImageDraw.Draw(im)
for j, (_, _, t) in enumerate(COLS):
    d.text((LW + j * TW + 10, 8), t, font=F, fill='#f1ece4')
for i, (v, t) in enumerate(ROWS):
    d.text((10, HH + i * TH + TH // 2 - 14), t, font=F, fill='#f1ece4')
    for j, (town, k, _) in enumerate(COLS):
        f = D + '%s_%s_%s.png' % (v, town, k)
        if os.path.exists(f):
            im.paste(Image.open(f).convert('RGB').resize((TW - 4, TH - 4), Image.LANCZOS), (LW + j * TW + 2, HH + i * TH + 2))
        else:
            d.text((LW + j * TW + 20, HH + i * TH + 20), 'なし', font=F, fill='#888')
im.save('/home/user/proposals/lamptop/pk3/sheet.jpg', quality=88)
print(im.size)
