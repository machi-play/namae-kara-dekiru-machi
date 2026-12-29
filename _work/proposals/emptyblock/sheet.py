#!/usr/bin/env python3
"""sheet.jpg: rows 0 現在 / 案1 / 案2; columns: the user's town (山・6月, the angle of the screenshot) and two other towns with a bare block.
Shots: work/shots/s{v}_{town}_0.png (tools/shot.js, pose [45,38,.11]) (deviceScaleFactor 2), each scaled to the column width, then cropped (never squashed)."""
from PIL import Image, ImageDraw, ImageFont
D = '/home/user/proposals/emptyblock/work/shots/'
F = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'; f1 = ImageFont.truetype(F, 34); f2 = ImageFont.truetype(F, 22); f3 = ImageFont.truetype(F, 26)
COLS = [('山（6月）', 'yama'), ('正直（11月）', 'shocho'), ('健健（7月）', 'kenken')]
CW, CH, LW = 620, 560, 300
ROWS = [('0 現在', 0, ['家は道に面した所だけ', '使い道は先に見つかった', '空き地にかたまる']),
        ('案1', 1, ['使い道を分ける', '運動場・公園を移す', '公園・祠・家庭菜園を置く']),
        ('案2', 2, ['奥にも家を建てる', '道から路地を通し', '両側と突き当たりに家', '残りは案1と同じ'])]
H0 = 130; W = LW + CW * len(COLS) + 20; Hh = H0 + len(ROWS) * (CH + 16) + 30
im = Image.new('RGB', (W, Hh), '#f6f3ee'); d = ImageDraw.Draw(im)
d.text((20, 18), '空き地を分け合う：何もない広い空き地をなくす', font=f1, fill='#2a2622')
d.text((20, 64), '参考：街区ごとの街区公園・家庭菜園／分譲地の行き止まりの路地', font=f2, fill='#5a524a')
for k, (t, _) in enumerate(COLS): d.text((LW + k * CW + 10, H0 - 34), t, font=f3, fill='#2a2622')
def fit(p):
    s = Image.open(p).convert('RGB'); w, h = s.size; nh = round(h * CW / w); s = s.resize((CW, nh), Image.LANCZOS)
    y = max(0, (nh - CH) // 2); return s.crop((0, y, CW, y + CH))
for r, (n, v, L) in enumerate(ROWS):
    y = H0 + r * (CH + 16); d.text((20, y + 10), n, font=f1, fill='#2a2622')
    for i, l in enumerate(L): d.text((20, y + 66 + i * 34), l, font=f2, fill='#3a342e')
    for k, (_, tg) in enumerate(COLS):
        try: im.paste(fit(f'{D}s{v}_{tg}_0.png').crop((4, 0, CW - 4, CH)), (LW + k * CW, y))
        except FileNotFoundError: d.rectangle((LW + k * CW, y, LW + k * CW + CW - 8, y + CH), fill='#ece7df')
im.save('/home/user/proposals/emptyblock/sheet.jpg', quality=90); print(im.size)
