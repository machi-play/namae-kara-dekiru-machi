#!/usr/bin/env python3
"""sheet_landmark.jpg: 山（6月）, the user's 山あい town with the torii. Columns: 案1 before this change / 案1 now / 案2 now; rows: the whole town
(pose [45,38,.11], the screenshot's angle) and the torii's block up close. Shots: work/shots_lm/{o1,n1,n2}_yama_{0,1}.png (tools/shot.js), scaled, then cropped."""
from PIL import Image, ImageDraw, ImageFont
D = '/home/user/proposals/emptyblock/work/shots_lm/'
F = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'; f1 = ImageFont.truetype(F, 34); f2 = ImageFont.truetype(F, 22); f3 = ImageFont.truetype(F, 26)
COLS = [('前の案1', 'o1', ['鳥居の区画に', '運動場と遊具']), ('新しい案1', 'n1', ['鳥居の区画は', '運動場一つと木だけ', '遊具は左の空き地へ']),
        ('新しい案2', 'n2', ['案1と同じ決まり', '路地と家は左の区画だけ'])]
ROWS = [('町全体', 0), ('鳥居のまわり', 1)]
CW, CH, LW = 620, 560, 200
H0 = 230; W = LW + CW * len(COLS) + 20; Hh = H0 + len(ROWS) * (CH + 16) + 30
im = Image.new('RGB', (W, Hh), '#f6f3ee'); d = ImageDraw.Draw(im)
d.text((20, 18), '名所のある区画は、名所と運動場一つで十分', font=f1, fill='#2a2622')
d.text((20, 64), '山（6月）：鳥居の区画から遊具をほかの空き地へ移し、ふやすものは置かない', font=f2, fill='#5a524a')
for k, (t, _, L) in enumerate(COLS):
    x = LW + k * CW + 10; d.text((x, H0 - 130), t, font=f3, fill='#2a2622')
    for i, l in enumerate(L): d.text((x, H0 - 92 + i * 28), l, font=f2, fill='#3a342e')
def fit(p):
    s = Image.open(p).convert('RGB'); w, h = s.size; nh = round(h * CW / w); s = s.resize((CW, nh), Image.LANCZOS)
    y = max(0, (nh - CH) // 2); return s.crop((0, y, CW, y + CH))
for r, (n, v) in enumerate(ROWS):
    y = H0 + r * (CH + 16); d.text((20, y + 10), n, font=f3, fill='#2a2622')
    for k, (_, tg, _) in enumerate(COLS):
        try: im.paste(fit(f'{D}{tg}_yama_{v}.png').crop((4, 0, CW - 4, CH)), (LW + k * CW, y))
        except FileNotFoundError: d.rectangle((LW + k * CW, y, LW + k * CW + CW - 8, y + CH), fill='#ece7df')
im.save('/home/user/proposals/emptyblock/sheet_landmark.jpg', quality=90); print(im.size)
