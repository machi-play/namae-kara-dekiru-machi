#!/usr/bin/env python3
"""sheet.jpg: rows 春/夏/秋/冬 (one town each), columns 0 現在 / 案1 / 案2: the garden close up (work/shots2/s{v}_{season}_1.png, deviceScaleFactor 2), scaled to the column width and cropped (never squashed)."""
from PIL import Image, ImageDraw, ImageFont
D = '/home/user/proposals/kitchengarden/work/shots2/'
F = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'; f1 = ImageFont.truetype(F, 34); f2 = ImageFont.truetype(F, 22); f3 = ImageFont.truetype(F, 26)
COLS = [('0 現在', 0), ('案1 畝と支柱の菜園', 1), ('案2 貸し農園', 2)]
ROWS = [('春', 'spr', '結（5月）'), ('夏', 'sum', '正（6月）'), ('秋', 'aut', '希愛（10月）'), ('冬', 'win', '彗（2月）')]
CW, CH, LW = 640, 560, 200
H0 = 130; W = LW + CW * len(COLS) + 20; Hh = H0 + len(ROWS) * (CH + 16) + 30
im = Image.new('RGB', (W, Hh), '#f6f3ee'); d = ImageDraw.Draw(im)
d.text((20, 18), '家庭菜園：季節ごとに近くで見る', font=f1, fill='#2a2622')
d.text((20, 64), '参考：住宅地の家庭菜園（案1）／市民農園・貸し農園（案2）', font=f2, fill='#5a524a')
for k, (t, _) in enumerate(COLS): d.text((LW + k * CW + 10, H0 - 34), t, font=f3, fill='#2a2622')
def fit(p):
    s = Image.open(p).convert('RGB'); w, h = s.size; nh = round(h * CW / w); s = s.resize((CW, nh), Image.LANCZOS)
    y = max(0, (nh - CH) // 2); return s.crop((0, y, CW, y + CH))
for r, (n, tg, town) in enumerate(ROWS):
    y = H0 + r * (CH + 16); d.text((20, y + 10), n, font=f1, fill='#2a2622'); d.text((20, y + 60), town, font=f2, fill='#3a342e')
    for k, (_, v) in enumerate(COLS):
        try: im.paste(fit(f'{D}s{v}_{tg}_{0 if v == 0 else 1}.png').crop((4, 0, CW - 4, CH)), (LW + k * CW, y))
        except FileNotFoundError: d.rectangle((LW + k * CW, y, LW + k * CW + CW - 8, y + CH), fill='#ece7df')
im.save('/home/user/proposals/kitchengarden/sheet.jpg', quality=90); print(im.size)
