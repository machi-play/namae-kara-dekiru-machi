#!/usr/bin/env python3
"""hedgesnow: the snow on the winter clipped hedges (the city hall's planters and every other hedge dressed by HWX /
hedgeR) reads clean white instead of a little dirty. Coverage (how far the snow cap reaches, its thickness, where it
lies) is unchanged; only its colour and the tiny jitter of its surface change.

Why it looks dirty now:
  * the snow's own colour is a blue-grey (#d3dbe6, shaded down to 80 % at its foot), darker than the town's snow;
  * about one vertex in five is pulled 60 % toward a grey-green (#4f6e4a) by a per-vertex hash, so the cap is
    sprinkled with small grey-green smudges (mottling, interpolated across the triangles);
  * the cap's vertices are jittered up and down by up to 3 mm and the winter hedge is flat-shaded, so each little
    facet catches the light differently: a speckle of light and dark facets on top.

  --variant N  0 leaves the file unchanged; 1 (default), 2 or 3
     1  綿帽子      clean white cap like the town's snow, gently shaded, no green showing, smooth surface
     2  やわらかなまだら  clean white, with a few large soft-edged patches where clean green shows through
     3  ふちだけ緑     clean white; the thin edge of the cap lets the green show softly all round, the top stays white
  --check      only verify that every anchor occurs exactly once (nothing written)
  --src SRC    the app file to read (required)
  -o DST       where to write (required; never into the main app's folder)

usage: python3 fix_hedgesnow.py --src SRC -o DST [--variant 1]   |   python3 fix_hedgesnow.py --src SRC --check
Every replacement must match exactly once or nothing is written.
"""
import sys, os

MAIN_DIR = '/home/user/name-town'

# the snow's colour at x,y,z of a hedge's snow, t its height up the snow (0 at its foot, 1 at its crown); c is set and returned
BODY = {
    0: "c.copy(HSN0).multiplyScalar(.8+.2*t);if(hsh(x*1.7,y*.3,z*2.3)>.32)c.lerp(HSG0,.6);",
    1: "c.copy(HSW).multiplyScalar(.9+.1*t);",
    2: "c.copy(HSW).multiplyScalar(.9+.1*t).lerp(HSG,.65*hss(.3,.7,.5*(Math.sin(x*97+z*31+.7)+Math.sin(z*83-x*41+2.1))));",
    3: "c.copy(HSW).multiplyScalar(.9+.1*t).lerp(HSG,.55*hss(.45,.1,t));",
}
# how much of today's up-and-down jitter of the snow's surface is kept
JIT = {0: '1', 1: '0', 2: '.3', 3: '.3'}


def helper(body, jit):
    return ("const SNW='#d3dbe6';\n"
            "  /* [hedgesnow] the hedges' snow: hsnow(c,t,x,y,z) its colour at x,y,z (t its height up the snow, 0 at its foot, 1 at its crown), the same white as the town's snow; HSJ how much its surface is jittered */\n"
            "  const HSN0=new THREE.Color(SNW),HSG0=new THREE.Color('#4f6e4a'),HSW=new THREE.Color().setRGB(.93,.95,.975),HSG=new THREE.Color('#3f7a3a'),"
            "hsh=(x,y,z)=>{const v=Math.sin(x*91.7+y*47.3+z*13.1)*43758.5453;return v-Math.floor(v)-.5},hss=(a,b,v)=>{const k=Math.min(1,Math.max(0,(v-a)/(b-a)));return k*k*(3-2*k)},\n"
            "    hsnow=(c,t,x,y,z)=>{" + body + "return c},HSJ=()=>" + jit + ";")


def reps(body, jit, base):
    return [
        ("const SNW='#d3dbe6';", helper(body, jit)),
        ("const GS=new THREE.Color(HWX.show),snow=(geo,y0,y1,pat)=>{paint(geo,SNW,y0,y1,.8,1);const g2=parts[parts.length-1],p=g2.attributes.position,ca=g2.attributes.color,c=new THREE.Color();\n"
         "      for(let i=0;i<p.count;i++){const t=nz(p.getX(i)*1.7,p.getY(i)*.3,p.getZ(i)*2.3);if(t>pat){c.fromBufferAttribute(ca,i).lerp(GS,.6);ca.setXYZ(i,c.r,c.g,c.b)}}};",
         "const snow=(geo,y0,y1)=>{paint(geo,SNW,y0,y1,.8,1);const g2=parts[parts.length-1],p=g2.attributes.position,ca=g2.attributes.color,c=new THREE.Color();\n"
         "      for(let i=0;i<p.count;i++){const y=p.getY(i);hsnow(c,Math.min(1,Math.max(0,(y-y0)/(y1-y0))),p.getX(i),y,p.getZ(i));ca.setXYZ(i,c.r,c.g,c.b)}};"),
        ("+nz(x+b.q,1,z)*.003*(1-v)-rim*.004", "+nz(x+b.q,1,z)*.003*HSJ()*(1-v)-rim*.004"),
        ("th*(1-Math.acos(Math.min(1,y))/TM)+nz(x+b.q,y,z)*.02;", "th*(1-Math.acos(Math.min(1,y))/TM)+nz(x+b.q,y,z)*.02*HSJ();"),
        ("SC=new THREE.Color(SNW),SH=new THREE.Color(HWX.show),", "SC=hsnow(new THREE.Color(),1,0,0,0).clone(),"),
        ("sc=(X,Y)=>{c.copy(SC).multiplyScalar(.8+.2*Math.max(0,Math.min(1,(Y-u.h+.01)/(T+.01))));const Wp=pt(F,X,Y,c);if(hs(Wp[0]*1.7,Wp[1]*.3,Wp[2]*2.3)>.32){c.setRGB(Wp[3],Wp[4],Wp[5]).lerp(SH,.6);Wp[3]=c.r;Wp[4]=c.g;Wp[5]=c.b}return Wp},",
         "sc=(X,Y)=>{const Wp=pt(F,X,Y,c);hsnow(c,Math.max(0,Math.min(1,(Y-u.h+.01)/(T+.01))),Wp[0],Wp[1],Wp[2]);Wp[3]=c.r;Wp[4]=c.g;Wp[5]=c.b;return Wp},"),
    ]


VARIANTS = {v: reps(BODY[v], JIT[v], None) for v in (1, 2, 3)}
REPS = VARIANTS[1]


def page_reps():
    """the test page: every variant in one file, picked by window.__HSV when a hedge is built"""
    body = "switch(window.__HSV|0){" + "".join("case %d:%sbreak;" % (v, BODY[v]) for v in (1, 2, 3)) + "default:" + BODY[0] + "}"
    jit = "[" + ",".join(JIT[v] for v in (0, 1, 2, 3)) + "][window.__HSV|0]"
    return reps(body, jit, None)


def main(a):
    src = dst = None
    var = 1
    check = False
    i = 0
    while i < len(a):
        x = a[i]
        if x == '--src': src = a[i + 1]; i += 2
        elif x == '-o': dst = a[i + 1]; i += 2
        elif x == '--variant': var = int(a[i + 1]); i += 2
        elif x == '--check': check = True; i += 1
        else: sys.exit('unknown argument: ' + x)
    if not src:
        sys.exit('--src is required')
    if var not in (0, 1, 2, 3):
        sys.exit('--variant must be 0, 1, 2 or 3')
    t0 = open(src, encoding='utf-8').read()
    reps_ = VARIANTS.get(var, VARIANTS[1])
    bad = [(o[:70], t0.count(o)) for o, _ in reps_ if t0.count(o) != 1]
    if bad:
        for o, c in bad:
            print('anchor x%d: %s' % (c, o))
        sys.exit(1)
    if check:
        print('check ok: %d anchor(s), each exactly once' % len(reps_))
        return
    if not dst:
        sys.exit('-o is required')
    rd = os.path.realpath(dst)
    if rd == os.path.realpath(MAIN_DIR) or rd.startswith(os.path.realpath(MAIN_DIR) + os.sep):
        sys.exit('refusing to write into the main app folder ' + MAIN_DIR)
    t = t0
    if var:
        for o, n in reps_:
            t = t.replace(o, n)
    open(dst, 'w', encoding='utf-8').write(t)
    print('wrote', dst, 'variant', var)


if __name__ == '__main__':
    main(sys.argv[1:])
