# the laundry sheet: rows 0 現在 / 案1, columns 朝・昼・夕方・夜, the same house yard (夕子 2000-05-01, 夕川町, its first yard), cropped round the 物干し
from PIL import Image, ImageDraw, ImageFont
SH = '/tmp/claude-0/s/053378638906/scratchpad/a450/s2/'
OUT = '/home/user/proposals/audit450/laundry/sheet.jpg'
F = ImageFont.truetype('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc', 24); FB = ImageFont.truetype('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc', 28)
R = [('0 現在', '0'), ('案1', '1')]; Cc = [('朝', 'm'), ('昼', 'd'), ('夕方', 'e'), ('夜', 'n')]
BOX = (600, 250, 1600, 950); W = 460; h = round(W * (BOX[3] - BOX[1]) / (BOX[2] - BOX[0])); LW = 100
s = Image.new('RGB', (LW + 4 * (W + 8), 56 + 2 * (h + 36) + 8), 'white'); d = ImageDraw.Draw(s)
d.text((10, 12), '家の庭の物干し（夕子 2000-05-01、同じ庭を4つの時間で）', font=FB, fill=(20, 20, 20))
for r, (lab, v) in enumerate(R):
    y = 56 + r * (h + 36); d.text((10, y + 36 + h // 2 - 14), lab, font=FB, fill=(200, 80, 30) if r else (60, 60, 60))
    for c, (cl, t) in enumerate(Cc):
        x = LW + c * (W + 8); d.text((x + 4, y + 4), cl, font=F, fill=(20, 20, 20))
        im = Image.open(SH + 'ld_%s_%s.png' % (t, v)).convert('RGB').crop(BOX)
        s.paste(im.resize((W, h), Image.LANCZOS), (x, y + 36))
s.save(OUT, quality=90); print(OUT, s.size)
