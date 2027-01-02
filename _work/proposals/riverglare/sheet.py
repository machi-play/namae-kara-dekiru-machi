"""preview.png: variants (rows) x 昼・夕方・夜 river view, 冬昼 river view, whole island by day.  python3 sheet.py RENDERDIR OUT"""
import sys, json
from PIL import Image, ImageDraw, ImageFont
D, OUT = sys.argv[1], sys.argv[2]
F = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
f1, f2, f3 = ImageFont.truetype(F, 30), ImageFont.truetype(F, 21), ImageFont.truetype(F, 17)
names = ['現在', '少し抑える', 'もう少し抑える（水の色が見える）', '照り返しほぼなし（流れの筋は残す）', '低い角度のときだけ照り返す']
cols = [('昼', '夏', 'river', '昼・川と橋'), ('夕方', '夏', 'river', '夕方・川と橋'), ('夜', '夏', 'river', '夜・川と橋'),
        ('昼', '冬', 'river', '冬の昼・川と橋'), ('昼', '夏', 'all', '昼・島全体')]
CW, CH, LW, TH, PAD = 400, 204, 230, 110, 8
crop_r = (14, 30, 814, 438)   # river view: the river, its bank and the bridge (above the app's button bar)
crop_a = (14, 30, 814, 438)   # whole island
W = LW + len(cols) * (CW + PAD) + PAD; H = TH + len(names) * (CH + PAD) + PAD
im = Image.new('RGB', (W, H), '#fbf7f0'); g = ImageDraw.Draw(im)
g.text((PAD + 6, 14), '川の照り返し 比較（どの案も流れの筋は残す。海・池は変更なし）', font=f1, fill='#3a322a')
for k, (_, _, _, lab) in enumerate(cols):
    g.text((LW + PAD + k * (CW + PAD) + 6, TH - 34), lab, font=f2, fill='#8a6f55')
for r, n in enumerate(names):
    y = TH + r * (CH + PAD)
    g.text((PAD + 6, y + 8), str(r), font=f1, fill='#b06a3c')
    words, line, ly = list(n), '', y + 48
    for ch in words:  # wrap
        if g.textlength(line + ch, font=f2) > LW - 24: g.text((PAD + 6, ly), line, font=f2, fill='#3a322a'); ly += 28; line = ''
        line += ch
    g.text((PAD + 6, ly), line, font=f2, fill='#3a322a')
    if r == 2: g.rounded_rectangle((PAD + 6, ly + 36, PAD + 96, ly + 66), 8, fill='#6b4f3a'); g.text((PAD + 16, ly + 40), 'おすすめ', font=f3, fill='#ffffff')
    for k, (t, s, c, _) in enumerate(cols):
        src = Image.open(f'{D}/v{r}_{t}_{s}_{c}.png').convert('RGB')
        cell = src.crop(crop_a if c == 'all' else crop_r).resize((CW, CH), Image.LANCZOS)
        im.paste(cell, (LW + PAD + k * (CW + PAD), y))
im.save(OUT, optimize=True)
print('saved', OUT, im.size)
