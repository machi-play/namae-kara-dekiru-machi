# the winter morning sheet: columns 0 現在 / 案1 / 案2 / 案3, rows: toward the sun (east), the first view; 朝子 2000-01-01 (朝子台, 冬の朝)
from PIL import Image, ImageDraw, ImageFont
O = '/tmp/claude-0/s/053378638906/scratchpad/a450/'
SRC = {'0': (O + 's4/wm_0_sun2.png', O + 's2/wm_0_wide.png'), '1': (O + 's5/wm_1_sun2.png', O + 's5/wm_1_wide.png'),
       '2': (O + 's4/wm_2_sun2.png', O + 's2/wm_2_wide.png'), '3': (O + 's5/wm_3_sun2.png', O + 's5/wm_3_wide.png')}
OUT = '/home/user/proposals/audit450/wintermorning/sheet.jpg'
F = ImageFont.truetype('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc', 24); FB = ImageFont.truetype('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc', 28)
C = [('0', '0 現在（時計5〜7時）'), ('1', '案1 日がのぼったあと（8〜9時）'), ('2', '案2 夜明け前（5〜6時）'), ('3', '案3 日の出すぐ（7時台）')]
RW = ['太陽の方（東）', 'はじめの見え方']; W = 480; h = round(W * 1400 / 2000); LW = 120
s = Image.new('RGB', (LW + 4 * (W + 8), 56 + 36 + 2 * (h + 8) + 8), 'white'); d = ImageDraw.Draw(s)
d.text((10, 12), '冬の朝の町（朝子 2000-01-01）', font=FB, fill=(20, 20, 20))
for c, (k, lab) in enumerate(C):
    x = LW + c * (W + 8); d.text((x + 4, 60), lab, font=F, fill=(200, 80, 30) if c else (60, 60, 60))
    for r in range(2):
        im = Image.open(SRC[k][r]).convert('RGB'); s.paste(im.resize((W, round(W * im.height / im.width)), Image.LANCZOS), (x, 92 + r * (h + 8)))
for r, lab in enumerate(RW):
    d.text((8, 92 + r * (h + 8) + h // 2 - 12), lab[:4], font=F, fill=(60, 60, 60)); d.text((8, 92 + r * (h + 8) + h // 2 + 16), lab[4:], font=F, fill=(60, 60, 60))
s.save(OUT, quality=90); print(OUT, s.size)
