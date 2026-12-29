#!/usr/bin/env python3
# /home/user/review/issues/510_bridge_more.gif (案2, 案3, 案4 side by side, one clock) and 510_bridge_more.png (key frames, one row per 案)
# from the frames film2.js shot into g/ (tags g2, g3, g4; frame name = tag_(t+1)*100)
import os
from PIL import Image, ImageDraw, ImageFont
F = '/home/user/proposals/bridgefit/work2/g/'
OUT = '/home/user/review/issues/'
FONT = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
COLS = [('g2', '案2 両岸から', '張り出し架設の閉合'), ('g3', '案3 アーチの閉合', '石造アーチ：支保工と要石'), ('g4', '案4 閉合と開通', '張り出し架設＋旗振りの交通誘導')]
name = lambda tag, dt: F + '%s_%03d.png' % (tag, round((dt + 1) * 100))
fb = ImageFont.truetype(FONT, 26); fs = ImageFont.truetype(FONT, 19); ft = ImageFont.truetype(FONT, 22)
BG, INK = '#f6f3ee', '#2a2622'
w, h = Image.open(name('g3', 0.5)).size
gap, head = 8, 62
TS = [round(-0.3 + 0.1 * i, 1) for i in range(32)]
def frame(dt, last):
    im = Image.new('RGB', (gap + len(COLS) * (w + gap), head + h + 40), BG); d = ImageDraw.Draw(im)
    for k, (tag, t1, t2) in enumerate(COLS):
        x = gap + k * (w + gap)
        d.text((x + 2, 6), t1, font=fb, fill=INK); d.text((x + 2, 36), t2, font=fs, fill='#6b625a')
        p = name(tag, dt)
        if not os.path.exists(p):
            p = F + tag + '_final.png'
        im.paste(Image.open(p).convert('RGB'), (x, head))
    lab = 'まちが降りたあと' if dt < 0 else ('おわり' if last else '%.1f 秒' % dt)
    d.text((gap + 2, head + h + 8), lab, font=ft, fill=INK)
    return im
os.makedirs(OUT, exist_ok=True)
fr = [frame(dt, False) for dt in TS] + [frame(9, True)]
pal = [f.quantize(colors=220, method=Image.Quantize.MEDIANCUT) for f in fr]
dur = [100] * len(pal); dur[0] = 700; dur[-1] = 1600
pal[0].save(OUT + '510_bridge_more.gif', save_all=True, append_images=pal[1:], duration=dur, loop=0, optimize=False)
print('gif', fr[0].size, len(fr))
PICK = [-0.3, 0.4, 0.8, 1.2, 1.6, 2.0, 2.4, None]
cw, ch = w, h
S = Image.new('RGB', (gap + len(PICK) * (cw + gap), len(COLS) * (44 + ch + 32) + gap), BG); d = ImageDraw.Draw(S)
for r, (tag, t1, t2) in enumerate(COLS):
    y0 = gap + r * (44 + ch + 32)
    d.text((gap, y0 + 6), '%s（%s）' % (t1, t2), font=fb, fill=INK)
    for k, dt in enumerate(PICK):
        x = gap + k * (cw + gap)
        p = F + tag + '_final.png' if dt is None else name(tag, dt)
        S.paste(Image.open(p).convert('RGB'), (x, y0 + 44))
        lab = 'おわり' if dt is None else ('まちが降りたあと' if dt < 0 else '%.1f 秒' % dt)
        d.text((x + 4, y0 + 44 + ch + 5), lab, font=fs, fill=INK)
S.save(OUT + '510_bridge_more.png'); print('strip', S.size)
