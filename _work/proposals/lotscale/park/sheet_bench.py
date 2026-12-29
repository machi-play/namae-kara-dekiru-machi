#!/usr/bin/env python3
"""sheet_bench.jpg: 公園案1 before (前) / after (後). Top: the user's angle in 3 towns (都子・港7月・鯨1月), before and after.
Bottom: close-ups in 都子 (the slide's top, the ladder's foot, the swing frame, the swing rail's corner, the bench), before and after.
Shots: scratchpad/park2/u{o,n}_{mi,mn,ku}_ua.png (the page's text hidden) and {o,n}_mi_{view}.png (900x640 at x2)."""
from PIL import Image, ImageDraw, ImageFont
D = '/tmp/claude-0/s/053378638906/scratchpad/park2/'
F = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'; f1 = ImageFont.truetype(F, 34); f2 = ImageFont.truetype(F, 22); f3 = ImageFont.truetype(F, 26)
BOX = (150, 470, 1730, 1110)  # the 3D view, clear of the title and the town's name card
def shot(p, box, w, h):
    try: s = Image.open(p).convert('RGB').crop(box)
    except FileNotFoundError: return Image.new('RGB', (w, h), '#ece7df')
    sw, sh = s.size; k = max(w / sw, h / sh); s = s.resize((round(sw * k), round(sh * k)), Image.LANCZOS)
    x = (s.size[0] - w) // 2; y = (s.size[1] - h) // 2; return s.crop((x, y, x + w, y + h))
TW = [('都子（5月）', 'mi'), ('港（7月）', 'mn'), ('鯨（1月・冬）', 'ku')]
CL = [('すべり台の上', 'sltop'), ('すべり台の上（反対から）', 'sltop2'), ('はしごの下', 'ladder'), ('ブランコの柱', 'swing'), ('柵の角', 'corner'), ('ベンチ', 'bench')]
LW, AW, AH, CW, CH, G = 160, 1060, 640, 520, 330, 14
W = LW + len(TW) * (AW + G)
H = 150 + 2 * (AH + G) + 120 + 2 * (CH + G) + 40
im = Image.new('RGB', (W, H), '#f6f3ee'); d = ImageDraw.Draw(im)
d.text((20, 18), '公園案1：ベンチを入口の近くへ・すべり台の上の赤い板をなくす・つなぎ目を直す', font=f1, fill='#2a2622')
d.text((20, 66), 'ベンチは入口の敷石のとなりで、ブランコの方を向く。すべる所は台のふちにすき間なくつなぐ。手すりや柵の横棒は柱の中で終わり、はしごの手すりは地面に入る。', font=f2, fill='#5a524a')
y = 150
for k, (n, c) in enumerate(TW): d.text((LW + k * (AW + G) + 10, y - 38), n, font=f3, fill='#2a2622')
for r, a in enumerate('on'):
    d.text((20, y + 10), '前' if a == 'o' else '後', font=f1, fill='#2a2622')
    for k, (n, c) in enumerate(TW): im.paste(shot(f'{D}u{a}_{c}_ua.png', (90, 260, 1710, 1225), AW, AH), (LW + k * (AW + G), y))
    y += AH + G
y += 90; d.text((20, y - 80), '近くで見る（都子）', font=f3, fill='#2a2622')
for k, (t, _) in enumerate(CL): d.text((LW + k * (CW + G) + 6, y - 34), t, font=f2, fill='#2a2622')
for r, a in enumerate('on'):
    d.text((20, y + 10), '前' if a == 'o' else '後', font=f1, fill='#2a2622')
    for k, (_, v) in enumerate(CL): im.paste(shot(f'{D}{a}_mi_{v}.png', (150, 530, 1710, 1110), CW, CH), (LW + k * (CW + G), y))
    y += CH + G
im.save('/home/user/proposals/lotscale/park/sheet_bench.jpg', quality=88); print(im.size)
