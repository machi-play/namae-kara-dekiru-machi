#!/usr/bin/env python3
"""[opgable] オープニング「なまえがふってくる」の家の切妻にある小さな丸（屋根の中の白っぽい円）を、何に見えるか分かる形にする／なくす。

  python3 fix_opgable.py --variant N -o OUT [--src index.html]   パッチを当てたアプリを OUT に書く（OUT は必須。main には書かない）
  python3 fix_opgable.py --check [--src index.html]              すべてのアンカーが1回ずつあるかだけ確かめる（何も書かない）

  --variant 1  丸窓らしく: 少し濃い枠の輪＋前の窓と同じ WIN_WARM/WIN_COOL のガラス＋十字の桟（洋館の切妻の丸窓・oeil-de-boeuf、旧古河邸など）
  --variant 2  屋根裏の小窓（四角）: 前の窓と同じ十字の桟の小さな四角い窓（屋根裏部屋の妻窓）
  --variant 3  換気口（ガラリ）: 屋根と同じ傾きの小さな三角に3本の横桟（切妻屋根の妻換気ガラリ）
  --variant 4  なし: 煙突のない家は屋根だけ

すべて exact-once。描くのは屋根の三角の中（軒の帯より上、斜辺から十分内側）だけ。
"""
import argparse, sys

A_DOC = "/* a house with windows, an off-centre door with its canopy, eaves, a chimney on some and a tiny gable window on the others */"
A_MARK = "if(!o.ch){c.fillStyle=mix(roof,'#fffaf2',.55);c.beginPath();c.arc(0,-h-w*.2,w*.055,0,7);c.fill()}"

DOC = {
    1: "/* a house with windows, an off-centre door with its canopy, eaves, a chimney on some and a round gable window (an œil-de-bœuf) on the others */",
    2: "/* a house with windows, an off-centre door with its canopy, eaves, a chimney on some and a small square attic window in the gable of the others */",
    3: "/* a house with windows, an off-centre door with its canopy, eaves, a chimney on some and a slatted gable vent (妻換気) on the others */",
    4: "/* a house with windows, an off-centre door with its canopy, eaves and a chimney on some */",
}
MARK = {
    # framed round window: ring a little darker than the roof, glass in the next tone of the house's warm/cool row, a cross bar in the body colour
    1: "if(!o.ch){const gy=-h-w*.2;c.fillStyle=mix(roof,INK,.25);c.beginPath();c.arc(0,gy,w*.075,0,7);c.fill();"
       "c.fillStyle=(o.i+1)%2===0?WIN_WARM:WIN_COOL;c.beginPath();c.arc(0,gy,w*.052,0,7);c.fill();"
       "c.fillStyle=body;c.fillRect(-w*.008,gy-w*.052,w*.016,w*.104);c.fillRect(-w*.052,gy-w*.008,w*.104,w*.016)}",
    # a small square window, barred like the front ones
    2: "if(!o.ch){const s=w*.12,gy=-h-w*.25;c.fillStyle=(o.i+1)%2===0?WIN_WARM:WIN_COOL;c.fillRect(-s/2,gy,s,s);"
       "c.fillStyle=body;c.fillRect(-w*.008,gy,w*.016,s);c.fillRect(-s/2,gy+s/2-w*.008,s,w*.016)}",
    # a louvred vent: a small triangle with the roof's slope, pale, with three dark slat shadows cut to its sides
    3: "if(!o.ch){const b=-h-w*.1,vh=w*.13,vw=vh*1.24/.55;c.fillStyle=mix(roof,'#fffaf2',.45);c.beginPath();c.moveTo(-vw/2,b);c.lineTo(vw/2,b);c.lineTo(0,b-vh);c.closePath();c.fill();"
       "c.fillStyle=mix(roof,INK,.35);[.2,.45,.7].forEach(f=>{const hw=vw/2*(1-f)*.78;c.fillRect(-hw,b-vh*f,hw*2,w*.014)})}",
    4: "",
}
VARIANTS = [0, 1, 2, 3, 4]
ALL = [A_DOC, A_MARK]


def edits(variant):
    if variant == 0:
        return []
    return [(A_DOC, DOC[variant]), (A_MARK, MARK[variant])]


def apply(src, reps):
    for a, b in reps:
        n = src.count(a)
        if n != 1:
            raise SystemExit(f'anchor found {n} times (want 1): {a[:90]!r}')
        src = src.replace(a, b)
    return src


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', default='/home/user/name-town/index.html')
    ap.add_argument('--variant', type=int, choices=VARIANTS)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('-o', '--out')
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    if a.check:
        bad = [(x[:70], src.count(x)) for x in ALL if src.count(x) != 1]
        if not bad:
            for v in VARIANTS:
                apply(src, edits(v))
        print('check: all anchors exactly once' if not bad else f'check FAILED: {bad}')
        sys.exit(1 if bad else 0)
    if a.variant is None or not a.out:
        ap.error('--variant N -o OUT, or --check')
    import os
    if os.path.realpath(a.out).startswith('/home/user/name-town/'):
        ap.error('refusing to write into /home/user/name-town/ (main); write elsewhere and let the merge agent apply it')
    out = apply(src, edits(a.variant))
    open(a.out, 'w', encoding='utf-8').write(out)
    print(f'variant {a.variant}: {len(edits(a.variant))} edits -> {a.out}')


if __name__ == '__main__':
    main()
