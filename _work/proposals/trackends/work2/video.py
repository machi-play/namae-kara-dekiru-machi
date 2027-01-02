#!/usr/bin/env python3
"""exit.mp4: real speed (12 fps), before | after side by side: 駅香 (the bridge: 前の案1 | 案1a), then 駅一 7月 (the island's edge on land: 現在 | 案1a)."""
import glob, subprocess, pathlib
from PIL import Image, ImageDraw, ImageFont
W = pathlib.Path('/home/user/proposals/trackends/work2/vid')
F = ImageFont.truetype('/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf', 24)
O = W / 'f'; O.mkdir(exist_ok=True)
for p in O.glob('*.jpg'): p.unlink()
n = 0
for pre, a, b, la, lb in [('r', 'v1old', 'v1', '前の案1', '案1a（鉄の桁の橋）'), ('l', 'v0', 'v1', '0 現在', '案1a')]:
    A = sorted(W.glob(f'{pre}_{a}_*.jpg')); B = sorted(W.glob(f'{pre}_{b}_*.jpg'))
    for fa, fb in zip(A, B):
        S = Image.new('RGB', (1288, 400), '#f6f3ee')
        S.paste(Image.open(fa), (0, 0)); S.paste(Image.open(fb), (648, 0))
        d = ImageDraw.Draw(S)
        for x, t in [(0, la), (648, lb)]:
            d.rectangle((x, 0, x + 16 + int(d.textlength(t, font=F)), 36), fill='#f6f3ee'); d.text((x + 8, 5), t, font=F, fill='#2a2622')
        S.save(O / f'{n:04d}.jpg', quality=92); n += 1
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '12', '-i', str(O / '%04d.jpg'), '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20',
                '/home/user/proposals/trackends/exit.mp4'], check=True)
print('frames', n)
