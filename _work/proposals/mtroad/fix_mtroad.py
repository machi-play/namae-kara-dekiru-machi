#!/usr/bin/env python3
"""山あい: the retaining wall between a street and the mountain's slope is only as high as the slope it holds
(review: 小岳 6月 「小村」, 「地面より高くておかしい」: along the street at the mountain's foot a pale stone wall stood up out of the grass, a tall block at the island's edge and a lower strip beside it).
What it was: a retaining wall's top is the top of the block behind it (level x 0.3). The open mountain cells are not drawn as blocks but as one slope, and beside a street that
slope comes down to about 0.43 above the street, whatever the cell's level. So the wall of a level-3 cell stood 0.16 and that of a level-4 cell 0.46 clear of the grass, free on its back.
Now: beside a mountain cell the wall follows the slope's own edge, the drawn lattice (4 pieces a cell): each piece's top slopes from the ground's height at one end to that at the
other, the wall 1 cm under the ground's line and the coping 1 cm over it, so the coping runs on as one line along the foot of the slope, level where the ground is level and
sloping where it slopes. The coping does not reach back over the slope (3 mm only), so the grass never comes through it. Walls of ordinary blocks are untouched (the same boxes as before).
Only the drawing changes: no random draw is added, removed or moved, the layout is as it was.
usage: fix_mtroad.py --src IN -o OUT  |  --check --src IN
"""
import argparse, os, sys
MAIN = '/home/user/name-town'

A_LET = "mtnCell=null,mtnFlat=null,mtnSide=null,mtTop=0;"
B_LET = "mtnCell=null,mtnFlat=null,mtnSide=null,mtnEdge=null,mtTop=0;"
A_RUN = "mtnCell=c=>{const q=rng(c.i*977+c.j*131+3*7919);"
B_RUN = ("/* [mtroad] the heights of the slope's edge along side (a,b) of cell c, at its lattice points (as drawn) */"
         "mtnEdge=(c,a,b)=>Array.from({length:RS+1},(_,k)=>{const u=c.i*RS+(a?(a>0?RS:0):k),v=c.j*RS+(b?(b>0?RS:0):k);return c.tana?Math.max(gH(u,v),gT(u,v)):gH(u,v)});") + A_RUN
A_CI = "{const wi=.495,wo=.54,ce=b?.005:0,ci=.468,on="
B_CI = "{const MT=MSET.has(c),wi=.495,wo=.54,ce=b?.005:0,ci=MT?.497:.468,on="
A_BOX = "const co=copeOut(c,a,b,NB);RVT=1;box(a?wo-wi:wl,ty-tn+.025,a?wl:wo-wi,x0+a*((wi+wo)/2-NB)+(a?0:ws),tn-.035,z0+b*((wi+wo)/2-NB)+(a?ws:0),stone);{const Z="
B_BOX = ("const co=copeOut(c,a,b,NB);RVT=1;/* [mtroad] beside the mountain's slope (drawn as one surface, not as blocks) the wall is as high as the slope's own edge: a piece for each piece of that edge, "
         "its top sloping with the ground (the wall 1 cm under the ground's line, the coping 1 cm over it); the pieces meet end to end, and the stretch's two ends are set as any wall's. "
         "SL: a slab from u0 to u1 along the wall and w0 to w1 out from the cell's middle, its underside at p0 and its top at t0 at the first end, p1 and t1 at the other */"
         "if(MT){const H=mtnEdge(c,a,b),n=H.length-1,SL=(u0,u1,w0,w1,p0,p1,t0,t1,col)=>{const g=new THREE.BoxGeometry(a?w1-w0:u1-u0,1,a?u1-u0:w1-w0),p=g.attributes.position;"
         "for(let i=0;i<p.count;i++){const f=(a?p.getZ(i):p.getX(i))>0;p.setY(i,p.getY(i)>0?(f?t1:t0):(f?p1:p0))}g.computeVertexNormals();"
         "put(TR(g,x0+a*(w0+w1)/2+(a?0:(u0+u1)/2),0,z0+b*(w0+w1)/2+(a?(u0+u1)/2:0)),col)};"
         "for(let k=0;k<n;k++){const u0=k/n-.5,u1=(k+1)/n-.5,z=k===n-1;SL(u0-(k?0:e0),u1+(z?e1:0),wi,wo,tn-.035,tn-.035,H[k]-.01,H[k+1]-.01,stone);"
         "SL(u0-(k?0:f0),u1+(z?f1:0),ci,co,H[k]-.03-ce,H[k+1]-.03-ce,H[k]+.01+ce,H[k+1]+.01+ce,cope)}}"
         "else{box(a?wo-wi:wl,ty-tn+.025,a?wl:wo-wi,x0+a*((wi+wo)/2-NB)+(a?0:ws),tn-.035,z0+b*((wi+wo)/2-NB)+(a?ws:0),stone);{const Z=")
A_END = "ty-.03-ce,z0+b*((ci+co)/2-NB)+(a?(u0+u1)/2:0),cope))};RVT=0}"
B_END = "ty-.03-ce,z0+b*((ci+co)/2-NB)+(a?(u0+u1)/2:0),cope))}}RVT=0}"
PAIRS = [(A_LET, B_LET), (A_RUN, B_RUN), (A_CI, B_CI), (A_BOX, B_BOX), (A_END, B_END)]

def patch(t):
    if '[mtroad]' in t:
        sys.exit('already applied')
    for a, b in PAIRS:
        n = t.count(a)
        if n != 1:
            sys.exit(f'anchor x{n}: {a[:90]}')
        t = t.replace(a, b)
    return t

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    t = patch(open(a.src, encoding='utf8').read())
    if a.check:
        print('ok: %d anchors, each exactly once' % len(PAIRS)); return
    if not a.o:
        sys.exit('-o OUT needed')
    if os.path.realpath(a.o).startswith(MAIN + os.sep):
        sys.exit('refusing to write under ' + MAIN)
    open(a.o, 'w', encoding='utf8').write(t); print('wrote', a.o)

if __name__ == '__main__':
    main()
