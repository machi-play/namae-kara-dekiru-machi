#!/usr/bin/env python3
"""[mtntrunk] the firs on a 山あい town's mountain stand on a trunk of their own, as real conifers on a slope do.

Until now a mountain fir was only its foliage, whose lowest ring was laid onto the slope point by point, so it read as a cone pushed into the
ground. Now its foliage stands upright on a short brown trunk: the lowest branches clear the ground all round and leave some trunk showing on
the uphill side (more on the downhill side, as on a real slope), the trunk's foot goes a little into the ground at its lowest point (so it never
stands on air), and each tier of foliage is closed underneath. Where it stands, its size, colour and every draw from the cell's random stream
are as before; the bit of trunk shown varies by a hash of the spot.
  --variant 1  a short trunk, like a young fir on a hillside,
  --variant 2  a taller bare trunk, like a planted cedar forest whose lower branches are pruned.

usage: fix_mtntrunk.py --variant 1|2 --src IN.html -o OUT.html
       fix_mtntrunk.py --check --src IN.html          (only verifies that every anchor occurs exactly once)
Every anchor must occur exactly once in the source."""
import argparse, os, sys

MAIN_DIR = os.path.realpath('/home/user/name-town')

# trunk showing on the uphill side (c, scaled .8-1.2 by a hash of the spot), clearance of the lowest branches over the ground under them (g),
# depth of the trunk's foot below the lowest ground round it (d), trunk radius over the foliage radius (tr)
VARIANTS = {1: dict(c='.035', g='.012', d='.02', tr='.22'),
            2: dict(c='.09', g='.012', d='.02', tr='.2')}

A_FIR = """      const conifer=(x,z,h,r,col,q,tip)=>{[x,z]=keep(x,z,r);if(relief(x,z,r)>.15)return;const y=surfY(x,z),ph=q()*6.28;
        if(h>.42){solid(col,[sub(ring(x,y,z,r,6,ph),1),sub(ring(x,up(x,z,r*.42,y+h*.42),z,r*.42,6,ph+.5))],null,x,z);solid(col,[ring(x,up(x,z,r*.78,y+h*.36),z,r*.78,6,ph+.5)],[x,y+h,z],x,z,tip)}
        else solid(col,[sub(ring(x,y,z,r,6,ph),1)],[x,y+h,z],x,z,tip)};"""
B_FIR = """      /* [mtntrunk] a fir stands upright on its own trunk, as on a real slope: its lowest branches (y) clear the highest ground under them (out to r) by MT.g and leave
         at least MT.c of trunk showing on the uphill side (scaled by a hash of the spot, not a draw from the cell's stream), so more of it shows downhill; the trunk's
         foot goes MT.d under the lowest ground round it, so it never stands on air; every tier is closed underneath (cap) */
      const MT={c:%(c)s,g:%(g)s,d:%(d)s,tr:%(tr)s},TRUNK=SEAS===3?'#5e4636':'#6b4a33',cap=(col,R,y,x,z)=>R.forEach((p,k)=>tri(col,p,R[(k+1)%%R.length],[x,y,z],[0,-1,0])),
        /* the highest ground under a ring of radius r: along its sides (sub) and at every lattice point of the ground within r (the ground is flat between them) */
        hiF=(x,z,r,ph)=>{let m=-1e9;sub(ring(x,0,z,r,6,ph),1).forEach(p=>{m=Math.max(m,p[1]+.001)});for(let u=Math.ceil((x-r+N/2)*RS);u<=(x+r+N/2)*RS;u++)for(let v=Math.ceil((z-r+N/2)*RS);v<=(z+r+N/2)*RS;v++)if(Math.hypot(u/RS-N/2-x,v/RS-N/2-z)<=r)m=Math.max(m,gH(u,v));return m};
      const conifer=(x,z,h,r,col,q,tip)=>{[x,z]=keep(x,z,r);if(relief(x,z,r)>.15)return;const ph=q()*6.28,rt=r*MT.tr,
          y=Math.max(hiG(x,z,rt)+MT.c*(.8+.4*h01(x*7.31,z*5.17)),hiF(x,z,r,ph)+MT.g),R0=ring(x,y,z,r,6,ph);
        solid(TRUNK,[ring(x,footY(x,z,rt*1.2)-MT.d,z,rt,5,ph),ring(x,y+h*.12,z,rt*.75,5,ph)],null,x,z);cap(col,R0,y,x,z);
        if(h>.42){const y2=up(x,z,r*.78,y+h*.36),R2=ring(x,y2,z,r*.78,6,ph+.5);solid(col,[R0,ring(x,up(x,z,r*.42,y+h*.42),z,r*.42,6,ph+.5)],null,x,z);solid(col,[R2],[x,y+h,z],x,z,tip);cap(col,R2,y2,x,z)}
        else solid(col,[R0],[x,y+h,z],x,z,tip)};"""


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--variant', type=int, choices=sorted(VARIANTS))
    ap.add_argument('--src', required=True)
    ap.add_argument('-o', dest='out')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    h = open(a.src, encoding='utf-8').read()
    n = h.count(A_FIR)
    if n != 1:
        sys.exit('anchor conifer: found %d times' % n)
    if a.check:
        print('ok: every anchor occurs exactly once')
        return
    if a.variant is None:
        sys.exit('--variant is required')
    if not a.out:
        sys.exit('-o OUT is required')
    out = os.path.realpath(a.out)
    if out == MAIN_DIR or out.startswith(MAIN_DIR + os.sep):
        sys.exit('refusing to write inside ' + MAIN_DIR)
    h = h.replace(A_FIR, B_FIR % VARIANTS[a.variant])
    open(out, 'w', encoding='utf-8').write(h)
    print('variant %d written to %s' % (a.variant, out))


if __name__ == '__main__':
    main()
