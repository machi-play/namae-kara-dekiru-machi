#!/usr/bin/env python3
"""[wheelshadow] the Ferris wheel's shadow flickers (観覧車の影がちらつく).

  python3 fix_wheelshadow.py --variant N --src index.html -o OUT   write the patched app (refuses to write the main app)
  python3 fix_wheelshadow.py --check --src index.html              only verify that every anchor is found exactly once; writes nothing

Cause (measured): the wheel's 28 spokes are 2.4 cm thick, about two texels of the sun's shadow map (1.1 cm a texel on a 13-cell island).
As the wheel turns, each spoke is rasterised into the map at a new angle and sub-texel phase every frame, so its thin shadow line on the ground
breaks into dashes that pop and pulse. Measured on the ground shadow (12 px tiles, frame-to-frame second difference of the shadow's darkness):
the spokes' shadow is about twice as rough as the cabins' and four times the rest, and an 8192 map halves it (so it is shadow-map aliasing).
The shadows on the wheel itself (cabins) are not the problem: their roughness is the same with an 8192 map (it is the cabins' own motion).

  --variant 0  現在: unchanged
  --variant 1  細い骨は影なし: the 28 spokes no longer cast into the sun's shadow map; rims, inner rings, cross-bars, legs and cabins cast as before
  --variant 2  太い部分だけ影: as 1, and the two inner rings (3.6 cm, three texels) do not cast either: only the outer rims, legs, cross-bars and cabins

Tested and not proposed: drawing the spokes into the shadow map about twice as thick (shadow pass only, so they keep a shadow line): the ground
shadow's roughness barely drops (5.2 -> 4.8 against 2.6 for variant 1), the wider line still breaks up as it turns. A bigger map (4096/8192) or other
bias settings would change every shadow in the town; the wheel's own surfaces show no shadow acne (their roughness is the same at 8192).

Only the wheel's own parts are touched. The sun, its shadow map settings and every other shadow in the town are exactly as before.
"""
import argparse, os, sys

MAIN = '/home/user/name-town/index.html'
A_ROD = "const rod=(x0,y0,x1,y1,zz,r)=>{const L=Math.hypot(x1-x0,y1-y0),m=new THREE.Mesh(new THREE.CylinderGeometry(r,r,L,6),steel);m.position.set((x0+x1)/2,(y0+y1)/2,zz);m.rotation.z=Math.atan2(y1-y0,x1-x0)-Math.PI/2;wh.add(m)};"
A_INR = "const inr=new THREE.Mesh(new THREE.TorusGeometry(R*.58,.018,6,36),steel);inr.position.z=zz;wh.add(inr)});"
A_CAST = "grp.traverse(m=>{if(m.isMesh&&!m.material.transparent)m.castShadow=true});anim.push(t=>{const a=t*.00022;"
VARIANTS = [0, 1, 2]

def edits(v, page=False):
    """[(old, new)] for variant v (page=True: every variant in one file, chosen when the town is built by window.__WSV, 0/1/2; for the test page only)"""
    if not page and v == 0:
        return []
    V = '(window.__WSV|0)' if page else str(v)
    if page:
        rod = A_ROD[:-len("wh.add(m)};")] + "if(" + V + ")m.userData.noCast=1;wh.add(m)};"
        inr = A_INR[:-len("wh.add(inr)});")] + "if(" + V + "===2)inr.userData.noCast=1;wh.add(inr)});"
        return [(A_ROD, rod), (A_INR, inr),
                (A_CAST, A_CAST.replace("m.castShadow=true", "m.castShadow=!m.userData.noCast"))]
    tag = "/* [wheelshadow] a spoke (2.4 cm, two shadow-map texels) casts no shadow: its thin shadow line broke into flickering dashes as the wheel turned */"
    if v in (1, 2):
        out = [(A_ROD, A_ROD[:-len("wh.add(m)};")] + "m.userData.noCast=1;wh.add(m)};" + tag),
               (A_CAST, A_CAST.replace("m.castShadow=true", "m.castShadow=!m.userData.noCast"))]
        if v == 2:
            out.insert(1, (A_INR, A_INR[:-len("wh.add(inr)});")] + "inr.userData.noCast=1;/* [wheelshadow] nor do the thin inner rings */wh.add(inr)});"))
        return out
    raise SystemExit('unknown variant %r' % v)


def apply(src, v, page=False):
    t = src
    for a, b in edits(v, page):
        n = t.count(a)
        if n != 1:
            raise SystemExit('anchor found %d times (must be 1): %r' % (n, a[:90]))
        t = t.replace(a, b)
    return t


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=VARIANTS)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--src', required=True)
    ap.add_argument('-o', '--out')
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    if a.check:
        for v in VARIANTS[1:]:
            for x, _ in edits(v):
                n = src.count(x)
                print('v%d %s %r' % (v, 'ok ' if n == 1 else 'BAD(%d)' % n, x[:70]))
                if n != 1:
                    sys.exit(1)
        print('check ok')
        return
    if a.variant is None or not a.out:
        ap.error('--variant N and -o OUT (or --check)')
    if os.path.realpath(a.out) == os.path.realpath(MAIN) or os.path.realpath(os.path.dirname(os.path.abspath(a.out))) == os.path.realpath(os.path.dirname(MAIN)):
        raise SystemExit('refusing to write into the main app folder: ' + a.out)
    open(a.out, 'w', encoding='utf-8').write(apply(src, a.variant))
    print('wrote', a.out, 'variant', a.variant)


if __name__ == '__main__':
    main()
