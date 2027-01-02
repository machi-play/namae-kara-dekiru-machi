#!/usr/bin/env python3
"""[carstuck] 「車もそこに止まったまま、全く動かなくなってしまった」: cars gridlocked between two signalled crossroads.

  python3 fix_carstuck.py --src IN.html -o OUT.html [--variant 1]   write the patched app to OUT (never into /home/user/name-town/)
  python3 fix_carstuck.py --check --src IN.html                     only verify that every anchor occurs exactly once; writes nothing

Root cause (main, traffic block): a car at the stop line enters a crossroads as soon as no other car is inside it on a crossing path
(the "one car at a time" rule), whether or not there is room for it beyond. With the exit lane full it stops inside the junction box
(held by the car ahead), and the box stays "taken" for every other approach. Two crossroads joined by a short street then lock each
other for good: in each box a car waits for the queue in the street, whose front car waits at the other junction's stop line for the
car standing in that box. The walkers build (30 s signal cycle, cars waiting for pedestrians) makes the queues long enough to show it.

  --variant 1  交差点の先詰まり禁止 (道路交通法 第50条 交差点等への進入禁止): a car enters a crossroads only if it will stand wholly outside the
               box beyond it: the first car standing still in its exit lane (up to two cells on), less .78 for every car that will be ahead
               of it (moving in that lane, or in the junction going the same way), must leave its middle .19 past the box's edge; a dead end
               or another crossroads right beyond must be empty, a level crossing beyond must not be warning. A car held at the stop line
               this way for 4 s takes another way out that has room (straight on first; no random draw), so a full street is driven round.
               Once its nose is about to reach the box (.3 before the edge) it is committed and never stops half in it for this.

Everything else (signals, keep-left paths, spacing, dead ends, level crossings, tunnels, speeds) is unchanged. Nothing here draws a random
number (neither the town's stream nor Math.random), so towns lay out and cars choose their ways as before.
The anchors are in the traffic block only; the walkers patch (fix_walkers.py) edits other lines of it and stacks with this one.
"""
import argparse, os, sys

MAIN_DIR = '/home/user/name-town'
VARIANTS = [1]

# 1) helpers, defined once next to the tunnel portals list (before the frame loop)
A1 = "      const ports=[];roads.forEach(c=>[0,1,2,3].forEach(d=>{if(portal(c,d))ports.push([c,d])}));"
B1 = A1 + """
      /* [carstuck] 交差点の先詰まり禁止 (道路交通法 第50条): room for one more car beyond crossroads n on its way out d. The first car standing still in the exit lane
         (this cell and, along a plain street, the next), less .78 for each car that will be ahead of it (moving in that lane, or in the junction going out the same way), must leave
         this car's middle .19 past the box's edge; a dead end or another crossroads right beyond must be empty, and a level crossing there must not be warning */
      const csDead=(e,d)=>![0,1,2,3].some(k=>k!==opp(d)&&(link(e,k)||portal(e,k))),
        csRoom=(c,n,d)=>{if(!link(n,d))return true;let e=nb(n,d),dd=d,x0=0;const ahead=CARS.filter(o=>o!==c&&o.seg.c===n&&!o.seg.kind&&o.seg.dout===d).length;
          if(e.xw)return false;if(XR.has(e)||csDead(e,d))return !ahead&&!CARS.some(o=>o!==c&&o.seg.c===e);
          const L=[];for(let h=0;h<2&&e;h++){for(const o of CARS)if(o!==c&&o.seg.c===e&&!o.seg.kind&&o.seg.din===dd)L.push([x0+o.s,!!o.mv]);
            const ex=[0,1,2,3].filter(k=>k!==opp(dd)&&link(e,k));if(ex.length!==1||XR.has(nb(e,ex[0])))break;dd=ex[0];e=nb(e,dd);x0+=1}
          const xs=Math.min(1e9,...L.filter(q=>!q[1]).map(q=>q[0])),k=ahead+L.filter(q=>q[1]&&q[0]<xs).length;return xs-(k+1)*.78>=.19};"""

# 2) the junction rule: after the occupancy test, the room test (only before the car is committed), and the way round after 4 s
A2 = "            if(CARS.some(o=>o!==c&&o.seg.c===n&&!o.seg.kind&&!(st&&o.seg.din===o.seg.dout&&(o.seg.din===sg.dout||o.seg.din===opp(sg.dout)))))return}}"
B2 = """            if(CARS.some(o=>o!==c&&o.seg.c===n&&!o.seg.kind&&!(st&&o.seg.din===o.seg.dout&&(o.seg.din===sg.dout||o.seg.din===opp(sg.dout)))))return
            /* [carstuck] and it does not go in without room to stand beyond the box; held so 4 s, it takes another way out that has room (straight on first) */
            if(c.s<sg.len-.3&&!csRoom(c,n,c.nd)){c.rw=(c.rw||0)+dt;if(c.rw>4000){const alt=[sg.dout,0,1,2,3].filter(d=>d!==opp(sg.dout)&&d!==c.nd&&(link(n,d)||portal(n,d))&&csRoom(c,n,d));if(alt.length){c.nd=alt[0];c.rw=0}}return}c.rw=0}}"""


def edits(v=1):
    return [(A1, B1), (A2, B2)]


def apply(src, v=1):
    for a, b in edits(v):
        n = src.count(a)
        if n != 1:
            raise SystemExit('anchor found %d times (need exactly 1): %r' % (n, a[:100]))
        src = src.replace(a, b)
    return src


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=VARIANTS, default=1)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--src', required=True)
    ap.add_argument('-o', dest='out')
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    if a.check:
        ok = True
        for i, (x, _) in enumerate(edits(a.variant), 1):
            n = src.count(x)
            print('anchor %d: %d' % (i, n))
            ok &= n == 1
        print('ok' if ok else 'FAIL')
        sys.exit(0 if ok else 1)
    if not a.out:
        ap.error('-o OUT is required (or --check)')
    out = os.path.realpath(a.out)
    if out == os.path.realpath(MAIN_DIR) or out.startswith(os.path.realpath(MAIN_DIR) + os.sep):
        raise SystemExit('refusing to write into %s' % MAIN_DIR)
    open(out, 'w', encoding='utf-8').write(apply(src, a.variant))
    print('wrote %s (variant %d)' % (out, a.variant))


if __name__ == '__main__':
    main()
