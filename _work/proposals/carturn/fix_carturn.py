#!/usr/bin/env python3
"""carturn (「車が曲がる時に歩行者がいて、それを待っていたら赤になったぽくて曲がり切れず止まってしまった」): a car inside a signalled crossroads clears it.

A car past its stop line (inside the junction box) is not held by its light; it yields to people out on the crossing it is about to drive over,
and then finishes its turn, red or not (道路交通法: a vehicle already in the intersection leaves it; it gives way to pedestrians on the crosswalk).
Before, a turning car stopped mid-turn (its look-ahead over the exit crossing's band) has its middle 30-55 cm from the crossing's line, outside
the 30 cm a walker checks before setting out, so on the walk signal (which runs with the turning car's own green) people kept setting out in
front of it and it got through only after the walk had ended, by then on yellow or red. Now nobody sets out onto a crossing a car in the box has
come up to (xHit: the same band test the car uses), so it waits only for those already on it. Cars before the stop line stop for yellow/red as before.

The people (walkers) are the walkers proposal (/home/user/proposals/walkers/fix_walkers.py). If IN does not have them yet, they are applied first
(--walkers N, --narrow X, as on that proposal's test page: variant 4, narrow way C), then this fix.

usage:  python3 fix_carturn.py [--check] [--src IN] [-o OUT] [--walkers N] [--narrow A|B|C]
        defaults: --src /home/user/name-town/index.html  -o /home/user/proposals/carturn/out.html
Every anchor must occur exactly once or nothing is written; OUT may not be anywhere under /home/user/name-town.
"""
import argparse, os, sys

MAIN = '/home/user/name-town/index.html'
MAIN_DIR = '/home/user/name-town'
OUT = '/home/user/proposals/carturn/out.html'
WALKERS = '/home/user/proposals/walkers'

# the crossing's band test of a car's look-ahead (its front, and a point 23 cm on), shared by the car's check and the walkers' setting out
XV0 = "        const XV=1.25,"
XV1 = ("        /* [carturn] a car's look-ahead p over crossing s's band (12 cm either side of its line, whichever way the car is heading, a turning one too) */\n"
       "        const xHit=(p,s)=>{const ex=(s.q[0]-s.p[0])/s.len,ez=(s.q[1]-s.p[1])/s.len,cx=(s.p[0]+s.q[0])/2,cz=(s.p[1]+s.q[1])/2;\n"
       "          return [[.19,.09],[.19,-.09],[.42,.09],[.42,-.09],[.42,0]].some(([a,b])=>{const x=p.x+p.hx*a+p.hz*b-cx,z=p.z+p.hz*a-p.hx*b-cz;return Math.abs(x*ex+z*ez)<s.len/2+.02&&Math.abs(z*ex-x*ez)<.12})};\n"
       "        const XV=1.25,")
# setting out: nor onto a crossing a car inside the crossroads has come up to (it is clearing the box and goes first)
XOK0 = "return !CARS.some(o=>o.car.visible&&sd(o.p.x,o.p.z,s.p[0],s.p[1],s.q[0],s.q[1])<.3*.3)},"
XOK1 = "return !CARS.some(o=>o.car.visible&&(sd(o.p.x,o.p.z,s.p[0],s.p[1],s.q[0],s.q[1])<.3*.3||/* [carturn] */!o.seg.kind&&XR.has(o.seg.c)&&xHit(o.p,s)))},"
STOP0 = ("return {stop:p=>P.some(w=>{if(!w.g.visible)return false;const dx=w.x-p.x,dz=w.z-p.z,al=dx*p.hx+dz*p.hz;if(al>0&&al<.36&&Math.abs(dx*p.hz-dz*p.hx)<.14)return true;if(w.s.k!=='x'||w.xw)return false;\n"
         "          const s=w.s,ex=(s.q[0]-s.p[0])/s.len,ez=(s.q[1]-s.p[1])/s.len,cx=(s.p[0]+s.q[0])/2,cz=(s.p[1]+s.q[1])/2;\n"
         "          return [[.19,.09],[.19,-.09],[.42,.09],[.42,-.09],[.42,0]].some(([a,b])=>{const x=p.x+p.hx*a+p.hz*b-cx,z=p.z+p.hz*a-p.hx*b-cz;return Math.abs(x*ex+z*ez)<s.len/2+.02&&Math.abs(z*ex-x*ez)<.12})})}})();")
STOP1 = ("return {stop:p=>P.some(w=>{if(!w.g.visible)return false;const dx=w.x-p.x,dz=w.z-p.z,al=dx*p.hx+dz*p.hz;if(al>0&&al<.36&&Math.abs(dx*p.hz-dz*p.hx)<.14)return true;"
         "return w.s.k==='x'&&!w.xw&&xHit(p,w.s)})}})();")
EDITS = [(XV0, XV1), (XOK0, XOK1), (STOP0, STOP1)]
# the comment over the car's check
NOTE0 = "/* a car stops for anyone just in front of it, and short of a crossing someone is on: it does not move while its front, or a point 23 cm on, is over the\n           crossing's band (12 cm either side of its line, whichever way the car is heading, a turning one too) */"
NOTE1 = ("/* a car stops for anyone just in front of it, and short of a crossing someone is on: it does not move while its front, or a point 23 cm on, is over the\n"
         "           crossing's band (xHit); [carturn] so one inside a crossroads waits only for those already out on the crossing, and then clears the box, red or not */")
EDITS.append((NOTE0, NOTE1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--src', default=MAIN)
    ap.add_argument('-o', default=OUT)
    ap.add_argument('--walkers', type=int, default=4, choices=(1, 2, 3, 4))
    ap.add_argument('--narrow', default='C', choices=('A', 'B', 'C'))
    a = ap.parse_args()
    s = open(a.src, encoding='utf-8').read()
    if 'return {stop:p=>P.some(' not in s:
        sys.path.insert(0, WALKERS)
        import fix_walkers
        for o, n in fix_walkers.edits(a.walkers, a.narrow):
            c = s.count(o)
            if c != 1:
                print('walkers anchor x%d: %s; nothing written' % (c, o[:60])); return 1
            s = s.replace(o, n)
        print('walkers applied first (variant %d, narrow way %s)' % (a.walkers, a.narrow))
    for o, n in EDITS:
        c = s.count(o)
        print('%d  %s' % (c, o[:70].replace('\n', ' ')))
        if c != 1:
            print('anchor not exact-once; nothing written'); return 1
    if a.check:
        print('ok: all anchors exact-once in', a.src); return 0
    out = os.path.realpath(a.o)
    if out == os.path.realpath(MAIN) or out.startswith(os.path.realpath(MAIN_DIR) + os.sep):
        print('refusing to write under', MAIN_DIR); return 2
    for o, n in EDITS:
        s = s.replace(o, n)
    open(a.o, 'w', encoding='utf-8').write(s)
    print('wrote', a.o); return 0


if __name__ == '__main__':
    sys.exit(main())
