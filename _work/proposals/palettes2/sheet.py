#!/usr/bin/env python3
"""palettes2/sheet.jpg: per town, the main street's house row and a wider view, rows 現在 / 一本の通りだけ / 町ぜんぶを落ち着いた色に /
今の色の気になる所だけ直す (shots from shot3.js at deviceScaleFactor 2); then the roof colours on the same brick block (匠) and the window
frames on the same white house (真), from the colour-comparing page (tune/index.html)."""
import sys
from PIL import Image, ImageDraw, ImageFont
SRC = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/s/053378638906/scratchpad/p2w'
OUT = '/home/user/proposals/palettes2/sheet.jpg'
FONT = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
fT, fH, fS = ImageFont.truetype(FONT, 44), ImageFont.truetype(FONT, 30), ImageFont.truetype(FONT, 24)
ROWS = [('v0', ['現在']), ('vA', ['一本の', '通りだけ']), ('vB', ['町ぜんぶを', '落ち着いた色に']), ('vC', ['気になる所', 'だけ直す'])]
BLOCKS = [[('匠 れんがの町', 'tak'), ('真 白壁の町', 'shin')], [('黒 黒壁の町', 'kuro'), ('美 パステルの町', 'bi')]]
VIEWS = [('row', '大通りの家並み'), ('town', '町のようす')]
ROOFS = ['今の案', '茶黒', 'こげ茶', '赤茶', '瓦の灰', '濃い灰', 'スレートの青灰', '緑青', 'テラコッタ', '黒（前の案）']
FRAMES = ['今の案', '白', 'クリーム', 'こげ茶', '壁に合わせる', '屋根の色（前の案）']
CW, CH, G, LW, HH = 600, 400, 12, 230, 96


def fit(path, w, h):
    return fit_im(Image.open(path).convert('RGB'), w, h)


def tune(path, w, h):
    """a tuning-page shot (900x640 at 2x): the 3D card only, the middle of it"""
    im = Image.open(path).convert('RGB').crop((310, 240, 1400, 1100))
    return fit_im(im, w, h)


def fit_im(im, w, h):
    """scale to cover, then crop the middle (never squash)"""
    s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    l, t = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((l, t, l + w, t + h))


ncol = 2 * len(VIEWS)
W = LW + ncol * (CW + G) + 2 * G + G
bh = HH + len(ROWS) * (CH + G)
SW, SH = (W - LW - G) // 5 - G, 330
strip = 2 * (60 + 2 * (SH + 50)) + 40
Ht = 80 + len(BLOCKS) * (bh + 2 * G) + strip
sh = Image.new('RGB', (W, Ht), '#f4f1ea'); d = ImageDraw.Draw(sh)
d.text((G, 18), '街並みの色：考え直し（2000-05-01・昼）', font=fT, fill='#2a2620')
y0 = 80
for row in BLOCKS:
    for r, (v, t) in enumerate(ROWS):
        yy = y0 + HH + r * (CH + G)
        for i, part in enumerate(t):
            d.text((G, yy + CH // 2 - 30 + i * 38), part, font=fH, fill='#2a2620')
    x = LW
    for name, k in row:
        d.text((x + 4, y0 + 4), name, font=fH, fill='#2a2620')
        for c, (vk, lab) in enumerate(VIEWS):
            xx = x + c * (CW + G)
            d.text((xx + 4, y0 + 50), lab, font=fS, fill='#5a5048')
            for r, (v, _) in enumerate(ROWS):
                sh.paste(fit(f'{SRC}/out/{v}_{k}_{vk}.png', CW, CH), (xx, y0 + HH + r * (CH + G)))
        x += len(VIEWS) * (CW + G) + G
    y0 += bh + 2 * G
for title, names, pre in [('屋根の色をくらべる（匠のれんがの町、同じ大通り。壁と窓わくは「町ぜんぶを落ち着いた色に」のまま）', ROOFS, 'tk_r'),
                          ('窓わくとドアまわりの色をくらべる（真の白壁の町、同じ大通り）', FRAMES, 'ts_f')]:
    d.text((G, y0 + 10), title, font=fH, fill='#2a2620')
    for i, n in enumerate(names):
        xx, yy = LW + (i % 5) * (SW + G), y0 + 60 + (i // 5) * (SH + 50)
        d.text((xx + 4, yy), n, font=fS, fill='#5a5048')
        sh.paste(tune(f'{SRC}/out_t/{pre}{i}.png', SW, SH), (xx, yy + 34))
    y0 += 60 + 2 * (SH + 50) + 20
sh = sh.crop((0, 0, W, y0))
sh.save(OUT, quality=88); print(OUT, sh.size)
