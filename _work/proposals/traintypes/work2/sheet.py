# sheet.jpg: the current train, the first express, the three new expresses (特急A/B/C) and the commuter train stopped at the platform with the doors open (day), and at night
# before and after the night lift (--nightface). Each picture is scaled to the column's width, then cropped to the row's height about its middle.
from PIL import Image, ImageDraw, ImageFont
import os
D = os.path.dirname(os.path.abspath(__file__)) + '/'
FT = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
F, F2, F3 = ImageFont.truetype(FT, 26), ImageFont.truetype(FT, 21), ImageFont.truetype(FT, 30)
CW, LW, TH = 400, 230, 46
cols = [('cur', '現在の電車'), ('ltd', '前の特急'), ('ltdA', '特急A'), ('ltdB', '特急B'), ('ltdC', '特急C'), ('com', '通勤電車')]
day = {'cur': 'out_r2/day_cur', 'ltd': 'out_r2/day_ltd', 'com': 'out_r2/day_com', 'ltdA': 'out_r1/day_ltdA', 'ltdB': 'out_r1/day_ltdB', 'ltdC': 'out_r1/day_ltdC'}
aft = {'cur': 'out_r1/nightA_cur', 'ltd': 'out_r2/nightA_ltd', 'com': 'out_r2/nightA_com', 'ltdA': 'out_r1/nightA_ltdA', 'ltdB': 'out_r1/nightA_ltdB', 'ltdC': 'out_r1/nightA_ltdC'}
bef = {'cur': 'out_r3/nightB_cur', 'com': 'out_r3/nightB_com', 'ltdA': 'out_r3/nightB_ltdA'}
rows = [('昼', None), ('昼・ななめ前から', (day, 'F', 290)), ('昼・ホームから（ドアが開いている）', (day, 'P', 220)), ('昼・ドアのところ', (day, 'D', 250)), ('昼・町といっしょに', (day, 'B', 190)),
        ('夜（前：今のまま／後：明るくした）', None),
        ('夜・正面　前', (bef, 'N', 290)), ('夜・正面　後', (aft, 'N', 290)), ('夜・ななめ前　前', (bef, 'F', 290)), ('夜・ななめ前　後', (aft, 'F', 290)),
        ('夜・町といっしょに　前', (bef, 'B', 190)), ('夜・町といっしょに　後', (aft, 'B', 190))]
SH = 50


def cell(p, h):
    im = Image.open(D + p).convert('RGB')
    im = im.resize((CW, round(im.height * CW / im.width)), Image.LANCZOS)
    t = max(0, (im.height - h) // 2)
    return im.crop((0, t, CW, t + h))


H = TH + sum(SH if r[1] is None else r[1][2] for r in rows)
S = Image.new('RGB', (LW + CW * len(cols), H), 'white'); d = ImageDraw.Draw(S)
for j, (c, t) in enumerate(cols):
    d.text((LW + j * CW + 12, 10), t, font=F, fill='black')
y = TH
for t, r in rows:
    if r is None:
        d.rectangle((0, y, S.width, y + SH), fill='#ece6da'); d.text((12, y + 10), t, font=F3, fill='black'); y += SH; continue
    src, v, h = r
    d.text((10, y + h // 2 - 12), t if len(t) < 11 else t[:10], font=F2, fill='black')
    if len(t) >= 11:
        d.text((10, y + h // 2 + 14), t[10:], font=F2, fill='black')
    for j, (c, _) in enumerate(cols):
        if c in src and os.path.exists(D + '%s_open_%s.png' % (src[c], v)):
            S.paste(cell('%s_open_%s.png' % (src[c], v), h), (LW + j * CW, y))
        else:
            d.rectangle((LW + j * CW, y, LW + (j + 1) * CW - 1, y + h - 1), fill='#f4f1ea'); d.text((LW + j * CW + 20, y + h // 2 - 12), '（この画像はなし）', font=F2, fill='#7a7468')
    y += h
for j in range(1, len(cols)):
    d.line((LW + j * CW, TH, LW + j * CW, H), fill='white', width=3)
S.save('/home/user/proposals/traintypes/sheet2.jpg', quality=88); print(S.size)
