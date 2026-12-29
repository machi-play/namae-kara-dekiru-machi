#!/usr/bin/env python3
"""sheet.jpg: rows 案1 実物大（いま）/ 公園案1 / 公園案2; columns: the user's angle, top view, the slide close up, winter (January). Shots: scratchpad/park/{s,w}{1,2,3}_{ua,top}.png (deviceScaleFactor 2; the close-up is a crop of the user's angle at full resolution); each cropped to the park, scaled to the column width, then cropped (never squashed)."""
from PIL import Image, ImageDraw, ImageFont
D = '/tmp/claude-0/s/053378638906/scratchpad/park/'
F = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'; f1 = ImageFont.truetype(F, 34); f2 = ImageFont.truetype(F, 22); f3 = ImageFont.truetype(F, 26)
CW, CH, LW = 700, 295, 400
COLS = [('いつもの角度', 's', 'ua', (140, 440, 1728, 1110)), ('上から', 's', 'top', (140, 440, 1728, 1110)), ('すべり台を近くで', 's', 'ua', (780, 500, 1720, 1090)), ('冬（1月・鯨町）', 'w', 'ua', (140, 440, 1728, 1110))]
ROWS = [('案1 実物大（いま）', 1, ['すべる所が長い', '台に手すりがない', 'ベンチが出口の前', '砂場あり']),
        ('公園案1', 2, ['台に手すり・はしごに手すり', 'すべる所を短く','（平らな出だし・坂・平らな出口）', 'ブランコに低い柵', 'ベンチは柵の外で','ブランコの方を向く', '砂場はなくす']),
        ('公園案2', 3, ['遊具は公園案1と同じ', 'ベンチを入口寄りのまん中に', 'ブランコとすべり台の','両方が見える'])]
H0 = 130; W = LW + CW * len(COLS) + 20; Hh = H0 + len(ROWS) * (CH + 16) + 50
im = Image.new('RGB', (W, Hh), '#f6f3ee'); d = ImageDraw.Draw(im)
d.text((20, 18), '児童公園：すべり台・ブランコ・ベンチ（都子が丘・昼）', font=f1, fill='#2a2622')
d.text((20, 64), '参考：近所の児童公園のすべり台とブランコ（遊具のまわりの安全な空き）', font=f2, fill='#5a524a')
for k, (t, *_) in enumerate(COLS): d.text((LW + k * CW + 10, H0 - 34), t, font=f3, fill='#2a2622')
def fit(p, box):
    s = Image.open(p).convert('RGB').crop(box); w, h = s.size; nh = round(h * CW / w); s = s.resize((CW, nh), Image.LANCZOS)
    y = max(0, (nh - CH) // 2); return s.crop((0, y, CW, y + CH))
for r, (n, v, L) in enumerate(ROWS):
    y = H0 + r * (CH + 16); d.text((20, y + 10), n, font=f1, fill='#2a2622')
    for i, l in enumerate(L): d.text((20, y + 66 + i * 34), l, font=f2, fill='#3a342e')
    for k, (_, a, b, box) in enumerate(COLS):
        try: im.paste(fit(f'{D}{a}{v}_{b}.png', box).crop((5, 0, CW - 5, CH)), (LW + k * CW, y))
        except FileNotFoundError: d.rectangle((LW + k * CW, y, LW + k * CW + CW - 8, y + CH), fill='#ece7df')
im.save('/home/user/proposals/lotscale/park/sheet.jpg', quality=90); print(im.size)
