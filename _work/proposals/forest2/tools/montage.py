# 523_forest_tidy.png: rows = builds, columns = views; labels in IPA Gothic
from PIL import Image, ImageDraw, ImageFont
import sys
D = '/home/user/proposals/forest2/fin/'
F = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
ROWS = [('main', '現在'), ('main_fix', '現在＋直し'), ('ff1', '森案1 雑木林'), ('ff1_fix', '森案1＋直し')]
COLS = [('A_uv', '森（夏）道ぞいの森・近く'), ('A_ov', '森（夏）全体'), ('B_ov', '葉森（夏）全体'), ('W_uv', '森（冬）道ぞいの森・近く')]
W, H = 800, 500; LW = 230; TH = 56; G = 8
f1 = ImageFont.truetype(F, 30); f2 = ImageFont.truetype(F, 26); ft = ImageFont.truetype(F, 36)
out = Image.new('RGB', (LW + len(COLS) * (W + G), 70 + TH + len(ROWS) * (H + G)), '#f6f3ee'); d = ImageDraw.Draw(out)
d.text((16, 14), '深い森：森の中のすき間と、道へのはみ出しを直す', font=ft, fill='#2a2622')
for k, (c, t) in enumerate(COLS):
    d.text((LW + k * (W + G) + 6, 70 + 12), t, font=f2, fill='#2a2622')
for r, (b, t) in enumerate(ROWS):
    y = 70 + TH + r * (H + G)
    d.text((14, y + H // 2 - 18), t, font=f1, fill='#2a2622')
    for k, (c, _) in enumerate(COLS):
        im = Image.open(D + f'{b}_{c}.png').convert('RGB').resize((W, H), Image.LANCZOS)
        out.paste(im, (LW + k * (W + G), y))
out.save(sys.argv[1]); print(out.size)
