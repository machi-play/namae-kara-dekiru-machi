#!/usr/bin/env python3
"""sheet_bridge.jpg: A) the bridge close up (rows 前の案1 / 案1a / 案1b; columns side, three-quarter, close, night, winter); B) the train leaving at the island's edge (rows 現在 / 案1a)."""
from PIL import Image, ImageDraw, ImageFont
W = '/home/user/proposals/trackends/work2/'
F = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
CW, CH, LW, TH, G = 560, 350, 170, 44, 6
f1, f2, f3 = ImageFont.truetype(F, 22), ImageFont.truetype(F, 24), ImageFont.truetype(F, 30)
A_COLS = [('side', '駅香 川の上から（横）'), ('tq', '駅香 ななめ上から（電車がわたる）'), ('close', '駅香 橋脚のそば'), ('night', '駅香 夜'), ('snow', '駅一 1月（冬）')]
A_ROWS = [('v1old', ['前の案1']), ('v1', ['案1a', '鉄の桁の橋']), ('v2', ['案1b', 'トラスの橋'])]
B_COLS = [('out_0001', '島のはし 外へ出る（1）'), ('out_0002', '（2）'), ('outlow_0001', '島の外の低い所から（1）'), ('outlow_0002', '（2）'), ('night_0001', '夜')]
B_ROWS = [('e0', ['0 現在']), ('e1', ['案1a・1b'])]
H = TH + 50 + len(A_ROWS) * (CH + G) + 50 + TH + len(B_ROWS) * (CH + G)
S = Image.new('RGB', (LW + 5 * (CW + G), H), '#f6f3ee')
d = ImageDraw.Draw(S)
CROP = {'out': (300, 180, 1100, 680), 'outlow': (450, 250, 1250, 750), 'night': (300, 180, 1100, 680)}
def block(y, title, cols, rows, name):
    d.text((10, y + 8), title, font=f3, fill='#2a2622'); y += 50
    for k, (_, t) in enumerate(cols):
        d.text((LW + k * (CW + G) + 8, y + 10), t, font=f1, fill='#2a2622')
    y += TH
    for r, (v, t) in enumerate(rows):
        yy = y + r * (CH + G)
        for n, line in enumerate(t):
            d.text((10, yy + 10 + n * 32), line, font=f2, fill='#2a2622')
        for k, (tag, _) in enumerate(cols):
            im = Image.open(W + name(v, tag)).convert('RGB')
            c = CROP.get(tag.split('_')[0]) if name(v, tag)[0] == 'e' else None
            S.paste((im.crop(c) if c else im).resize((CW, CH), Image.LANCZOS), (LW + k * (CW + G), yy))
    return y + len(rows) * (CH + G)
y = block(0, '川の上の鉄橋', A_COLS, A_ROWS, lambda v, t: f's_{v}_{t}.png')
block(y + 10, '島のはしから外へ出ていく電車', B_COLS, B_ROWS, lambda v, t: f'{v}_{t}.png')
S.save('/home/user/proposals/trackends/sheet_bridge.jpg', quality=88)
print(S.size)
