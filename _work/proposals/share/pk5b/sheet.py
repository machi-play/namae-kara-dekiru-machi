#!/usr/bin/env python3
# pk5b/sheet.jpg: key frames of the clips (each scaled to the row's height, keeping its shape), labelled in Japanese
import subprocess, json, os
from PIL import Image, ImageDraw, ImageFont
P = '/home/user/proposals/share/pk5b/'
TMP = '/tmp/claude-0/s/053378638906/scratchpad/pk5b/sheet/'
os.makedirs(TMP, exist_ok=True)
FONT = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
C0, F0, FD, E = 1.25, 3.05, .8, 2.75

def dur(f):
    return float(json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'json', f], capture_output=True, text=True).stdout)['format']['duration'])

def frame(f, t, out):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '%.3f' % t, '-i', f, '-frames:v', '1', out], check=True)
    return Image.open(out).convert('RGB')

def keys(name):
    f = P + name + '.mp4'
    d = dur(f)
    n = round((d - F0 - E) / FD)
    ks = [(0.45, '題名'), (1.05, '名前と字'), (2.3, '組み上がる')]
    ks += [(F0 + i * FD + .5, 'フラッシュ %d' % (i + 1)) for i in range(n)]
    ks += [(F0 + n * FD + .9, '全体へ'), (d - 1 / 30, '最後(サムネ)')]
    return f, d, n, ks

rows = []
for name, title in (('sho_tall', '翔（縦長）'), ('sho_sq', '翔（正方形）'), ('two_tall', '陽翔＆結愛（縦長）'), ('kata_tall', 'クリスティーナ（縦長）')):
    if not os.path.exists(P + name + '.mp4'):
        continue
    f, d, n, ks = keys(name)
    ims = [(frame(f, t, TMP + '%s_%d.png' % (name, i)), '%.1f秒 %s' % (t, l)) for i, (t, l) in enumerate(ks)]
    rows.append(('%s　%.1f秒・フラッシュ%d回' % (title, d, n), ims))

H, G, LH, TH, W = 300, 10, 46, 34, 0
font, tfont = ImageFont.truetype(FONT, 17), ImageFont.truetype(FONT, 22)
lay = []
for t, ims in rows:
    x, cells = G, []
    for im, l in ims:
        w = round(im.width * H / im.height)
        cells.append((x, im.resize((w, H), Image.LANCZOS), l))
        x += w + G
    lay.append((t, cells))
    W = max(W, x)
Ht = sum(TH + H + LH + G for _ in lay) + G
sheet = Image.new('RGB', (W, Ht), '#f6f1e8')
dr = ImageDraw.Draw(sheet)
y = G
for t, cells in lay:
    dr.text((G, y + 4), t, font=tfont, fill='#26231e')
    y += TH
    for x, im, l in cells:
        sheet.paste(im, (x, y))
        a, b = l.split(' ', 1)
        dr.text((x, y + H + 4), a, font=font, fill='#4d463c')
        dr.text((x, y + H + 24), b, font=font, fill='#4d463c')
    y += H + LH + G
MAXW = 2400
if sheet.width > MAXW:
    sheet = sheet.resize((MAXW, round(sheet.height * MAXW / sheet.width)), Image.LANCZOS)
sheet.save(P + 'sheet.jpg', quality=88)
print('sheet', sheet.size)
