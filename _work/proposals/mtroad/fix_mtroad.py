#!/usr/bin/env python3
"""山あい: the retaining wall between a street and the mountain's slope is only as high as the slope it holds
(review: 小岳 6月 「小村」, 「地面より高くておかしい」: along the street at the mountain's foot a pale stone wall stood up out of the grass, a tall block at the island's edge and a lower strip beside it).
What it was: a retaining wall's top is the top of the block behind it (level x 0.3). The open mountain cells are not drawn as blocks but as one slope, and beside a street that
slope comes down to about 0.43 above the street, whatever the cell's level. So the wall of a level-3 cell stood 0.16 and that of a level-4 cell 0.46 clear of the grass, free on its back.
Now: beside a mountain cell the wall follows the slope's own edge (the drawn lattice, 4 pieces a cell): each piece is as high as the ground at its higher end, its coping 1 cm over that;
pieces within 1.5 cm of each other are one level run, so the top steps down with the slope and the coping runs on without a gap. The coping does not reach back over the slope
(3 mm only), so the grass never comes through it. Walls of ordinary blocks are untouched (the same boxes as before).
Only the drawing changes: no random draw is added, removed or moved, the layout is as it was.
usage: fix_mtroad.py --src IN -o OUT  |  --check --src IN
"""
import argparse, os, sys
MAIN = '/home/user/name-town'

A_LET = "mtnCell=null,mtnFlat=null,mtnSide=null,mtTop=0;"
B_LET = "mtnCell=null,mtnFlat=null,mtnSide=null,mtnRun=null,mtTop=0;"
A_RUN = "mtnCell=c=>{const q=rng(c.i*977+c.j*131+3*7919);"
B_RUN = ("/* [mtroad] the slope's edge along side (a,b) of cell c as level runs [from, to (along the side, -.5 to .5), the highest ground, the lowest]: lattice pieces within 1.5 cm of each other are one run */"
         "mtnRun=(c,a,b)=>{const h=k=>{const u=c.i*RS+(a?(a>0?RS:0):k),v=c.j*RS+(b?(b>0?RS:0):k);return c.tana?Math.max(gH(u,v),gT(u,v)):gH(u,v)},R=[];"
         "for(let k=0;k<RS;k++){const hi=Math.max(h(k),h(k+1)),lo=Math.min(h(k),h(k+1)),p=R[R.length-1];"
         "if(p&&Math.max(p[2],hi)-Math.min(p[3],lo)<=.015){p[1]=(k+1)/RS-.5;p[2]=Math.max(p[2],hi);p[3]=Math.min(p[3],lo)}else R.push([k/RS-.5,(k+1)/RS-.5,hi,lo])}return R};") + A_RUN
A_CI = "{const wi=.495,wo=.54,ce=b?.005:0,ci=.468,on="
B_CI = "{const MT=MSET.has(c),wi=.495,wo=.54,ce=b?.005:0,ci=MT?.497:.468,on="
A_BOX = "const co=copeOut(c,a,b,NB);RVT=1;box(a?wo-wi:wl,ty-tn+.025,a?wl:wo-wi,x0+a*((wi+wo)/2-NB)+(a?0:ws),tn-.035,z0+b*((wi+wo)/2-NB)+(a?ws:0),stone);{const Z="
B_BOX = ("const co=copeOut(c,a,b,NB);RVT=1;/* [mtroad] beside the mountain's slope (drawn as one surface, not as blocks) the wall is as high as the slope's own edge, run by run, each run's coping 1 cm over its ground; "
         "the runs meet end to end, and the stretch's two ends are set as any wall's */"
         "if(MT)mtnRun(c,a,b).forEach(([r0,r1,T],k,R)=>{const z=k===R.length-1,w0=r0-(k?0:e0),w1=r1+(z?e1:0),c0=r0-(k?0:f0),c1=r1+(z?f1:0);"
         "box(a?wo-wi:w1-w0,T-tn+.025,a?w1-w0:wo-wi,x0+a*(wi+wo)/2+(a?0:(w0+w1)/2),tn-.035,z0+b*(wi+wo)/2+(a?(w0+w1)/2:0),stone);"
         "box(a?co-ci:c1-c0,.04+2*ce,a?c1-c0:co-ci,x0+a*(ci+co)/2+(a?0:(c0+c1)/2),T-.03-ce,z0+b*(ci+co)/2+(a?(c0+c1)/2:0),cope)});"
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
