#!/usr/bin/env python3
"""sheet.jpg and the mp4s from the captured frames (fwb2 capture dir): rows per version (町からの距離 / 近くから), 4 frames of one burst."""
import pathlib, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
CAP = pathlib.Path(sys.argv[1]); H = pathlib.Path(__file__).parent
F = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
f1, f2 = ImageFont.truetype(F, 26), ImageFont.truetype(F, 20)
CW, CH, LW, TOP = 480, 300, 250, 50
COLS = ['開いた瞬間', '広がる', 'たれる', '消えかけ']
ROWS = [('o0', 'd', '0 現在', '町からの距離'), ('o0', 'c', '0 現在', '近くから'),
        ('o1', 'd', '菊（尾を引く）', '町からの距離'), ('o1', 'c', '菊（尾を引く）', '近くから'),
        ('o2', 'd', 'まぜ：芯入り菊', '町からの距離'), ('o2', 'c', 'まぜ：芯入り菊', '近くから'),
        ('o2', 'cb', 'まぜ：牡丹', '近くから'), ('o2', 'ck', 'まぜ：冠菊', '近くから')]
ROWS = [r for r in ROWS if (CAP / r[0] / f'{r[1]}_0.png').exists()]
S = Image.new('RGB', (LW + CW * 4, TOP + CH * len(ROWS)), (24, 22, 20)); d = ImageDraw.Draw(S)
for i, c in enumerate(COLS):
    d.text((LW + CW * i + 12, 12), c, font=f1, fill=(240, 236, 228))
def fit(im):  # scale to the cell width, then crop the middle of the height (never squash)
    h = round(im.height * CW / im.width); im = im.resize((CW, h), Image.LANCZOS)
    if h < CH:
        o = Image.new('RGB', (CW, CH)); o.paste(im, (0, (CH - h) // 2)); return o
    t = (h - CH) // 2; return im.crop((0, t, CW, t + CH))
for r, (o, n, a, b) in enumerate(ROWS):
    y = TOP + CH * r
    d.text((12, y + 20), a, font=f1, fill=(255, 200, 150)); d.text((12, y + 60), b, font=f2, fill=(220, 214, 204))
    for i in range(4):
        p = CAP / o / f'{n}_{i}.png'
        if p.exists():
            S.paste(fit(Image.open(p).convert('RGB')), (LW + CW * i, y))
S.save(H / 'sheet.jpg', quality=88); print('sheet', S.size)
for v in range(3):
    fr = sorted((CAP / f'o{v}').glob('vid_*.png'))
    if fr:
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '15', '-i', str(CAP / f'o{v}' / 'vid_%03d.png'), '-vf', 'scale=960:-2',
                        '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', str(H / f'v{v}.mp4')], check=True); print('mp4', v, len(fr))
