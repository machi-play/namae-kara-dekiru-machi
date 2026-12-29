#!/usr/bin/env python3
"""treepit: 「ここの緑が汚い」 -- the ground inside the library's ring bench (木陰の丸ベンチ) looked dirty in winter.

Why: the pit's floor is a flat octagon of low green ground cover ('#4f7f3c') that keeps its colour all year. In winter the
app's snow cover lies on it, masked by the town's top-down snow height map; the zelkova's bare winter branches stand over
the pit, and that map (2048 texels for the whole town, nearest-sampled) draws their shelter as stair-stepped blocks, so the
pit came out as green and white pixels. A white lawn under the same branches shows nothing of it (snow on snow-white);
only a surface that stays dark green does.

The fix: in winter the pit is one even cover of snow -- the library lawn's own winter white -- and is kept out of the
app's snow cover (nosnow), so no height-map step can show on it. Spring, summer and autumn keep the calm, flat green
ground cover (タマリュウ-like low cover, one colour) as before. Geometry is unchanged.

Apply after: rainbow v6 -> opadapt v5 -> opgable v4 -> groundlook v5 -> benchsnow v1.

  --check      only verify that every anchor occurs exactly once (nothing written)
  --src SRC    the app file to read (required)
  -o DST       where to write (required unless --check; never into the main app's folder)
  --variant 1  accepted (the only variant)

usage: python3 fix_treepit.py --src SRC -o DST   |   python3 fix_treepit.py --src SRC --check
Every replacement must match exactly once or nothing is written.
"""
import sys, os

MAIN_DIR = '/home/user/name-town'
REPS = [
    ("CY(.134,.134,ST-.074,8,'#4f7f3c',PX,.047,PZ,{},false).rotation.y=Math.PI/8;",
     "{const gc=CY(.134,.134,ST-.074,8,winter?lawn:'#4f7f3c',PX,.047,PZ,{},false);gc.rotation.y=Math.PI/8;"
     "/* in winter the pit lies under one even cover of snow, kept out of the app's snow cover: under the bare crown's branches its height map would step a green floor into pixels */"
     "if(winter)gc.userData.nosnow=1}"),
]


def main(a):
    src = dst = None
    check = False
    i = 0
    while i < len(a):
        x = a[i]
        if x == '--src': src = a[i + 1]; i += 2
        elif x == '-o': dst = a[i + 1]; i += 2
        elif x == '--variant':
            if a[i + 1] != '1': sys.exit('--variant: only 1 exists')
            i += 2
        elif x == '--check': check = True; i += 1
        else: sys.exit('unknown argument: ' + x)
    if not src:
        sys.exit('--src is required')
    t0 = open(src, encoding='utf-8').read()
    t, bad = t0, []
    for o, n in REPS:
        c = t.count(o)
        if c != 1:
            bad.append((c, o))
            continue
        t = t.replace(o, n)
    if bad:
        for c, o in bad:
            print('anchor x%d: %s' % (c, o[:90]))
        sys.exit(1)
    if check:
        print('check ok: %d anchor(s), each exactly once' % len(REPS))
        return
    if not dst:
        sys.exit('-o is required')
    rd = os.path.realpath(dst)
    md = os.path.realpath(MAIN_DIR)
    if rd == md or rd.startswith(md + os.sep):
        sys.exit('refusing to write into the main app folder ' + MAIN_DIR)
    assert t.count('\n') == t0.count('\n')
    open(dst, 'w', encoding='utf-8').write(t)
    print('wrote', dst)


if __name__ == '__main__':
    main(sys.argv[1:])
