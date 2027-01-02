#!/usr/bin/env python3
"""sheet.jpg: rows 0 現在 / 案1; columns 悠が丘, 坂樹が丘, 段町 (work/shots/s{v}_{town}_0.png from tools/shot.js, pose [45,38,.11], deviceScaleFactor 2), scaled to the column width and cropped."""
from PIL import Image, ImageDraw, ImageFont
D = '/home/user/proposals/hilllookout/work/shots/'
F = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'; f1 = ImageFont.truetype(F, 34); f2 = ImageFont.truetype(F, 22); f3 = ImageFont.truetype(F, 26)
COLS = [('悠が丘（悠太）', 'yuta'), ('坂樹が丘（坂樹）', 'saka'), ('段町（段明）', 'dan')]
CW, CH, LW = 620, 560, 300
ROWS = [('0 現在', 0, ['「坂」「段」などで', '丘の町になっても', '見晴らし公園はない']),
        ('案1', 1, ['丘の町にはいつも', 'いちばん高い段に', '見晴らし公園', '名前の名所はそのまま'])]
H0 = 130; W = LW + CW * len(COLS) + 20; Hh = H0 + len(ROWS) * (CH + 16) + 30
im = Image.new('RGB', (W, Hh), '#f6f3ee'); d = ImageDraw.Draw(im)
d.text((20, 18), '丘の町にはいつも見晴らし公園', font=f1, fill='#2a2622')
d.text((20, 64), '参考：丘の上の住宅地のてっぺんの見晴らし公園（金沢の卯辰山公園の見晴らし台など）', font=f2, fill='#5a524a')
for k, (t, _) in enumerate(COLS): d.text((LW + k * CW + 10, H0 - 34), t, font=f3, fill='#2a2622')
def fit(p):
    s = Image.open(p).convert('RGB'); w, h = s.size; nh = round(h * CW / w); s = s.resize((CW, nh), Image.LANCZOS)
    y = max(0, (nh - CH) // 2); return s.crop((0, y, CW, y + CH))
for r, (n, v, L) in enumerate(ROWS):
    y = H0 + r * (CH + 16); d.text((20, y + 10), n, font=f1, fill='#2a2622')
    for i, l in enumerate(L): d.text((20, y + 66 + i * 34), l, font=f2, fill='#3a342e')
    for k, (_, tg) in enumerate(COLS):
        im.paste(fit(f'{D}s{v}_{tg}_0.png').crop((4, 0, CW - 4, CH)), (LW + k * CW, y))
im.save('/home/user/proposals/hilllookout/sheet.jpg', quality=90); print(im.size)
