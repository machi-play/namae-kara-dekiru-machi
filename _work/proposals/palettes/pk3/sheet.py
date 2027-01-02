#!/usr/bin/env python3
"""pk3/sheet.jpg: per town, the house(s) the user pointed at and a street view; rows 現在 / 案2 / 案3 / 案4 (shots from shot3.js, deviceScaleFactor 2)."""
import sys
from PIL import Image, ImageDraw, ImageFont
SRC = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/053378638906/scratchpad/pk3w/out'
OUT = '/home/user/proposals/palettes/pk3/sheet.jpg'
FONT = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
fT, fH, fS = ImageFont.truetype(FONT, 44), ImageFont.truetype(FONT, 30), ImageFont.truetype(FONT, 24)
ROWS = [('v0', '現在'), ('v2', '案2 実在の街並み'), ('v3', '案3 一軒に一つの色'), ('v4', '案4 町で色をそろえる')]
BLOCKS = [[('匠 れんが通り', [('tak_h', '家'), ('tak_a', 'アパート'), ('匠_st', '通り')]), ('真 港の白壁', [('shin_h', 'スクリーンショットの家'), ('真_st', '通り')])],
          [('美 パステル横丁', [('bi_h', '家'), ('bi_h2', '青い家'), ('美_st', '通り')]), ('黒 黒壁の町', [('kuro_h', 'スクリーンショットの家'), ('黒_st', '通り')])]]
CW, CH, G, LW, HH = 600, 400, 12, 230, 96
def cell(v, k):
    im = Image.open(f'{SRC}/{v}_{k}.png').convert('RGB')
    h = round(im.height * CW / im.width)
    im = im.resize((CW, h), Image.LANCZOS)  # scale to width, then crop (never squash)
    t = max(0, (h - CH) // 2)
    return im.crop((0, t, CW, t + CH))
ncol = max(sum(len(b[1]) for b in row) for row in BLOCKS)
W = LW + ncol * (CW + G) + G * len(BLOCKS[0]) + G
bh = HH + len(ROWS) * (CH + G)
H = 80 + len(BLOCKS) * (bh + 2 * G)
sh = Image.new('RGB', (W, H), '#f4f1ea'); d = ImageDraw.Draw(sh)
d.text((G, 18), '街並みの色：一軒に一つの色・町で色をそろえる（2000-05-01・昼）', font=fT, fill='#2a2620')
y0 = 80
for row in BLOCKS:
    for r, (v, t) in enumerate(ROWS):
        yy = y0 + HH + r * (CH + G)
        for i, part in enumerate(t.split(' ')):
            d.text((G, yy + CH // 2 - 30 + i * 38), part, font=fH, fill='#2a2620')
    x = LW
    for name, cols in row:
        d.text((x + 4, y0 + 4), name, font=fH, fill='#2a2620')
        for c, (k, lab) in enumerate(cols):
            xx = x + c * (CW + G)
            d.text((xx + 4, y0 + 50), lab, font=fS, fill='#5a5048')
            for r, (v, _) in enumerate(ROWS):
                sh.paste(cell(v, k), (xx, y0 + HH + r * (CH + G)))
        x += len(cols) * (CW + G) + G
    y0 += bh + 2 * G
sh.save(OUT, quality=88); print(OUT, sh.size)
