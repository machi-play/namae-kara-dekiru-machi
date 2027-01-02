#!/usr/bin/env python3
"""花畑の形.
--variant 1 (later_list 307): a field never reaches into the narrow lawn right beside a building.
Plots touching a house, a block of flats or a landmark on a side are left as lawn; then narrow arms (plots with fewer than two field plots beside them) are trimmed
while the field keeps at least four plots, and only the largest connected piece stays: one compact planted area with a strip of lawn round the buildings.
Where nothing is left after the first step, the field stays as it was.
--variant 2 (later_list 412): being beside a building does not matter; the field is a rectangle, touches no street (no field plot has a road or a bridge on a side or a corner),
and lies before no door: a house or block of flats with no street at its own level opens onto the lawn round it (at its level or up to two steps below), so that lawn and the walk from it to the nearest street at that level stay clear
(one with such a street has its door on the street). Of the rectangles of such plots on one level or across one step (never on a 山あい town's mountain), of at most the field's own size
(four at least), the field takes the one inside its old place, at least two plots wide and four plots big, with the most plots, the widest, (in a 丘の上 town) fewest plots on the hill and nearest
its old first plot; where its old place holds none, the best such rectangle elsewhere; where there is none of four plots, the largest smaller one (its old place first). Where no plot qualifies, the field stays as it was.
Works on its own and with the flower scripts, in any order (fix_*.py of this folder).
usage: fix_fieldtrim.py --check | --variant 1|2 [--src IN] -o OUT   (never writes the main file)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gardencore as G
A = "      G.sort((u,v)=>u.i-v.i||u.j-v.j).forEach(c=>{if(!c.flw){"
B = ("      /* [fieldtrim] no field plot beside a building or a landmark; then no narrow arms (a plot with fewer than two field plots beside it goes while four or more are left), and only the largest connected piece */"
     "{const D4=[[1,0],[-1,0],[0,1],[0,-1]],nb=c=>D4.map(([a,b])=>C[c.i+a]?.[c.j+b]),H=G.filter(c=>!nb(c).some(n=>n?.o&&n.o.k!=='t'));"
     "let K=H;for(;;){const S=new Set(K),K2=K.filter(c=>nb(c).filter(n=>S.has(n)).length>=2);if(K2.length===K.length||K2.length<4)break;K=K2}"
     "const S=new Set(K),seen=new Set();let big=[];K.forEach(c0=>{if(seen.has(c0))return;const P=[c0];seen.add(c0);for(let k=0;k<P.length;k++)nb(P[k]).forEach(n=>{if(S.has(n)&&!seen.has(n)){seen.add(n);P.push(n)}});if(P.length>big.length)big=P});"
     "if(big.length){G=big;if(!G.includes(best))best=G[0]}}\n" + A)
B2 = ("      /* [fieldrect] the field is a rectangle that touches no street and lies before no door (the lawn a house with no street at its level opens onto, level or a short drop below, and the walk from there to the street); "
      "its old place first, else the nearest best one; at least two plots wide and four plots big where any is */"
      "{const D4=[[1,0],[-1,0],[0,1],[0,-1]],D8=[...D4,[1,1],[1,-1],[-1,1],[-1,-1]],at=(c,a,b)=>C[c.i+a]?.[c.j+b],DR=new Set();"
      "all.forEach(h=>{if(h.o?.k!=='b'||D4.some(([a,b])=>{const n=at(h,a,b);return n&&n.t==='road'&&!n.rail&&n.e===h.e}))return;"
      "const dn=n=>!!n&&!isW(n)&&!n.rail&&n.o?.k!=='b'&&n.o?.k!=='lm'&&n.e<=h.e&&n.e>=h.e-2,wk=n=>dn(n)&&n.e===h.e,from=new Map(),P=D4.map(([a,b])=>at(h,a,b)).filter(n=>{if(dn(n))DR.add(n);return wk(n)});P.forEach(n=>from.set(n,null));"
      "for(let k=0;k<P.length;k++){const p=P[k];if(p.t==='road'){for(let q=from.get(p);q;q=from.get(q))DR.add(q);break}D4.forEach(([a,b])=>{const n=at(p,a,b);if(wk(n)&&!from.has(n)){from.set(n,p);P.push(n)}})}});"
      "const ok=c=>own(c)&&!(T.ter==='山あい'&&c.e>=3)&&!DR.has(c)&&!D8.some(([a,b])=>{const n=at(c,a,b);return n&&(n.t==='road'||n.t==='bridge')}),"
      "inG=new Set(G),cap=Math.max(G.length,4),b0=best,cmp=(p,q)=>{for(let k=0;k<p.length;k++)if(p[k]!==q[k])return p[k]-q[k];return 0};let pk=null;"
      "all.forEach(s=>{for(let h=1;h<=cap;h++)for(let w=1;h*w<=cap;w++){const R=[];for(let a=0;a<h;a++)for(let b=0;b<w;b++)R.push(at(s,a,b));if(!R.every(ok))break;"
      "const E=R.map(c=>c.e);if(Math.max(...E)-Math.min(...E)>1)continue;const m=Math.min(h,w),"
      "k=[R.length>=4&&m>=2?0:1,R.every(c=>inG.has(c))?0:1,-R.length,-m,T.ter==='丘の上'?E.filter(e=>e>1).length:0,Math.hypot(s.i+(h-1)/2-b0.i,s.j+(w-1)/2-b0.j)];if(!pk||cmp(k,pk.k)<0)pk={k,R}}});"
      "if(pk){G=pk.R;if(!G.includes(best))best=G.reduce((p,c)=>Math.hypot(c.i-b0.i,c.j-b0.j)<Math.hypot(p.i-b0.i,p.j-b0.j)?c:p)}}\n" + A)
def apply(t, v):
    return G.rep(t, A, B if v == 1 else B2)
if __name__ == '__main__':
    G.main(__doc__, apply, [1, 2])
