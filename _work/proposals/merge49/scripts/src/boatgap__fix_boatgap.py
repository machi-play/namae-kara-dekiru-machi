#!/usr/bin/env python3
"""fix_boatgap: the fireworks barges (台船) and the spectator boats (屋形船) keep a little clear water between them and the beach.

Cause: a launch boat only needs its footprint, grown by .06, to lie on open water, so a barge moved a little toward the land by
the site search, or a spectator boat (they prefer the water cells nearest the land), can lie with its hull only ~.1-.3 from
the waterline; the swash's foam edge and the breaker (.15 either side of the waterline) then run right up to its side, and
from above the boat looks beached.

Fix (rule): on the sea, a boat's hull keeps at least FWgap = .6 from the waterline (the edge of the nearest land cell: beach,
lawn, plaza, quay ...). A boat already that far out is left exactly where it is. A boat closer than that is slid straight out to
sea, away from the nearest land, by the missing amount only (at most .45), keeping its heading; the new pose must pass the
app's own site test (open water, clear of bridges and of the other boats) and keep .3 from the island's outer edge; when the
full slide does not fit, 3/4, 1/2 and 1/4 of it are tried, else the boat stays put. Boats on a river are not moved. The
fireworks rise from the barge's mortar racks, so the bursts move with the barge; the still water under the hulls
(fix_bargeswell) is registered from the final pose.

Apply on top of fix_bargeswell.py (it also works on the plain app); with fix_shoreline --variant 1 and fix_calmsea too.

usage: fix_boatgap.py [--check] [--src index.html] [-o out.html]
"""
import argparse, hashlib, pathlib, sys

MAIN = pathlib.Path('/home/user/name-town/index.html').resolve()
FORBID = MAIN.parent

R = [
    # the rule: the hull's clearance to the land, and the slide out to sea
    ("        FWpick=(rk,i0,fp,share)=>{",
     "        /* [boatgap] on the sea a hull keeps FWgap clear of the waterline (the nearest land cell's edge): FWshore gives the hull's\n"
     "           distance to land and the way out to sea; FWsea slides a boat that is closer straight out by the missing amount (at most .45,\n"
     "           heading kept), if the slid pose still passes FWok and stays .3 inside the island; else 3/4, 1/2, 1/4 of it, else no move */\n"
     "        FWgap=.6,FWshore=(x,z,r,fp)=>{let d=9,nx=0,nz=0;FWpts(x,z,r,fp,0).forEach(([px,pz])=>{const ci=Math.floor(px+N/2),cj=Math.floor(pz+N/2);\n"
     "            for(let i=ci-2;i<=ci+2;i++)for(let j=cj-2;j<=cj+2;j++){const c=C[i]?.[j];if(!c||isW(c))continue;const x0=WX(i),z0=WX(j),qx=Math.min(Math.max(px,x0),x0+1),qz=Math.min(Math.max(pz,z0),z0+1),e=Math.hypot(px-qx,pz-qz);\n"
     "              if(e<d){d=e;nx=e>1e-6?(px-qx)/e:0;nz=e>1e-6?(pz-qz)/e:0}}});return {d,nx,nz}},\n"
     "        FWsea=(P,fp)=>{if(!P||FWcell(P.x,P.z)?.t!=='sea')return P;const s0=FWshore(P.x,P.z,P.r,fp);if(s0.d>=FWgap)return P;\n"
     "          const inI=Q=>FWpts(Q.x,Q.z,Q.r,fp,.3).every(([a,b])=>Math.abs(a)<N/2&&Math.abs(b)<N/2);\n"
     "          for(const f of [1,.75,.5,.25]){const g=s0.d+(FWgap-s0.d)*f;let Q={x:P.x,z:P.z,r:P.r};\n"
     "            for(let it=0;it<6;it++){const s=FWshore(Q.x,Q.z,Q.r,fp);if(s.d>=g-.005)break;if(!s.nx&&!s.nz)break;Q={x:Q.x+s.nx*(g-s.d+.002),z:Q.z+s.nz*(g-s.d+.002),r:Q.r}}\n"
     "            if(Math.hypot(Q.x-P.x,Q.z-P.z)<=.45&&FWshore(Q.x,Q.z,Q.r,fp).d>=g-.01&&inI(Q)&&FWok(Q.x,Q.z,Q.r,fp))return Q}return P},\n"
     "        FWpick=(rk,i0,fp,share)=>{"),
    # the barge's pose (also used for its bursts: they rise from its racks)
    ("if(FWsel.has(c)){if(share)return c;continue}const P=FWpose(c,fp);if(P){",
     "if(FWsel.has(c)){if(share)return c;continue}const P=FWsea(FWpose(c,fp),fp);if(P){"),
    # the spectator boats
    ("grp.position.set(WX(o.c.i)+.5,WY,WX(o.c.j)+.5);grp.rotation.y=o.ax[0]?0:Math.PI/2;",
     "{const Q=FWsea({x:WX(o.c.i)+.5,z:WX(o.c.j)+.5,r:o.ax[0]?0:Math.PI/2},fp);grp.position.set(Q.x,WY,Q.z);grp.rotation.y=Q.r}"),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--src', default=str(MAIN))
    ap.add_argument('-o', '--out')
    a = ap.parse_args()
    h = pathlib.Path(a.src).read_text(encoding='utf-8')
    bad = 0
    for old, new in R:
        n = h.count(old)
        if n != 1:
            print(f'anchor x{n}: {old[:80]!r}'); bad += 1
    if 'FWgap=' in h:
        print('already applied'); bad += 1
    if bad:
        sys.exit(1)
    print('md5 src', hashlib.md5(h.encode()).hexdigest(), f'{len(R)} anchors OK')
    if a.check:
        return
    if not a.out:
        sys.exit('give -o OUT (this script never writes the main app)')
    out = pathlib.Path(a.out).resolve()
    if out == MAIN or FORBID in out.parents:
        sys.exit('refusing to write under /home/user/name-town/')
    for old, new in R:
        h = h.replace(old, new, 1)
    out.write_text(h, encoding='utf-8')
    print('wrote', out)


if __name__ == '__main__':
    main()
