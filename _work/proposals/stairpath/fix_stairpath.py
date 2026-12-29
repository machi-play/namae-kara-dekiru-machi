#!/usr/bin/env python3
"""[stairpath] the footpath of paving stones (ZPATH: the zoo's, and the lookout park's when fix_lookout.py is applied) meets its flights of steps squarely.

  python3 fix_stairpath.py --src IN -o OUT     write the patched app
  python3 fix_stairpath.py --check [--src IN]  only verify every anchor is found exactly once

Before: where the footpath goes down the retaining wall by the wall flight, it stopped 4 cm short of the wall (a strip of grass, then the wall's coping
standing proud), its .36 wide end was centred on the plot while the flight's railed landing ran from 6 cm off centre to the far end of the strip
(sideways offset, edges not lining up), and the landing lay 8 mm under the path. The footpath's broad flights were .46 wide, wider than the path,
and the path stopped 3.5 mm short of the top step (a hairline of grass).
After (reference: a park stair whose foot and head land on a paved path of the same width; at a retaining wall, the path widening onto the stair's landing):
  - the wall flight under a footpath climbs to the path's edge (its top step ends in line with it; the flight 2 cm shorter, .28, so it still ends inside the strip),
    and its landing, level with the path, runs from there to the strip's end as before;
  - the path runs on over the wall top to the landing (half a millimetre short of it) and is paved out beside itself to the landing's ends,
    the coping left out along the landing: no grass or coping between, and the paving's edges line up with the landing's;
  - the footpath's broad flights are as wide as the path (3 mm narrower, so the path's edges stay just inside their stone cheeks),
    and the path runs 1 cm onto the top step (no grass between).
Order: independent of the other proposals' anchors (fix_zou.py, fix_kanji.py, fix_lookout.py); apply it before or after them.
Writing to the main app (/home/user/name-town/index.html) is refused. Every replacement is exact-once.
"""
import argparse, os, sys

MAIN = '/home/user/name-town/index.html'

EDITS = [
    # the footpath's broad flights are marked (zp), drawn as wide as the path
    ("if(q&&Math.abs(topY(q)-topY(c))>.05){const [u,l]=topY(c)>topY(q)?[c,q]:[q,c];addLS(u,l.i-u.i,l.j-u.j)}",
     "if(q&&Math.abs(topY(q)-topY(c))>.05){const [u,l]=topY(c)>topY(q)?[c,q]:[q,c];addLS(u,l.i-u.i,l.j-u.j);LSTAIR.find(s=>s.c===u&&s.a===l.i-u.i&&s.b===l.j-u.j).zp=1/* [stairpath] as wide as the path */}"),
    ("LSTAIR.forEach(({c,a,b})=>{const n=C[c.i+a]?.[c.j+b];if(!n)return;const x0=WX(c.i)+.5,z0=WX(c.j)+.5,ty=topY(c),tn=topY(n),H=ty-tn,ns=Math.max(4,Math.ceil(H/.04)),tr=.045,W=.46,",
     "LSTAIR.forEach(({c,a,b,zp})=>{const n=C[c.i+a]?.[c.j+b];if(!n)return;const x0=WX(c.i)+.5,z0=WX(c.j)+.5,ty=topY(c),tn=topY(n),H=ty-tn,ns=Math.max(4,Math.ceil(H/.04)),tr=.045,W=zp?.354:.46,"),
    # its wall flight is marked too
    ("if(best.dh>.05)STAIRS.set(E,{a:best.a,b:best.b,c:[WX(E.i)+.5,WX(E.j)+.5],mid:1})",
     "if(best.dh>.05)STAIRS.set(E,{a:best.a,b:best.b,c:[WX(E.i)+.5,WX(E.j)+.5],mid:1,zp:1})"),
    # the wall flight under a footpath: its top step ends at the path's edge, so the landing starts in line with it (the flight 2 cm shorter, so it still ends inside the strip)
    ("uTop=SR.mid?(dS?dsg*(far?dm+DW:dm-DW):-.06*sg):.41*sg,Lr=SR.mid?(far?.47-(dm+DW):.3):.38,",
     "uTop=SR.mid?(dS?dsg*(far?dm+DW:dm-DW):(SR.zp?-.18:-.06)*sg):.41*sg,Lr=SR.mid?(far?.47-(dm+DW):SR.zp?.28:.3):.38,/* [stairpath] under a footpath the top step ends at the path's edge */"),
    # its landing is level with the path, and keeps its span along the wall (SR.ul) for the path's apron
    ("ll=Math.abs(ue-uTop)-.0012,lm=(uTop+.0012*sg+ue)/2;box(tx?ll:lw,H+.004,tz?ll:lw,x0+a*lc+tx*lm,tn,z0+b*lc+tz*lm,'#cfc6b6')}",
     "ll=Math.abs(ue-uTop)-.0012,lm=(uTop+.0012*sg+ue)/2;box(tx?ll:lw,H+(SR.zp?.012:.004),tz?ll:lw,x0+a*lc+tx*lm,tn,z0+b*lc+tz*lm,'#cfc6b6');if(SR.zp)SR.ul=[Math.min(uTop,ue),Math.max(uTop,ue)]/* [stairpath] level with the footpath, which is paved out to its ends */}"),
    # the coping is left out along the landing, where the footpath crosses the wall top onto it
    ("box(a?co-ci:cl,.04+2*ce,a?cl:co-ci,x0+a*((ci+co)/2-NB)+(a?0:cs),ty-.03-ce,z0+b*((ci+co)/2-NB)+(a?cs:0),cope)",
     "{const Z=stairAt(c,a,b),cut=Z?.zp&&[-.18,.47].map(u=>u*flight(c,a,b,Z).sg).sort((p,q)=>p-q);/* [stairpath] no coping along a footpath's landing: the path runs over the wall top onto it */\n"
     "            (cut?[[-.5-f0,cut[0]],[cut[1],.5+f1]]:[[-.5-f0,.5+f1]]).forEach(([u0,u1])=>box(a?co-ci:u1-u0,.04+2*ce,a?u1-u0:co-ci,x0+a*((ci+co)/2-NB)+(a?0:(u0+u1)/2),ty-.03-ce,z0+b*((ci+co)/2-NB)+(a?(u0+u1)/2:0),cope))}"),
    # the path runs over the wall top to the landing, and is paved out sideways to the landing's ends (an apron), so its edges line up with the landing's
    ("s1=end==null?(fout?.149:eg(x)):end>.05?.29:.54", "s1=end==null?(fout?.149:eg(x)):end>.05?.5-NOTD+.0015:.54"),
    ("if(e[0]===-x[0]&&e[1]===-x[1])run(x,-s0,s1);else{run(e,-w/2,s0);run(x,w/2,s1)}",
     "if(e[0]===-x[0]&&e[1]===-x[1])run(x,-s0,s1);else{run(e,-w/2,s0);run(x,w/2,s1)}\n"
     "        /* [stairpath] above the wall flight: paved out beside the path to the ends of the flight's landing (SR.ul, laid when the wall was built), half a millimetre clear of the path's sides */\n"
     "        const ul=end>.05&&stairAt(c,x[0],x[1])?.ul;if(ul){const [a,b]=x,tx=b?1:0,tz=a?1:0,p0=w/2+.0005,pm=(p0+s1)/2;[[ul[0],-w/2-.0005],[w/2+.0005,ul[1]]].forEach(([u0,u1])=>{if(u1-u0<.002)return;const um=(u0+u1)/2;\n"
     "          RS.push([a?s1-p0:u1-u0,a?u1-u0:s1-p0,x0+a*pm+tx*um,ty,z0+b*pm+tz*um])})}"),
    # at the head of a broad flight the path runs on 1 cm onto the top step (which stands on the plot's edge), so no strip of grass is left between
    ("/* 3.5 mm short of the edge above a flight down (the top step stands on the plot's edge) */eg=([a,b])=>lsAt(c,a,b)?.4965:.5,",
     "/* [stairpath] 1 cm onto the top step of a flight down (it stands on the plot's edge, its top level with the ground), so no grass shows between */eg=([a,b])=>lsAt(c,a,b)?.51:.5,"),
]


def apply(src):
    for a, b in EDITS:
        n = src.count(a)
        if n != 1:
            raise SystemExit('anchor found %d times (need exactly 1): %r' % (n, a[:100]))
        src = src.replace(a, b)
    return src


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--src', default=MAIN)
    ap.add_argument('-o', dest='out')
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    if a.check:
        bad = 0
        for k, (anc, _) in enumerate(EDITS):
            n = src.count(anc)
            print('%2d %d  %s' % (k, n, anc[:70]))
            bad += n != 1
        print('check:', 'ok' if not bad else '%d anchor(s) not found exactly once' % bad)
        sys.exit(1 if bad else 0)
    if not a.out:
        ap.error('-o is required (or use --check)')
    if os.path.realpath(a.out) == os.path.realpath(MAIN):
        raise SystemExit('refusing to write the main app; write a copy with -o and let the merge agent apply it')
    open(a.out, 'w', encoding='utf-8').write(apply(src))
    print('wrote', a.out)


if __name__ == '__main__':
    main()
