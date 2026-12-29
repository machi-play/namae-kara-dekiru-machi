#!/usr/bin/env python3
"""[paddyblock] 田んぼをブロックごとに：「田んぼだけどブロックごとに固めてほしい。○×○のブロックになるように見たいな（今は木で遮られているので）」(review 245_paddy_blocks.png).

Why: in a town with the 'fields' fx each open plot two or more cells from a road is drawn in turn (layout, lot filling): a tree first (about one plot in two),
else a paddy (65%), else lawn. So the paddies come out one by one, scattered between tree plots and lawn, and the later tree passes (lone-tree filler,
one-tree-per-lot thinning) add more trees between them. Nothing ever groups them, so they never read as fields.

The fix runs at the very end of the layout, after every random draw (no draw is added or moved, so houses, roads, landmarks and the rest stay as they are).
It takes the town's paddies on open land (never the mountain of a 山あい town nor a plot touching it), counts them (n), and lays out the same
number again (to within a few) as whole rectangular blocks on the free flat land (levels 1-2): plots that are lawn or paddy with nothing but trees on them, two or
more cells from any road, bridge or landmark, not beside a house (its lawn stays its way in), never a flower plot, a grove, water, the railway, a flight, a forecourt or a cleared plot. All cells of a
block are on one level, and no block cuts off a piece of open ground from the streets on its level (every door keeps its
way to a street). Inside a block the paddies meet with the half-width levee the app already draws between two paddies, so a block shows as one
field cut by narrow 畦. Paddies left outside the blocks go back to lawn (if no block fits at all,
the town keeps its paddies as they were); trees inside a block (or in the one-plot gap between two blocks) leave it.
  --variant 1  いちばん大きな長方形: the largest rectangles (2x2 up to 5x5) that fit, nearest the old paddies; blocks one plot apart (touching only when no
               room is left otherwise); each tree from
               inside a block moves to a free lot beside the block (one tree per lot, never two lots side by side, standing back from the block), else it goes
  --variant 2  決まった形＋角の木: blocks only 3x3 / 2x3 / 3x2 (2x2 for the last few), one plot apart (as in 1); the trees from inside go; each block gets one tree
               on a free plot at one outer corner, the biggest block a small 鎮守の杜 (a cedar pair)
  --variant 3  2x2 の小区画: only 2x2 blocks, one plot apart, set on one lattice (every third plot) so the lawn between them runs straight like
               farm lanes; trees from inside move beside a block as in 1
  --variant 0  the app unchanged

  python3 fix_paddyblock.py --variant N --src FILE -o OUT    write the patched app (never into /home/user/name-town/)
  python3 fix_paddyblock.py --check --src FILE               only verify that every anchor is found exactly once; writes nothing
Every replacement is exact-once and keeps the line count. Stacks on mtfoot v1 + paddy v1 (apply those first); works on the app alone too.
"""
import argparse, os, sys

VARIANTS = [0, 1, 2, 3]
A_RET = "return {N,C,all,maxE:Math.max(...all.map(c=>c.e)),ring,apex,pond,fall,lms,wf};"
JS = ("/* [paddyblock] the town's flat-land paddies, scattered one by one between tree plots, are laid out again as whole N×M blocks on free flat land (as many cells, to within a few). "
      "No random draw: everything else stays. PB 1 the largest rectangles, trees moved beside the block; 2 fixed 3×3/2×3 blocks, a tree (the biggest block a cedar pair) at one outer corner; "
      "3 2×2 blocks on a lattice, lawn lanes between, trees moved beside the block */"
      "{const PB=%s;if(PB){const D4=[[1,0],[-1,0],[0,1],[0,-1]],D8=[...D4,[1,1],[1,-1],[-1,1],[-1,-1]],at=(i,j)=>C[i]?.[j],"
      "hill=c=>T.ter==='山あい'&&(c.e>=3||D4.some(([a,b])=>{const n=at(c.i+a,c.j+b);return n&&n.e>=3&&!isW(n)&&n.t!=='road'})),"
      "free=c=>!c.clear&&!c.flw&&!c.fld&&!c.grv&&!c.bsn&&!c.wet&&!c.pond&&!c.rail&&!c.sandFore&&!c.fore&&!c.fst&&!c.fallc&&!c.tana,"
      "ok=c=>c.e<=2/* blocks on the low flat land, levels 1-2 */&&!hill(c)&&free(c)&&!D4.some(([a,b])=>at(c.i+a,c.j+b)?.o?.k==='b')/* a house keeps lawn round it: its way in */&&(c.t==='field'&&!c.o||c.t==='grass'&&(!c.o||c.o.k==='t'))&&!D8.some(([a,b])=>{const n=at(c.i+a,c.j+b);return n&&(n.t==='road'||n.t==='bridge'||n.o?.k==='lm')}),"
      "P0=all.filter(c=>c.t==='field'&&!hill(c)&&!c.tana),P0s=new Set(P0),n=P0.length,/* the open ground people walk on (paddies that are moved count as lawn): a block never cuts off a piece of it from the streets on its level, so every door keeps its way */wk=c=>!isW(c)&&c.o?.k!=='lm'&&!c.bsn&&!c.wet&&(c.t!=='field'||P0s.has(c)),comp=X=>{const sn=new Set();let k=0;all.forEach(c=>{if(sn.has(c)||X.has(c)||!wk(c))return;let rd=0;const q=[c];sn.add(c);while(q.length){const u=q.pop();if(u.t==='road'||u.t==='bridge')rd=1;D4.forEach(([a,b])=>{const v=at(u.i+a,u.j+b);if(v&&!sn.has(v)&&!X.has(v)&&wk(v)&&v.e===u.e){sn.add(v);q.push(v)}})}if(!rd)k++});return k};"
      "if(n>=2){const SZ=PB===2?[[3,3],[2,3],[3,2],[2,2]]:PB===3?[[2,2]]:[],mx=5,U=new Set(),BL=[],ci=P0.reduce((s,c)=>s+c.i,0)/n,cj=P0.reduce((s,c)=>s+c.j,0)/n;"
      "let rem=n;while(rem>=3||!BL.length&&rem>=2){const cap=Math.max(4,rem+1),srch=g=>{const L=[];"
      "all.forEach(c0=>{if(!ok(c0)||U.has(c0))return;const sh=SZ.filter(([w,h])=>w*h<=cap);if(!SZ.length)for(let w=2;w<=mx;w++)for(let h=2;h<=mx;h++)if(w*h<=cap)sh.push([w,h]);"
      "sh.forEach(([w,h])=>{let ov=0,tr=0;for(let a=0;a<w;a++)for(let b=0;b<h;b++){const c=at(c0.i+a,c0.j+b);if(!c||c.e!==c0.e||!ok(c)||U.has(c)||g&&D8.some(([p,q])=>U.has(at(c.i+p,c.j+q))))return;if(c.t==='field')ov++;if(c.o)tr++}"
      "const sc=w*h*4+(PB===2?(w*h===9?8:w*h===4&&rem>=6?-30:0):0)+ov*3-tr*1.5+(PB===3&&BL.length&&(c0.i-BL[0].c0.i)%%3===0&&(c0.j-BL[0].c0.j)%%3===0?6:0)-Math.hypot(c0.i+w/2-.5-ci,c0.j+h/2-.5-cj)*.3;L.push([sc,c0,w,h])})});return L.sort((p,q)=>q[0]-p[0]).slice(0,120)};"
      "/* blocks stand one plot apart; where no room is left that way (1, 2) the next block may touch the others */const k0=comp(U);let pk=null;for(const g of PB!==3?[1,0]:[1]){for(const [,c0,w,h] of srch(g)){const B=[];for(let a=0;a<w;a++)for(let b=0;b<h;b++)B.push(at(c0.i+a,c0.j+b));if(comp(new Set([...U,...B]))<=k0){pk={c0,w,h,B};break}}if(pk)break}if(!pk)break;pk.B.forEach(c=>U.add(c));BL.push(pk);rem-=pk.w*pk.h}"
      "/* no block fits at all: the town keeps its paddies as they were */if(BL.length){const mv=[],sw=c=>U.has(at(c.i+1,c.j))&&U.has(at(c.i-1,c.j))||U.has(at(c.i,c.j+1))&&U.has(at(c.i,c.j-1));all.forEach(c=>{if(U.has(c)){if(c.o){mv.push(...c.o.tr);delete c.o}c.t='field'}else{if(P0s.has(c))c.t='grass';/* nor a tree in a gap between two blocks */if(c.o?.k==='t'&&sw(c)){mv.push(...c.o.tr);delete c.o}}});"
      "const tf=c=>!!c&&!U.has(c)&&!sw(c)&&c.t==='grass'&&free(c)&&!c.o&&!D8.some(([a,b])=>at(c.i+a,c.j+b)?.o?.k==='t'),"
      "put=(c,tr,a,b)=>{c.o={k:'t',tr:tr.map(t=>({...t,u:Math.min(.85,Math.max(.15,t.u-a*.12)),v:Math.min(.85,Math.max(.15,t.v-b*.12))}))}};"
      "if(PB===2){[...BL].sort((p,q)=>q.w*q.h-p.w*p.h||p.c0.i-q.c0.i||p.c0.j-q.c0.j).forEach((bk,k)=>{const {c0,w,h}=bk,"
      "cs=[[-1,-1,1,1],[w,-1,-1,1],[-1,h,1,-1],[w,h,-1,-1]].map(([a,b,da,db])=>[at(c0.i+a,c0.j+b),da,db]).filter(([c])=>tf(c)||c&&!U.has(c)&&c.o?.k==='t');"
      "cs.sort((p,q)=>(q[0].o?1:0)-(p[0].o?1:0)||D4.filter(([a,b])=>at(q[0].i+a,q[0].j+b)?.t==='road').length-D4.filter(([a,b])=>at(p[0].i+a,p[0].j+b)?.t==='road').length);"
      "const g=cs[0];if(!g||g[0].o)return;const [c,da,db]=g,L=LEAF[T.season],col=L[(c.i+c.j)%%L.length];"
      "put(c,k===0?[{u:.4,v:.4,s:.95,con:true,col},{u:.6,v:.62,s:.85,con:true,col}]:[{u:.5,v:.5,s:.95,con:false,col}],-da*.6,-db*.6)})}"
      "else mv.forEach(t=>{const cs=[];BL.forEach(({B})=>B.forEach(b=>D4.forEach(([a,q])=>{const c=at(b.i+a,b.j+q);if(tf(c)&&!cs.some(e=>e[0]===c))cs.push([c,a,q])})));"
      "if(!cs.length)return;cs.sort((p,q)=>D4.filter(([a,b])=>at(q[0].i+a,q[0].j+b)?.t==='road').length-D4.filter(([a,b])=>at(p[0].i+a,p[0].j+b)?.t==='road').length||p[0].i-q[0].i||p[0].j-q[0].j);"
      "const [c,a,b]=cs[0];put(c,[{...t,u:.5,v:.5}],-a,-b)})}}}}")


def edits(variant, page=False, pv=None):
    """(anchor, replacement) pairs. page=True: the variant is chosen at load (pv: a JS expression giving PB)."""
    if not page and variant == 0:
        return []
    v = pv if page else str(variant)
    return [(A_RET, (JS % v) + A_RET)]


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
    if os.path.realpath(a.o).startswith('/home/user/name-town/'):
        sys.exit('never write the main app')
    for o, n in edits(a.variant):
        s = s.replace(o, n)
    assert s.count('\n') == n0
    open(a.o, 'w', encoding='utf-8').write(s)
    print('wrote', a.o, 'variant', a.variant)


if __name__ == '__main__':
    main()
