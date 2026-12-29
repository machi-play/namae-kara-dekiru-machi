#!/usr/bin/env python3
"""見晴らし公園の入り口 (later_list 283, 284, 285, 286).
284/285: the lookout park no longer lays a steep stair of its own down the retaining wall. Once the town's own
flights of steps are laid, its gate is turned to the plot beside the park where the town's walk already comes
up to the park's level (the top of an existing flight, or a level street). Only where nothing reaches that level
is a way added, by the town's ordinary flights (a broad flight between two lawns, or a level's flight up from its
street in its notch), one level (.3) at a time where possible.
286: the park's site no longer gets a landmark stair notch cut into it (the notch left a slot behind a tunnel portal).
283: a notch cell's turf lip stops at its own notch instead of running on over it, and a notch wall's
stone face and coping stop flush where the next plot along is lower, instead of running on over it.
v1: the gate faces where the town's stair or street already arrives; no paving outside the park.
v2: v1, plus a short path of the park's gravel from the gate over the lawn to that stair top or street.
usage: fix_lookoutway.py --variant 1|2 --src IN -o OUT  |  --check [--src IN]"""
import argparse, sys
MAIN = '/home/user/name-town/index.html'

R = []  # (old, new) or (old, {1:new,2:new})

# global helpers for the park's sides and face
R.append(("const LKOPT={v:1,fb:'tower'};",
"""/* [lookoutway] the lookout park's sides: LKD[f] the way out of its 2×2 site on side f, lkAt the plot beside that side at k (0, 1 along it);
   lkFace turns its gate to side f, opening on plot q: the turn of its frame (lf), where along that side the gate stands (lgu), and the view (lv, in its frame),
   the side with the most open drop round the site (vw), never the gate's */
const LKD=[[0,1],[1,0],[-1,0],[0,-1]],lkAt=(C,i0,j0,[a,b],k)=>C[a>0?i0+2:a<0?i0-1:i0+k]?.[b>0?j0+2:b<0?j0-1:j0+k],
  lkFace=(R,f,q)=>{const r=[0,Math.PI/2,-Math.PI/2,Math.PI][f],cr=Math.round(Math.cos(r)),sr=Math.round(Math.sin(r)),[va,vb]=LKD[[0,1,2,3].filter(p=>p!==f).sort((p,s)=>R.vw[s]-R.vw[p]||p-s)[0]];
    R.lf=r;R.lgu=(q.i-R.i0-.5)*cr-(q.j-R.j0-.5)*sr;R.lv=[va*cr-vb*sr,va*sr+vb*cr]};
const LKOPT={v:1,fb:'tower'};"""))

# lkPlace: comment, helpers, ref without its own way
R.append(("""and a footpath of paving stones
     runs from its gate down to a street, over open lawn, one level at a time by a broad flight of steps and down the retaining wall to the pavement by the wall flight (as the zoo's footpath).
     The cheapest way wins (a plot 1, a flight 3, a turn .3, the wall flight 3 and 1 a level more); among sites, the cheapest way less a little for each open drop round the site (the view).
     The plots of the way are kept clear, so nothing is built on them; the view (lv, in the landmark's frame) is the side with the most drop, never the gate's */""",
"""chosen by how near it is to a street on foot:
     the cheapest walk from beside it down to a street, over open lawn, one level at a time, the last drop to the street up to two levels (a plot 1, a flight 3, a turn .3, the drop to the street 3 and 1 a level more);
     among sites, the cheapest walk less a little for each open drop round the site (the view). The plots of that walk and round the site are kept clear, so nothing is built on them.
     The park lays no way of its own: its gate is turned, once the town's own flights of steps are laid, to where the town's walk comes up to it ([lookoutway] below) */"""))
R.append(("const lkPlace=()=>{const D4=[[0,1],[1,0],[-1,0],[0,-1]],R4=[0,Math.PI/2,-Math.PI/2,Math.PI],pass=",
          "const lkPlace=()=>{const D4=LKD,pass="))
R.append(("at=([a,b],k)=>C[a>0?i0+2:a<0?i0-1:i0+k]?.[b>0?j0+2:b<0?j0-1:j0+k];",
          "at=(d,k)=>lkAt(C,i0,j0,d,k);"))
R.append(("""if(!best)continue;const {i0,j0,f,P,end,vw}=best,r=R4[f],cr=Math.round(Math.cos(r)),sr=Math.round(Math.sin(r)),vs=[0,1,2,3].filter(q=>q!==f).sort((p,q)=>vw[q]-vw[p]||p-q)[0],[va,vb]=D4[vs];
      const ref={lm:'lookout',gi:i0+1,gj:j0+1,n:0,S:2,i0,j0,lf:r,lgu:(P[0].i-i0-.5)*cr-(P[0].j-j0-.5)*sr,lv:[va*cr-vb*sr,va*sr+vb*cr],lp:P.map(c=>[c.i,c.j]),le:[end.a,end.b]};""",
"""if(!best)continue;const {i0,j0,f,P,vw}=best,ref={lm:'lookout',gi:i0+1,gj:j0+1,n:0,S:2,i0,j0,vw};lkFace(ref,f,P[0]);"""))

# 286: no landmark stair notch on the lookout's site
R.append(("if(!R||STAIRS.has('r'+R.gi+','+R.gj))return;STAIRS.set('r'+R.gi+','+R.gj,1);",
          "if(!R||R.lm==='lookout'/* [lookoutway] (later_list 286) its way in is found with the town's flights, below: no notch is cut into its site */||STAIRS.has('r'+R.gi+','+R.gj))return;STAIRS.set('r'+R.gi+','+R.gj,1);"))

# ZPATH: the zoo only
R.append(("if(!R||!(R.lm==='zoo'&&(R.S||2)===3||R.lp)||seen.has(R))return;", "if(!R||!(R.lm==='zoo'&&(R.S||2)===3)||seen.has(R))return;"))
R.append(("st=R.lp?C[R.lp[0][0]][R.lp[0][1]]:C[i0+1+fa*2]?.[j0+1+fb*2];", "st=C[i0+1+fa*2]?.[j0+1+fb*2];"))
R.append(("if(R.lp)/* [lookout] its way was laid out with the site */best={P:R.lp.map(([i,j])=>C[i][j]),a:R.le[0],b:R.le[1]};else push(st,", "push(st,"))
R.append(("const P=best.P||[];if(best.P){const E=P[P.length-1];best.dh=topY(E)-topY(C[E.i+best.a][E.j+best.b])}else for(let k=best.k;", "const P=[];for(let k=best.k;"))

# faceOf
R.append(("if(R&&R.lp)return {r:R.lf,d:0}}/* [lookout] it faces its footpath */", "if(R&&R.lm==='lookout')return {r:R.lf,d:0}}/* [lookout] it faces its way in ([lookoutway]) */"))
R.append(("its gate is on the street side (+z), where the footpath comes up,", "its gate is on the +z side, where the town's walk comes up to it ([lookoutway]),"))

# the walk's links can leave out the steep flights up from a street (gentle: over .35 high, two levels up a wall in a notch)
R.append(("const reached=noM=>{const adj=new Map(),ad=(p,q)=>{if(!p||!q||noM&&(mt(p)||mt(q)))return;",
          "const reached=(noM,gentle)=>{const adj=new Map(),ad=(p,q)=>{if(!p||!q||noM&&(mt(p)||mt(q)))return;"))
R.append(("STAIRS.forEach((e,c)=>{if(typeof c==='object'&&!e.mid)ad(c,nb(c,e.a,e.b))});L.all.forEach(c=>{if(c.fst)ad(c,nb(c,-c.fst[0],-c.fst[1]))});",
          "STAIRS.forEach((e,c)=>{if(typeof c==='object'&&!e.mid&&!(gentle&&topY(c)-topY(nb(c,e.a,e.b))>.35))ad(c,nb(c,e.a,e.b))});L.all.forEach(c=>{if(c.fst)ad(c,nb(c,-c.fst[0],-c.fst[1]))});"))

# the door pass: the way to reached ground becomes a shared function (doors and the lookout)
OLD_DOOR = """        const fl=q=>q.t==='field'&&!q.bsn&&!q.wet&&!(T.ter==='山あい'&&q.e>=3),[da,db]=doorOf(c),s0="""
NEW_DOOR = """        const [da,db]=doorOf(c),s0="""
R.append((OLD_DOOR, NEW_DOOR))
R.append(("""        const cost=new Map([[s0,0]]),how=new Map(),Q=[s0];let goal=null;
        while(Q.length){let m=0;Q.forEach((u,k)=>{if(cost.get(u)<cost.get(Q[m]))m=k});const u=Q.splice(m,1)[0],cu=cost.get(u);if(R.has(u)){goal=u;break}
          const go=(v,w,e)=>{if(!v||cost.has(v)&&cost.get(v)<=cu+w)return;cost.set(v,cu+w);how.set(v,[u,e]);Q.push(v)};
          (adj.get(u)||[]).forEach(v=>go(v,0,null));
          D4.forEach(([a,b])=>{const v=nb(u,a,b);if(!v)return;const dh=topY(u)-topY(v);
            /* a paddy on the way, on the same level, becomes a plot of grass to cross (as at a flight's foot) */
            if(Math.abs(dh)<.05){if(fl(v))go(v,1500,['f',v]);else if(fl(u)&&(wk(v)&&!blq(v)||v.t==='road'))go(v,0,null);return}
            if(fl(u)||!wk(v)&&v.t!=='road'||Math.abs(dh)>.65)return;
            const [up,lo,sa,sb]=dh>0?[u,v,a,b]:[v,u,-a,-b];if(rdq(up)||blq(up)||blq(lo)||up.bsn||lo.bsn||lo.t==='bridge'||lo.t==='road'&&STAIRS.has(up))return;
            go(v,1000+(up.use||lo.use||up.uw||lo.uw?5000:0)/* [lotlevel] onto a lot use or its way in only where nothing else serves the door */+(lo.o?12:0)+(lo.fld?15:0)+Math.abs(dh)*20+(mo(lo)||mo(up)&&!op(up,lo)?400:0),[up,sa,sb])})}
        if(!goal){skip.add(c);continue}if(fl(s0))s0.t='grass';
        for(let v=goal;how.has(v);v=how.get(v)[0]){const e=how.get(v)[1];if(!e)continue;if(e[0]==='f'){e[1].t='grass';continue}const [up,a,b]=e;if(nb(up,a,b).t==='road')STAIRS.set(up,{a,b,c:[WX(up.i)+.5,WX(up.j)+.5],nw:1});else{const k=LSTAIR.length,o=op(up,nb(up,a,b));addLS(up,a,b);if(LSTAIR.length>k)Object.assign(LSTAIR[k],{nw:1},o?{op:1}:{})}}}
""",
"""        if(!wayTo([s0],R,adj,.65)){skip.add(c);continue}if(fl(s0))s0.t='grass'}
"""))
R.append(("""      const skip=new Set(),tried=new Map();for(let it=0;it<80;it++){const {R,adj}=reached(),""",
"""      /* the cheapest way from the plots S to reached ground R (adj: the walk's links), and it is laid: walking is free, each new flight of steps (up to mx high) costs, more where it lands on a tree or a paddy or drops far;
         a paddy on the way, on the same level, becomes a plot of grass to cross (as at a flight's foot). Returns the plot of S it starts from (null: no way) */
      const fl=q=>q.t==='field'&&!q.bsn&&!q.wet&&!(T.ter==='山あい'&&q.e>=3),wayTo=(S,R,adj,mx)=>{const cost=new Map(S.map(s=>[s,0])),how=new Map(),Q=[...S];let goal=null;
        while(Q.length){let m=0;Q.forEach((u,k)=>{if(cost.get(u)<cost.get(Q[m]))m=k});const u=Q.splice(m,1)[0],cu=cost.get(u);if(R.has(u)){goal=u;break}
          const go=(v,w,e)=>{if(!v||cost.has(v)&&cost.get(v)<=cu+w)return;cost.set(v,cu+w);how.set(v,[u,e]);Q.push(v)};
          (adj.get(u)||[]).forEach(v=>go(v,0,null));
          D4.forEach(([a,b])=>{const v=nb(u,a,b);if(!v)return;const dh=topY(u)-topY(v);
            if(Math.abs(dh)<.05){if(fl(v))go(v,1500,['f',v]);else if(fl(u)&&(wk(v)&&!blq(v)||v.t==='road'))go(v,0,null);return}
            if(fl(u)||!wk(v)&&v.t!=='road'||Math.abs(dh)>mx)return;
            const [up,lo,sa,sb]=dh>0?[u,v,a,b]:[v,u,-a,-b];if(rdq(up)||blq(up)||blq(lo)||up.bsn||lo.bsn||lo.t==='bridge'||lo.t==='road'&&STAIRS.has(up))return;
            go(v,1000+(up.use||lo.use||up.uw||lo.uw?5000:0)/* [lotlevel] onto a lot use or its way in only where nothing else serves the door */+(lo.o?12:0)+(lo.fld?15:0)+Math.abs(dh)*20+(mo(lo)||mo(up)&&!op(up,lo)?400:0),[up,sa,sb])})}
        if(!goal)return null;let v=goal;for(;how.has(v);v=how.get(v)[0]){const e=how.get(v)[1];if(!e)continue;if(e[0]==='f'){e[1].t='grass';continue}const [up,a,b]=e;if(nb(up,a,b).t==='road')STAIRS.set(up,{a,b,c:[WX(up.i)+.5,WX(up.j)+.5],nw:1});else{const k=LSTAIR.length,o=op(up,nb(up,a,b));addLS(up,a,b);if(LSTAIR.length>k)Object.assign(LSTAIR[k],{nw:1},o?{op:1}:{})}}return v};
      const skip=new Set(),tried=new Map();for(let it=0;it<80;it++){const {R,adj}=reached(),"""))

LOOK_COMMON = """      /* [lookoutway] (later_list 284, 285) 見晴らし公園 lays no stair of its own down the retaining wall: the town's flights of steps and its streets are laid, and the park's gate opens on the plot beside it
         that the walk from the streets comes to first (the top of an existing flight, a level street or the lawn they lead to). Only where the walk reaches none of the plots beside it at its level is a way added,
         as the doors get theirs: the town's ordinary flights (a broad flight between two lawns, or a level's flight up from its street in its notch), one level at a time where that finds a way, else up to two. A street's flight up two levels in its notch is steep: the park is reached without one where it can be */
      const LKG=(R=>{if(!R)return null;const lvP=lv(C[R.i0][R.j0]),G=new Map();
        LKD.forEach((d,f)=>[0,1].forEach(k=>{const q=lkAt(C,R.i0,R.j0,d,k);if(q&&lv(q)===lvP&&(q.t==='road'&&!q.rail||wk(q)&&!blq(q)))G.set(q,f)}));
        /* first over the gentle walk (leaving out the steep flights up two levels from a street) and with new flights one level high, then over any walk and flights up to two levels */
        let gate=null;for(const [gentle,mx] of [[1,.35],[0,.65]]){if(gate)break;const {R:RR,adj}=reached(0,gentle),dist=new Map(),Q=L.all.filter(c=>c.t==='road');Q.forEach(c=>dist.set(c,0));
          for(let k=0;k<Q.length;k++)(adj.get(Q[k])||[]).forEach(n=>{if(!dist.has(n)){dist.set(n,dist.get(Q[k])+1);Q.push(n)}});
          gate=[...G.keys()].filter(q=>dist.has(q)).sort((p,q)=>dist.get(p)-dist.get(q))[0]||wayTo([...G.keys()],RR,adj,mx)}
        if(!gate)return null;lkFace(R,G.get(gate),gate);R.gate=gate;"""
LOOK_V2 = """
        /* 案2: a path of the park's gravel from the gate over the open lawn of its level to where the walk comes up: the nearest plot that is the top of a flight down, or that a street at its level runs past */
        if(gate.t!=='road'){const open=q=>!!q&&q.t==='grass'&&!q.o&&!q.use&&!q.uw&&!q.fld&&!q.wet&&!q.bsn&&!q.rail&&!q.fst&&lv(q)===lvP,
              out=q=>{const s=LSTAIR.find(f=>f.c===q&&f.c.o?.k!=='b');if(s)return [s.a,s.b,null,s];const e=STAIRS.get(q);if(e&&typeof e==='object'&&!e.mid&&nb(q,e.a,e.b)?.t==='road')return [e.a,e.b,topY(q)-topY(nb(q,e.a,e.b)),e];
                const d=D4.find(([a,b])=>{const n=nb(q,a,b);return n&&n.t==='road'&&!n.rail&&lv(n)===lvP&&(n.dir==='i'?b:n.dir==='j'?a:0)});return d?[d[0],d[1],0]:null},
              pr=new Map([[gate,null]]),W=[gate];let end=null;for(let k=0;k<W.length&&!end;k++){const u=W[k];if(out(u)){end=u;break}D4.forEach(([a,b])=>{const v=nb(u,a,b);if(open(v)&&!pr.has(v)){pr.set(v,u);W.push(v)}})}
            if(end){const P=[];for(let v=end;v;v=pr.get(v))P.unshift(v);const [fa,fb]=LKD[G.get(gate)],[xa,xb,dh,ft]=out(end);if(ft)ft.lk=1/* the flight the path leads to stays: the pruning and the moves below leave it */;
              P.forEach((c,t)=>{const p=P[t-1],q=P[t+1];c.clear=true;ZPATH.push({c,e:p?[p.i-c.i,p.j-c.j]:[-fa,-fb],x:q?[q.i-c.i,q.j-c.j]:[xa,xb],fin:false,fout:false,gate:!p,end:q?null:dh})})}}"""
LOOK_END = "return gate})(L.all.find(c=>c.o?.k==='lm'&&c.o.ref.lm==='lookout')?.o.ref);\n"
ANCHOR_327 = "      /* [stairwidth] (issue 327) the open mountain is no way to a door:"
R.append((ANCHOR_327, {1: LOOK_COMMON + LOOK_END + ANCHOR_327, 2: LOOK_COMMON + LOOK_V2 + LOOK_END + ANCHOR_327}))

# the pruning of needless flights keeps the lookout's gate on the gentle walk where it was
R.append((".forEach(([ls,f,c])=>{const R0=reached().R,G=goals().filter(n=>R0.has(n)),k=LSTAIR.indexOf(f),ok=()=>G.every(n=>reached().R.has(n));",
          ".forEach(([ls,f,c])=>{const R0=reached().R,G=goals().filter(n=>R0.has(n)),k=LSTAIR.indexOf(f),GG=LKG&&reached(0,1).R.has(LKG)?LKG:null/* [lookoutway] and the lookout's gate stays on the gentle walk */,ok=()=>G.every(n=>reached().R.has(n))&&(!GG||reached(0,1).R.has(GG));"))

# the lookout's goal for the pruning is its gate (the plots round its other sides need no flight of their own)
R.append(("{const goals=()=>[...fr(),...L.all.flatMap(c=>c.o?.k==='lm'?D4.map(([a,b])=>nb(c,a,b)).filter(wk):",
          "{const goals=()=>[...fr(),...L.all.flatMap(c=>c.o?.k==='lm'?(LKG&&c.o.ref.gate?[LKG]/* [lookoutway] the lookout park is walked to by its gate */:D4.map(([a,b])=>nb(c,a,b)).filter(wk)):"))

# 案2: the flight at the end of the gravel path is neither pruned nor moved
for old in ("[...LSTAIR.filter(f=>f.c.o?.k!=='b'&&!f.zp).map(f=>[1,f,f.c,nb(f.c,f.a,f.b)]),...[...STAIRS].filter(([c,e])=>typeof c==='object'&&!e.mid&&",
            "mv=f=>f.c.o?.k!=='b'&&!f.zp,"):
    R.append((old, {1: old, 2: old.replace("&&!f.zp", "&&!f.zp&&!f.lk").replace("&&!e.mid&&", "&&!e.mid&&!e.lk&&")}))

# nothing is drawn on the lawn the park's gate opens onto
R.append(("const DNDOOR=new Set();L.all.forEach(h=>{if(h.o?.k!=='b')return;const [a,b]=doorOf(h),n=C[h.i+a]?.[h.j+b];if(n)DNDOOR.add(n)});",
          "const DNDOOR=new Set();L.all.forEach(h=>{if(h.o?.k==='lm'&&h.o.ref.gate)DNDOOR.add(h.o.ref.gate)/* [lookoutway] nor on the lawn the lookout park's gate opens onto */;if(h.o?.k!=='b')return;const [a,b]=doorOf(h),n=C[h.i+a]?.[h.j+b];if(n)DNDOOR.add(n)});"))

# 283: the turf lip stops at its own notch; a notch wall's face and coping stop flush where the next plot along is lower
R.append(("const en=s=>{const m=C[c.i+(a?0:s)]?.[c.j+(a?s:0)];return !m?.01:",
          "const en=s=>{const m=C[c.i+(a?0:s)]?.[c.j+(a?s:0)];return NT&&NT[0]===(a?0:s)&&NT[1]===(a?s:0)?-NOTD-.004/* [lookoutway] (later_list 283) its own stair notch on that side: the lip stops inside the notch's back wall instead of running on over the notch */:!m?.01:"))
R.append(("e0=on(-1,NB)?-.0025:.003,e1=on(1,NB)?.0025:.003,f0=on(-1,NB)?.0025:.006,f1=on(1,NB)?-.0025:.006,",
          "lo=s=>{const m=C[c.i+(a?0:s)]?.[c.j+(a?s:0)];return !!NB&&!!m&&topY(m)<ty-.05}/* [lookoutway] (later_list 283) a notch's wall beside a lower plot: its face and coping stop 2.5 mm inside the cell's edge instead of running on over that plot */,e0=on(-1,NB)?-.0025:lo(-1)?-.0025:.003,e1=on(1,NB)?.0025:lo(1)?-.0025:.003,f0=on(-1,NB)?.0025:lo(-1)?-.0025:.006,f1=on(1,NB)?-.0025:lo(1)?-.0025:.006,"))


def apply(t, v):
    for old, new in R:
        n = t.count(old)
        if n != 1:
            sys.exit('anchor x%d: %s' % (n, old[:80]))
        t = t.replace(old, new[v] if isinstance(new, dict) else new)
    return t


p = argparse.ArgumentParser()
p.add_argument('--variant', type=int, default=1, choices=[1, 2])
p.add_argument('--src', default=MAIN)
p.add_argument('-o')
p.add_argument('--check', action='store_true')
a = p.parse_args()
t = open(a.src, encoding='utf8').read()
if a.check:
    for v in (1, 2):
        apply(t, v)
    print('check ok')
    sys.exit()
import os
if not a.o or os.path.realpath(a.o) == os.path.realpath(MAIN) or os.path.realpath(a.o).startswith('/home/user/name-town/'):
    sys.exit('refusing: give -o, never the main file')
open(a.o, 'w', encoding='utf8').write(apply(t, a.variant))
print('wrote', a.o)
