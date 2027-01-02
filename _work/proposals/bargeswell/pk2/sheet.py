#!/usr/bin/env python3
# compose pk2/sheet.jpg: rows = town x view, columns = v0 / v1; each shot scaled to the column width then cropped (never squashed)
import json, sys, pathlib
from PIL import Image, ImageDraw, ImageFont
W = pathlib.Path(__file__).resolve().parent
O = W / 'out2'
FONT = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
f1, f2, f3 = (ImageFont.truetype(FONT, s) for s in (34, 26, 22))
towns = [t for t in sys.argv[1:]] or ['火港', '炎浜']
views = [('top', '上から'), ('side', '沖から（低く）')]
cols = [('b0', '0 いま'), ('g1', '案1 少し沖へ')]
CW, CH, LW, G = 1200, 330, 230, 12
TOP0 = {'top': .2, 'side': .4}
# per town and view: (shot folder, x0, x1, centre y) of the source to show, as fractions; the box keeps the cell's aspect
BOX = {('火港', 'top'): ('out', 0, 1, None), ('火港', 'side'): ('out', 0, 1, None),
       ('炎浜', 'top'): ('out3', .02, .95, .6), ('炎浜', 'side'): ('out3', .3, .9, .84)}
J = {t: json.loads((W / 'out' / f'{t}.json').read_text()) for t, _ in cols}
names = {'barge': '台船', 'yakataL': '屋形船', 'yakataS': '小舟'}
def note(tag, town):
    k = [k for k in J[tag] if k.startswith(town + '|')][0]
    o = J[tag][k]['out']
    o = sorted(o, key=lambda b: b['z'])
    return '浜の水際まで（左から）：' + '  '.join(f"{names[b['k']]} {b['land']:.2f}" for b in o if b['land'] < 1)
rows = [(t, v) for t in towns for v in views]
Hh = 70 + 44
img = Image.new('RGB', (LW + len(cols) * (CW + G), Hh + len(rows) * (CH + 40 + G)), '#f6f3ee')
d = ImageDraw.Draw(img)
d.text((16, 14), '花火の船と浜のあいだ（夜）：0 いま／案1 少し沖へ（水際まで 0.6 より近い船だけ沖へ。花火も一緒に動く）', font=f1, fill='#2a2622')
for c, (tag, lab) in enumerate(cols):
    d.text((LW + c * (CW + G), 70), lab, font=f2, fill='#2a2622')
y = Hh
for town, (v, vl) in rows:
    vl = {('炎浜', 'top'): 'ななめ上から', ('炎浜', 'side'): '沖から（近く）'}.get((town, v), vl)
    d.text((14, y + 40 + CH // 2 - 30), f'{town}\n{vl}', font=f2, fill='#2a2622')
    for c, (tag, lab) in enumerate(cols):
        x = LW + c * (CW + G)
        d.text((x, y + 8), note(tag, town) if v == 'top' else '', font=f3, fill='#55504a')
        src, bx0, bx1, cy = BOX.get((town, v), ('out', 0, 1, None))
        p = W / src / f'{tag}_{town}_{v}.png'
        if p.exists():
            im = Image.open(p).convert('RGB')
            if cy is None:
                h = round(im.height * CW / im.width)
                im = im.resize((CW, h), Image.LANCZOS)
                t0 = min(max(0, round(h * TOP0[v])), h - CH)
                im = im.crop((0, t0, CW, t0 + CH))
            else:
                sc = CW / (im.width * (bx1 - bx0))   # one scale for both axes: never squashed
                im = im.resize((round(im.width * sc), round(im.height * sc)), Image.LANCZOS)
                x0 = round(im.width * bx0); t0 = min(max(0, round(im.height * cy - CH / 2)), im.height - CH)
                im = im.crop((x0, t0, x0 + CW, t0 + CH))
            img.paste(im, (x, y + 40))
    y += CH + 40 + G
img.save(W.parent / 'sheet.jpg', quality=88)
print('sheet', img.size)
