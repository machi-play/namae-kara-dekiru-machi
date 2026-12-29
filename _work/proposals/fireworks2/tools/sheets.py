#!/usr/bin/env python3
# compose rise_Gn.png filmstrips and burst_compare.png from the frames shot by strip.js / compare.js
import json, sys
from PIL import Image, ImageDraw, ImageFont
SP = '/tmp/claude-0/s/053378638906/scratchpad/fw2/'
OUT = '/home/user/proposals/fireworks2/'
FONT = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
f = lambda n: ImageFont.truetype(FONT, n)
GN = {0: '現在（0.9秒で上がり、すぐ開く）', 1: '昇り曲導（火の粉を引いて上がり、上で消えて一瞬の間）', 2: '＋昇り小花', 3: '＋筒の閃光・煙・水面の照り返し・町を照らす光', 4: '全部（小花＋閃光・煙・照り返し）'}
FN = {0: ['現在（円盤）'], 1: ['前回の立体', '（E2）'], 2: ['立体の菊'], 3: ['芯入り牡丹'], 4: ['冠菊'], 5: ['千輪'], 6: ['三発の打ち分け', '（菊・牡丹・', '冠菊）']}
BG = (24, 22, 20); FG = (240, 232, 220); SUB = (190, 176, 158)

def strips(F):
    meta = json.load(open(SP + f'strip_meta_F{F}.json'))
    for G, m in meta.items():
        fr = m['frames']; b = fr[0]['box']
        # one crop for the whole strip: the barge up to above the burst, the burst's width
        xs = [b['l'][0], b['top'][0], b['side'][0], 2 * b['c'][0] - b['side'][0]]
        x0 = max(0, min(xs) - 30); x1 = min(b['W'], max(xs) + 30)
        y0 = max(0, b['top'][1] - 20); y1 = min(b['H'], b['l'][1] + 40)
        w, h = x1 - x0, y1 - y0; sc = 520 / h; tw, th = int(w * sc), 520
        n = len(fr); pad = 8; top = 64
        sheet = Image.new('RGB', (n * (tw + pad) + pad, top + th + 34), BG); d = ImageDraw.Draw(sheet)
        d.text((pad, 10), f'G{G} {GN[int(G)]}', font=f(24), fill=FG)
        T = m['T']; d.text((pad, 40), f"上昇 {T['r']:.2f}秒 ・ 間 {T['p']:.2f}秒 ・ 開いてから消えるまで {T['lb']:.1f}秒 ・ 一巡 {T['P']/1000:.1f}秒（打ち上げ場所の横から、1発だけ。開き方はF6の1発目＝立体の菊）", font=f(15), fill=SUB)
        for i, q in enumerate(fr):
            im = Image.open(q['f']).convert('RGB')
            sx = im.width / b['W']
            im = im.crop((int(x0 * sx), int(y0 * sx), int(x1 * sx), int(y1 * sx))).resize((tw, th), Image.LANCZOS)
            X = pad + i * (tw + pad); sheet.paste(im, (X, top))
            t = q['t']; rb = T['r'] + T['p']
            lab = f'{t:.2f}秒' + ('（上昇中）' if t < T['r'] else '（間）' if t < rb else f'（開いて{t-rb:.2f}秒）')
            d.text((X + 2, top + th + 6), lab, font=f(14), fill=FG)
        sheet.save(OUT + f'rise_G{G}.png'); print('rise_G' + G, sheet.size)

def compare():
    meta = json.load(open(SP + 'compare_meta.json'))
    cams = meta['cams']; rows = meta['rows']; W, H = 420, 294; pad = 8; lw = 150; top = 70
    sheet = Image.new('RGB', (lw + len(cams) * (W + pad) + pad, top + len(rows) * (H + pad) + pad), BG); d = ImageDraw.Draw(sheet)
    d.text((pad, 10), '花火の開き方の比較（夏の夜・炎川、1発目が開いて約1秒）', font=f(24), fill=FG)
    for j, (k, name) in enumerate(cams):
        d.text((lw + j * (W + pad) + pad, top - 26), name, font=f(18), fill=FG)
    for i, r in enumerate(rows):
        Y = top + i * (H + pad)
        d.text((pad, Y + 8), f"F{r['F']}", font=f(26), fill=FG)
        for k, line in enumerate(FN[r['F']]): d.text((pad, Y + 44 + k * 22), line, font=f(17), fill=FG)
        for j, (k, name) in enumerate(cams):
            im = Image.open(r['shots'][k]).convert('RGB').resize((W, H), Image.LANCZOS)
            sheet.paste(im, (lw + j * (W + pad) + pad, Y))
    sheet.save(OUT + 'burst_compare.png'); print('burst_compare', sheet.size)

def wrap(s, n): return [s[i:i + n] for i in range(0, len(s), n)]

if __name__ == '__main__':
    if sys.argv[1] == 'strips': strips(int(sys.argv[2]))
    else: compare()
