"""preview.png: per variant, the gestures (phone, iPhone 13) that bring the far corner of the island to the middle of the screen, zoomed in."""
import json, sys, math
from PIL import Image, ImageDraw, ImageFont
D = sys.argv[1] if len(sys.argv) > 1 else '/home/user/proposals/camctl/t/reach_m_t0/'
OUT = sys.argv[2] if len(sys.argv) > 2 else '/home/user/proposals/camctl/preview.png'
SC = float(sys.argv[3]) if len(sys.argv) > 3 else 3.0   # screenshot pixels per CSS px
FONT = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
f = lambda s: ImageFont.truetype(FONT, s)
res = json.load(open(D + 'res.json'))
NAMES = ['0 現在', '1 指した所に寄る', '2 タップした所へ移動', '3 1＋2', '4 2本指で移動', '5 回すと端へ']
TW, MAXC, LW = 250, 6, 210
INK, ACC, CREAM = (38, 35, 30), (216, 67, 43), (251, 246, 238)

def mark(im, g):
    d = ImageDraw.Draw(im, 'RGBA'); s = im.width / (TW * 1.0)
    pts = [(x * SC, y * SC) for x, y in g.get('pts', [])]
    k = g['k']; R = 22 * SC / 3 * 3
    def dot(x, y, r=R):
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 150), outline=ACC + (255,), width=int(6))
    def arrow(a, b):
        d.line([a, b], fill=ACC + (255,), width=10)
        ang = math.atan2(b[1] - a[1], b[0] - a[0]); L = 34
        d.polygon([b, (b[0] - L * math.cos(ang - .5), b[1] - L * math.sin(ang - .5)), (b[0] - L * math.cos(ang + .5), b[1] - L * math.sin(ang + .5))], fill=ACC + (255,))
    if k == 'tap': dot(*pts[0])
    elif k == 'dtap': dot(*pts[0]); dot(*pts[0], R * 1.6)
    elif k == 'pinch':
        x, y = pts[0]
        for sg in (-1, 1):
            dot(x + sg * 30, y, R * .8); arrow((x + sg * 50, y), (x + sg * 150, y))
    elif k in ('pan', 'drag'):
        a, b = pts
        if k == 'pan':
            for o in (-28, 28): dot(a[0] + o, a[1], R * .8)
        else: dot(*a)
        arrow(a, b)

rows = []
for v in range(6):
    r = res[str(v)]; pt = [p for p in r['pts'] if p['name'] == '角 左奥'][0]; steps = pt['steps']
    frames = list(range(len(steps) + 1))
    if len(frames) > MAXC: frames = frames[:MAXC - 1] + [frames[-1]]
    rows.append((v, r, pt, steps, frames))
first = Image.open(D + 'v0_far_0.png'); TH = int(TW * first.height / first.width)
W = LW + MAXC * (TW + 8) + 12; H = 70 + len(rows) * (TH + 44) + 10
sheet = Image.new('RGB', (W, H), CREAM); d = ImageDraw.Draw(sheet)
d.text((14, 14), 'いちばん遠い角（左奥）を、画面のまん中に大きく出すまでの操作（iPhone 13・タッチ）', font=f(24), fill=INK)
d.text((14, 44), '赤い丸＝指、矢印＝動かす向き。左から順に1手ずつ。最後のコマが到着した画面。', font=f(15), fill=(95, 87, 75))
y = 70
for v, r, pt, steps, frames in rows:
    d.text((14, y + 8), NAMES[v], font=f(19), fill=INK)
    ok = pt['best'] > 0
    d.text((14, y + 36), ('到達 ' if ok else '届かない ') + (f"{pt['best']:.1f}倍" if ok else ''), font=f(17), fill=ACC if ok else (120, 110, 100))
    d.text((14, y + 60), f"操作 {len(steps)}回", font=f(15), fill=(95, 87, 75))
    NOTE = {0: '＋で拡大しても\nまん中しか\n大きくならない', 4: '6手目からは\n同じ「ずらす」\nのくり返し（省略）', 5: 'この角は正面なので\n＋だけで着く。\nほかの角は\n横ドラッグで回す'}
    if v in NOTE and not (v == 4 and len(steps) < MAXC): d.text((14, y + 82), NOTE[v], font=f(14), fill=(95, 87, 75))
    for c, i in enumerate(frames):
        im = Image.open(D + f'v{v}_far_{i}.png').convert('RGB')
        last = i == len(steps)
        if not last: mark(im, steps[i]['g'])
        im = im.resize((TW, TH), Image.LANCZOS)
        x = LW + c * (TW + 8)
        sheet.paste(im, (x, y))
        if last:
            d.rectangle([x - 2, y - 2, x + TW + 1, y + TH + 1], outline=ACC, width=3)
            cx, cy = x + TW // 2, y + TH // 2
            d.line([cx - 10, cy, cx + 10, cy], fill=ACC, width=2); d.line([cx, cy - 10, cx, cy + 10], fill=ACC, width=2)
        lab = ('到着' if last else f'{c + 1}. ' + steps[i]['label'])
        if c == MAXC - 1 and not last: lab = '…'
        d.text((x + 2, y + TH + 6), lab, font=f(15), fill=INK)
    y += TH + 44
sheet.save(OUT, optimize=True)
print(OUT, sheet.size)
