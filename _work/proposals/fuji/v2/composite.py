# 474_fuji_trellis.png: いま (main) / 藤棚 (fix_fuji_v2) / the form chosen on 12/13 (304 案6, 291 案4 close-up), 3 藤 towns
from PIL import Image, ImageDraw, ImageFont
S = '/tmp/claude-0/s/053378638906/scratchpad/fjv2/sh/'; R = '/home/user/review/issues/'
F = ImageFont.truetype('/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf', 30); FS = ImageFont.truetype('/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf', 24)
W, H = 720, 415
def shot(n): return Image.open(S + n).crop((76, 500, 1844, 1520)).resize((W, H), Image.LANCZOS)
def fit(im):  # letterbox a reference crop into W x H
    im = im.copy(); im.thumbnail((W, H), Image.LANCZOS); c = Image.new('RGB', (W, H), '#f4f1ea'); c.paste(im, ((W - im.width) // 2, (H - im.height) // 2)); return c
r304 = Image.open(R + '304_fuji_less_flowers.png').convert('RGB'); r291 = Image.open(R + '291_fuji_field_only.png').convert('RGB')
k = r304.width / 2576; c6 = lambda y0, y1: fit(r304.crop((int(1609 * k), int(y0 * k), int(2091 * k), int(y1 * k))))
k2 = r291.width / 2107; c4 = fit(r291.crop((int(1058 * k2), int(907 * k2), int(2099 * k2), int(1154 * k2))))
rows = [('藤子・昼', shot('v0_t0_昼_field.png'), shot('v1_t0_昼_field.png'), c6(41, 292), '12/13 案6（藤子）'),
        ('藤子・アップ', shot('v0_t0_昼_close.png'), shot('v1_t0_昼_close.png'), c4, '12/12 案4の色（藤子）'),
        ('藤田・昼', shot('v0_t1_昼_field.png'), shot('v1_t1_昼_field.png'), c6(797, 1047), '12/13 案6（藤田）'),
        ('藤野・昼', shot('v0_t2_昼_field.png'), shot('v1_t2_昼_field.png'), c6(545, 796), '12/13 案6（藤野）'),
        ('藤田・夕方', shot('v0_t1_夕方_field.png'), shot('v1_t1_夕方_field.png'), None, '')]
LW, TH, G = 236, 56, 8
out = Image.new('RGB', (LW + 3 * (W + G), TH + len(rows) * (H + 36 + G)), '#f4f1ea'); d = ImageDraw.Draw(out)
for i, t in enumerate(['いま（今のmain）', '藤棚（作り直し）', '前に選んだ形']):
    d.text((LW + i * (W + G) + 8, 12), t, font=F, fill='#24231f')
y = TH
for lab, a, b, c, cl in rows:
    d.text((10, y + 36 + H // 2 - 16), lab, font=F, fill='#24231f')
    for i, im in enumerate([a, b, c]):
        x = LW + i * (W + G)
        if im is None:
            d.text((x + 20, y + 36 + H // 2 - 30), '藤の町はいつも春（ほかの季節はない）', font=FS, fill='#6a6355'); d.text((x + 20, y + 36 + H // 2 + 4), 'かわりに夕方', font=FS, fill='#6a6355'); continue
        out.paste(im, (x, y + 36))
        if i == 2: d.text((x + 6, y + 6), cl, font=FS, fill='#6a6355')
    y += H + 36 + G
out.save('/home/user/review/issues/474_fuji_trellis.png'); print(out.size)
