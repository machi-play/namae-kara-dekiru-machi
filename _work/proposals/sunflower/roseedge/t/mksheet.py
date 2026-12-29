# python3 mksheet.py out.jpg title "path|label" ...  : tiles in rows of 3 (all tiles the size of the first), IPA Gothic labels
import sys
from PIL import Image, ImageDraw, ImageFont
out, title, items = sys.argv[1], sys.argv[2], [a.split('|', 1) for a in sys.argv[3:]]
F = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
ims = [Image.open(p).convert('RGB') for p, _ in items]
w, h = ims[0].size
cols = 3; rows = (len(ims) + cols - 1) // cols; pad = 24; lab = 64; top = 96
S = Image.new('RGB', (cols * w + (cols + 1) * pad, top + rows * (h + lab + pad)), '#f6f3ee')
d = ImageDraw.Draw(S); f1 = ImageFont.truetype(F, 52); f2 = ImageFont.truetype(F, 40)
d.text((pad, 24), title, font=f1, fill='#2a2622')
for k, (im, (_, l)) in enumerate(zip(ims, items)):
    x = pad + (k % cols) * (w + pad); y = top + (k // cols) * (h + lab + pad)
    d.text((x, y + 10), l, font=f2, fill='#2a2622'); S.paste(im.resize((w, h)), (x, y + lab))
S.save(out, quality=88); print(out, S.size)
