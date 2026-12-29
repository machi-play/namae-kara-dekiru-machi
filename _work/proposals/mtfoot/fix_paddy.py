#!/usr/bin/env python3
"""[paddy] 山あい × 田んぼ (fx 'fields'): 「山が何なのかよく分からなくなってる」「山は田んぼによってはばまれていた」(review 238_mountain_unclear.png).

Why: in a town with the 'fields' fx every open plot two or more cells from a road has a 65% chance to become a paddy (layout, lot filling), on any level.
In a 山あい town that includes the mountain's own cells (level 3 and up). A paddy is never part of the mountain's curved height field (only open grass
is), so each one stays a square block at its cell's level with brown soil sides: 9-15 of the ~25-33 mountain cells become a stepped pyramid of paddies
and the slope only shows near the summit. Every 山あい town that has the 'fields' fx is affected (196 of 196 sampled names); none is in the 160-town gate set.
Flower fields (花畑, c.fld / c.flw) are not touched.

The fix runs after the layout's random draws (no draw changes, so houses, trees, landmarks and every other town stay as they are):
  --variant 1  ふもとの段だけ田んぼ: paddies stay on levels 1-2; on the mountain (level 3+) the plot goes back to open slope (forest, larch, scree as above)
  --variant 2  等高線の棚田: the paddies on the mountain's two lowest steps (levels 3-4) stay but become part of the curved slope, cut into flat terraces
               that follow its contours (water/green/gold/snow by season, grass risers), with no trees on them; higher ones go back to open slope
  --variant 3  田んぼを平地へ（数はそのまま）: each mountain paddy moves to an open lawn plot at level 1 (next to other paddies first, never beside a house,
               a road or the railway, never a flower plot), and the mountain plot goes back to open slope
  --variant 0  the app unchanged

  python3 fix_paddy.py --variant N --src FILE -o OUT    write the patched app (never into /home/user/name-town/; on main 33ce: after fix_mtfoot.py)
  python3 fix_paddy.py --check --src FILE                 only verify that every anchor is found exactly once; writes nothing
Every replacement is exact-once and keeps the line count.
"""
import argparse, os, sys

VARIANTS = [0, 1, 2, 3]

A_RET = "  return {N,C,all,maxE:Math.max(...all.map(c=>c.e)),ring,apex,pond,fall,lms,wf};"
N_RET = ("  /* [paddy] a 山あい town's paddies on the mountain itself (level 3 and up) cut the slope into a stepped pyramid of square blocks: PV 1 gives the plot back to the slope, "
         "2 keeps it on the two lowest mountain steps as 棚田 drawn into the slope (c.tana) and gives the higher ones back to the slope, 3 moves it to open lawn at level 1. "
         "A paddy below the mountain that touches it would sit in a pit cut into the slope: it moves to open lawn at level 1 too (no random draw, so nothing else in the town moves) */"
         "if(PV&&T.ter==='山あい'){const D4=[[1,0],[-1,0],[0,1],[0,-1]],tm=c=>D4.some(([a,b])=>{const n=C[c.i+a]?.[c.j+b];return n&&n.e>=3&&!isW(n)&&n.t!=='road'}),"
         "up=all.filter(c=>c.t==='field'&&c.e>=3),ft=all.filter(c=>c.t==='field'&&c.e<3&&tm(c));if(PV===2)up.forEach(c=>{if(c.e<=4)c.tana=1;else c.t='grass'});else up.forEach(c=>{c.t='grass'});ft.forEach(c=>{c.t='grass'});"
         "const D8=[[1,0],[-1,0],[0,1],[0,-1],[1,1],[1,-1],[-1,1],[-1,-1]],nb=c=>D8.map(([a,b])=>C[c.i+a]?.[c.j+b]).filter(Boolean),"
         "ok=c=>c.t==='grass'&&c.e===1&&!c.o&&!c.clear&&!c.flw&&!c.fld&&!c.fore&&!c.fst&&!c.rail&&!c.sandFore&&!tm(c)&&!nb(c).some(q=>q.o?.k==='b'||q.o?.k==='lm'||q.t==='road'||q.t==='bridge'||q.rail||isW(q));"
         "for(let k=0,mv=ft.length+(PV===3?up.length:0);k<mv;k++){const cand=all.filter(ok);if(!cand.length)break;const sc=c=>nb(c).filter(q=>q.t==='field').length*10-Math.hypot(c.i+c.j-N*.9,0)*.1;"
         "cand.sort((p,q)=>sc(q)-sc(p)||p.i-q.i||p.j-q.j);cand[0].t='field'}}"
         "\n").rstrip("\n") + A_RET[1:]
# rebased on main 33ce02a8 (12/11): since merge 7 ('ground') the open mountain cells are chosen by open(c,ls,st) (also for the ground without the added flights)
A_SET = "const open=(c,ls,st)=>c.t==='grass'&&!c.wet"
N_SET = "const open=(c,ls,st)=>(c.t==='grass'||c.tana)&&!c.wet"
A_P = "P=(du,dv)=>[(u+du)/RS-N/2,gH(u+du,v+dv),(v+dv)/RS-N/2];"
N_P = ("P=(du,dv)=>[(u+du)/RS-N/2,c.tana?gT(u+du,v+dv):gH(u+du,v+dv),(v+dv)/RS-N/2];")
A_COL = "[fc,fc,fc],A,B,Cc,[0,1,0])})}"
N_COL = "c.tana?tanaC(_n):[fc,fc,fc],A,B,Cc,[0,1,0])})}"
A_FUJI = "fuji(c,q);flushCell()}}"
N_FUJI = ("/* [paddy] 棚田: inside them the slope is cut into flat terraces along its contours (TQ apart); a point on the edge with open slope keeps the slope's height, "
          "so the terraces sit in the mountain rather than on it. The flats are the paddy (water, green, gold or snow by season), the risers grass; no trees grow on them */"
          "if(!c.tana)fuji(c,q);flushCell()}}")
# gT and tanaC are defined beside mtnCell (same line as its start)
A_MC = "mtnCell=c=>{const q=rng(c.i*977+c.j*131+3*7919);"
N_MC = ("const TQ=.22,gT=(u,v)=>{const y=gH(u,v),ci=u/RS,cj=v/RS;let all=true;[Math.ceil(ci-1e-6)-1,Math.floor(ci+1e-6)].forEach(i=>[Math.ceil(cj-1e-6)-1,Math.floor(cj+1e-6)].forEach(j=>{const m=C[i]?.[j];if(!m||!m.tana)all=false}));"
        "return all?Math.floor(y/TQ+.5)*TQ:y},tanaC=n=>{const fl=n.y>.985,k=fl?['#9cc9ad','#79bd57','#e3bf55','#f3f5f6'][SEAS]:['#86c45a','#6fb34c','#b4ae5a','#eef1f1'][SEAS];return [k,k,k]};") + A_MC
# PV: the variant, read where the layout is built
A_LAY = "function layout(T){"
N_LAY = "function layout(T){const PV=%s;"

def edits(variant, page=False, pv=None):
    """(anchor, replacement) pairs. page=True: the variant is chosen at load (pv: a JS expression giving PV)."""
    if not page and variant == 0:
        return []
    v = pv if page else str(variant)
    return [(A_LAY, N_LAY % v), (A_RET, N_RET), (A_SET, N_SET), (A_P, N_P), (A_COL, N_COL), (A_FUJI, N_FUJI), (A_MC, N_MC)]


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--variant', type=int, default=1, choices=VARIANTS)
    p.add_argument('--src', required=True)
    p.add_argument('-o')
    a = p.parse_args()
    s = open(a.src, encoding='utf-8').read()
    n0 = s.count('\n')
    bad = 0
    for o, n in edits(1):
        c = s.count(o)
        print(f'{c}x {o[:70]!r}')
        bad |= c != 1
    if bad:
        sys.exit('anchor mismatch')
    if a.check:
        print('check ok')
        return
    if not a.o:
        sys.exit('give -o OUT')
    if os.path.abspath(a.o).startswith('/home/user/name-town/') or os.path.realpath(a.o).startswith('/home/user/name-town/'):
        sys.exit('never write the main app')
    for o, n in edits(a.variant):
        s = s.replace(o, n)
    assert s.count('\n') == n0
    open(a.o, 'w', encoding='utf-8').write(s)
    print('wrote', a.o, 'variant', a.variant)


if __name__ == '__main__':
    main()
