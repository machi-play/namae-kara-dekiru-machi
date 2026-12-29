#!/usr/bin/env python3
"""[mtforest] 山あいの山の木：「山の木どうしがかぶらないように」(review 255_mountain_trees_overlap.png, 12/11).

What it was: the forest on the mountain of a 山あい town (fuji(): firs, broadleaf crowns and カラマツ on the open mountain ground MSET, a few rocks at the
gravel's edge) is drawn cell by cell, 8 tries per cell at uniformly random points in the cell's middle (.16-.84). Nothing keeps two of them apart, in the
same cell or across a cell edge: a fir (foot radius .13) and a broadleaf crown (radius up to .21) need .34 between them, but random points in a cell
are on average about .3 apart, so most trees stand in another's crown and clumps of 2-4 merge into one mass.

The fix: every mountain tree (and rock) keeps its whole outline clear of every one placed before it (the cells in the app's own order): R + R' - TCH apart,
R being the tree's widest ring (a fir's foot ring r, a broadleaf crown's widest ring with its jitter r*1.125, a rock's r*1.175), TCH the touch allowed at the
rims. A tree that would stand in another moves to the nearest free spot (rings round its own spot, out to .45) that is on the same open mountain ground,
R + .06 clear of anything else (a retaining wall, a kept block, a road, the tunnel's cutting, the town: the same rule as the trees part of later_detail),
on its own belt of the slope (forest, larch, rocks) and as level under it as the app asks of a tree there. Only a tree with no such spot is left out.
Its draws from the cell's random stream are still made, so every other tree keeps its size, colour and shape, and the layout is not touched.

  --variant 1  間をあけて置く（重なる木は近くの空いた所へ動かし、場所がなければ省く）
  --variant 2  間をあけて、混んだ所は小さな木に（動かせない木は 4/5 の大きさまで縮めて入れ、それでも入らなければ省く：森の密度を保つ）
  --variant 0  the app unchanged

Applies to the app alone (main, md5 9df812605f0fcf732dd3f3bdc3ee15b7), with or without later_detail's part 'trees', and on top of fix_mtfoot.py --variant 1
+ fix_paddy.py --variant 1 (the one anchor is in the forest's own function, which none of them changes). Apply fix_tunneltop.py first if it goes in too
(then a moved tree also keeps out of the clearing in front of a portal).

  python3 fix_mtforest.py --variant N --src FILE -o OUT    write the patched app (never into /home/user/name-town/)
  python3 fix_mtforest.py --check --src FILE               only verify that the anchor is found exactly once; writes nothing
Every replacement is exact-once and keeps the line count.
"""
import argparse, os, sys

VARIANTS = [0, 1, 2]
# TCH: the touch allowed at two rims; SH: the smallest size a tree may shrink to so it fits (1: never)
P = {1: {'TCH': .02, 'SH': 1}, 2: {'TCH': .02, 'SH': .8}}

A_FUJI = "const fuji=(c,q)=>{VCM=true;const W=SEAS===3;"

JS = ("/* [mtforest] no two mountain trees stand in each other: each fir, broadleaf crown and rock keeps its widest ring (R) clear of every one placed before it (R + R' - TCH apart) "
      "and stays on the open mountain ground, R + .06 clear of anything else; one that would stand in another moves to the nearest free spot on its own belt of the slope "
      "(rings round it out to .45)%s, else it is left out. Its draws from the cell's random stream are made all the same, so every other tree keeps its size, colour and shape */"
      "const SPC=%s,SPOT=new Map(),beltAt=(x,z)=>{const h=fjH(%s(x,z));return h<FZ.forest?0:h<FZ.larch?1:h<FZ.larch+.08?2:3},"
      "roomAt=(x,z,R)=>{const ci=x+N/2,cj=z+N/2,i=Math.floor(ci),j=Math.floor(cj);if(!MSET.has(C[i]?.[j]))return false;"
      "for(let a=-1;a<=1;a++)for(let b=-1;b<=1;b++){const n=C[i+a]?.[j+b];if((a||b)&&!(n&&MSET.has(n))&&dRect(ci,cj,{i:i+a,j:j+b})<R+.06)return false;"
      "for(const [u,v,r] of SPOT.get((i+a)*512+j+b)||[])if(Math.hypot(u-x,v-z)<R+r-SPC.TCH)return false}%sreturn true},"
      "/* f the emitter, ri where its radius r is among its arguments after x and z, Rf its widest ring over r, rf and lim the relief it asks for (radius over r, at most), kp whether it first moves the tree in from the edge of the open ground */"
      "spaced=(f,ri,Rf,rf,lim,kp)=>(x,z,...a)=>{const r0=a[ri],[ex,ez]=%s;if(relief(ex,ez,r0*rf)>lim)return f(x,z,...a);/* the app leaves it out there (where it tests the ground), as before */"
      "const b0=beltAt(x,z);let p=null;"
      "for(let s=1;s>=SPC.SH-1e-6&&!p;s-=.1){const R=r0*s*Rf,ok=(u,v)=>roomAt(u,v,R)&&relief(u,v,r0*s*rf)<=lim&&beltAt(u,v)===b0;"
      "if(ok(x,z)){p=[x,z,s];break}for(let d=1;d<=15&&!p;d++)for(let k=0;k<12;k++){const t=(k+(d&1)*.5)*Math.PI/6,u=x+Math.cos(t)*d*.03,v=z+Math.sin(t)*d*.03;if(ok(u,v)){p=[u,v,s];break}}}"
      "if(!p){const n=VP.length,m=VC.length;f(x,z,...a);VP.length=n;VC.length=m;return}"
      "const [u,v,s]=p,k=Math.floor(u+N/2)*512+Math.floor(v+N/2);if(!SPOT.has(k))SPOT.set(k,[]);SPOT.get(k).push([u,v,r0*s*Rf]);"
      "if(s<1){a[ri]*=s;if(ri)a[0]*=s}f(u,v,...a)},"
      "SCON=spaced(conifer,1,1,1,.15,1),SCRN=spaced(crown,1,1.125,.7,.15,1),SRCK=spaced(rock,0,1.175,1,.22,0),")
A_IN = "const fuji=(c,q)=>{VCM=true;const W=SEAS===3,conifer=SCON,crown=SCRN,rock=SRCK;"


def mfjs(v):
    return '{TCH:%g,SH:%g}' % (P[v]['TCH'], P[v]['SH'])


def edits(src, variant, page=False):
    """(anchor, replacement) pairs. page=True: every variant in one file, chosen at load by window.__DEV (0 = the app as it is)."""
    if not page and variant == 0:
        return []
    gnd = 'surfB' if 'surfB=surfOn(gB)' in src else 'surfY'  # the ground the forest is chosen on (main: without the added flights' cuts)
    tun = "if(TOPC.size&&tNoTree(x,z))return false;" if 'tNoTree=' in src else ''  # fix_tunneltop: the clearing before a portal
    kp = 'kp?keep(x,z,r0*Rf):[x,z]' if 'const keep=(x,z,R)=>' in src else '[x,z]'  # later_detail's trees part: a fir or crown is first moved in from the edge, and its ground tested there
    shrink = ' (variant 2: or, where there is none, the same tree a little smaller)'
    if page:
        mf = '[null,%s][window.__DEV|0]' % ','.join(mfjs(v) for v in (1, 2))
        return [(A_FUJI, JS % (shrink, mf, gnd, tun, kp) + "CON0=conifer,CRN0=crown,RCK0=rock,"
                 "fuji=(c,q)=>{VCM=true;const W=SEAS===3,conifer=SPC?SCON:CON0,crown=SPC?SCRN:CRN0,rock=SPC?SRCK:RCK0;")]
    js = JS % (shrink if P[variant]['SH'] < 1 else '', mfjs(variant), gnd, tun, kp)
    return [(A_FUJI, js + A_IN[len('const '):])]


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--variant', type=int, default=1, choices=VARIANTS)
    p.add_argument('--src', required=True)
    p.add_argument('-o')
    a = p.parse_args()
    s = open(a.src, encoding='utf-8').read()
    n0 = s.count('\n')
    c = s.count(A_FUJI)
    print(f'{c}x {A_FUJI!r}')
    if c != 1:
        sys.exit('anchor mismatch')
    print('ground:', 'surfB (main)' if 'surfB=surfOn(gB)' in s else 'surfY (fix_mtfoot base)', '| tunneltop:', 'yes' if 'tNoTree=' in s else 'no',
          '| trees part:', 'yes' if 'const keep=(x,z,R)=>' in s else 'no')
    if a.check:
        print('check ok')
        return
    if not a.o:
        sys.exit('give -o OUT')
    if os.path.abspath(a.o).startswith('/home/user/name-town/'):
        sys.exit('never write the main app')
    for o, n in edits(s, a.variant):
        s = s.replace(o, n)
    assert s.count('\n') == n0
    open(a.o, 'w', encoding='utf-8').write(s)
    print('wrote', a.o, 'variant', a.variant)


if __name__ == '__main__':
    main()
