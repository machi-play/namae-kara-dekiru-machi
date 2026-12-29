#!/usr/bin/env python3
"""[polaris] 北斗七星と北極星を低く: the Big Dipper and Polaris (斗) stand lower in the sky, so that Polaris is on the stage (and can be tapped) from the view where the
night sky is seen: the lowest slant, looking out over the island's edge (from higher up the stage shows only what lies below the horizon, as before).

  python3 fix_polaris.py --variant N -o OUT [--src index.html]   write the patched app to OUT (never onto the main app)
  python3 fix_polaris.py --check [--src index.html]              only verify that every anchor is found exactly once; writes nothing

  --variant 1  冬の宵の北の空: the Dipper as it stands on a winter evening seen from Japan (January, about 9 pm, Tokyo): to the right (east) of Polaris, standing on its
               handle, the pointer stars level with Polaris; Polaris 10.5° up, the handle's end 2.8° (ref: a star chart of the north sky, 東京 1月21時)
  --variant 2  秋の宵の北の空: the Dipper as now, as it lies on an autumn evening (October, about 9 pm): low under Polaris, the pointers upward to it, drawn smaller
               (0.30 of the present size) so that Polaris is 10.5° up and the bowl's foot 2.8° (ref: a star chart of the north sky, 東京 10月21時)

The lines follow the usual figure, one open chain from the handle's end to Dubhe (the bowl's mouth, Dubhe to Megrez, is not drawn). Both keep the Dipper's shape and Polaris 5 times the pointers' gap beyond Dubhe, on their line. The sky of the app is a small model: in Japan Polaris stands
about 35° up (the latitude); here the whole figure is fitted between the horizon and the top of the lowest view (12.6° up). The Dipper's middle is moved toward the middle
of the starting view (ndc x -0.35 to -0.2; in 1, where Polaris stands left of the Dipper, to +0.45), so Polaris stays clear of the name card on a phone and the Dipper clear of the view buttons. Nothing here draws from the town's random stream.
"""
import argparse, hashlib, os, sys
MAIN = '/home/user/name-town/index.html'
# per variant: the turn of the figure about Polaris (degrees, counter-clockwise as seen looking north: the sky turns this way, a quarter in six hours),
# its size (radians a unit of the figure; 0.42 now), the height of its middle above the horizon (degrees), the starting view's ndc x it is set toward
V = {1: (90, .38, 6.15, .45), 2: (0, .30, 4.23, -.2)}
_P0 = "const P=[[0,0],[.075,.02],[.14,.055],[.2,.08],[.215,.15],[.3,.165],[.31,.09],[.36,-.285]].map(([x,y])=>at((x-.15)*.42,(y-.08)*.42))"


def edits(v):
    q, sc, el, nx = V[v]
    p = ("const P=(()=>{/* [polaris] turned %d° about Polaris (counter-clockwise looking north, as the sky turns), its 7 stars' box centred where the Dipper was, %.2f rad a unit */"
         "const S=[[0,0],[.075,.02],[.14,.055],[.2,.08],[.215,.15],[.3,.165],[.31,.09],[.36,-.285]],a=%d*Math.PI/180,c=Math.cos(a),s=Math.sin(a),"
         "R=S.map(([x,y])=>[(x-.36)*c+(y+.285)*s,(y+.285)*c-(x-.36)*s]),X=R.slice(0,7).map(p=>p[0]),Y=R.slice(0,7).map(p=>p[1]),"
         "cx=(Math.min(...X)+Math.max(...X))/2,cy=(Math.min(...Y)+Math.max(...Y))/2;return R.map(([x,y])=>at((x-cx)*%s,(y-cy)*%s))})()") % (q, sc, q, sc, sc)
    return [
        (_P0, p),
        ("dm.userData.ndc=T.cv.has('dipper')?[-.35,.5]:", "dm.userData.ndc=T.cv.has('dipper')?[%s,.5]:" % nx),
        ("const d=lift(...skyDome.userData.ndc,T.cv.has('dipper')?6.5:", "const d=lift(...skyDome.userData.ndc,T.cv.has('dipper')?%s:" % el),
        # the usual figure: one open chain 瑶光-开阳-玉衡-天权-天玑-天璇-天枢 (Alkaid to Dubhe); the bowl is not closed (no Dubhe-Megrez line)
        ("const L=[0,1,1,2,2,3,3,4,4,5,5,6,6,3].map(", "const L=[0,1,1,2,2,3,3,4,4,5,5,6].map("),
    ]


def apply(t, v):
    for a, b in edits(v):
        n = t.count(a)
        if n != 1:
            raise SystemExit('anchor found %d times: %r' % (n, a[:80]))
        t = t.replace(a, b)
    return t


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--variant', type=int, choices=sorted(V))
    ap.add_argument('--src', default=MAIN)
    ap.add_argument('-o', '--out')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    t = open(a.src, encoding='utf-8').read()
    print('source', a.src, 'md5', hashlib.md5(t.encode('utf-8')).hexdigest())
    if a.check:
        for v in (a.variant,) if a.variant else sorted(V):
            for x, _ in edits(v):
                n = t.count(x)
                print('variant %d  %s  %r' % (v, 'ok ' if n == 1 else 'BAD x%d' % n, x[:60]))
                if n != 1:
                    sys.exit(1)
        print('check ok')
        return
    if not a.variant or not a.out:
        ap.error('--variant and -o are needed (or --check)')
    out = os.path.realpath(a.out)
    if out == os.path.realpath(MAIN) or out.startswith('/home/user/name-town/'):
        sys.exit('refusing to write into the main app folder: ' + out)
    open(out, 'w', encoding='utf-8').write(apply(t, a.variant))
    print('wrote', out, 'variant', a.variant)


if __name__ == '__main__':
    main()
