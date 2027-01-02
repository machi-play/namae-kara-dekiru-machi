#!/usr/bin/env python3
"""[emptyblock] 空き地を分け合う: a big open block is not left bare while another one holds the town's lot uses.

Why a block stays bare (main): houses are built only on lots that front a street (pb = 0 off the street), so a deep block is a ring of
houses round open lawn; the lot uses (the [density] step) are drawn lot by lot in grid order from one random stream with town-wide caps
(one 運動場, one or two 児童公園, one 祠, ...) and at most two items per 空き地, and [lotlevel] then moves the park, the ground and the 祠 to the
spot with the shortest walk to a street. So they all end up on the first big lawns met (often the one round the landmark) and a deep block
met later gets nothing.

After [lotlevel], with its own random stream (seed ^ 0xeb10c), so the rest of the town is unchanged: every 空き地 (open lawn lots joined edge
to edge at one level, levels 1-2, not the big park's lawn) of 10 lots or more that holds no use gets one:
  first a big use (運動場, 児童公園, 祠) moved over from the busiest 空き地 that holds two or more of them (a landmark within two lots
  counting as one more), so that one keeps one, else a new 児童公園 (while the town has fewer than two), a new 祠 (while it has none) or a 家庭菜園; a 空き地 of 14 open lots or more
  also gets a 家庭菜園. Main's rules for where a use may stand (a way in from a street, three lots from another use inside, at most two
  inside one 空き地) are kept, the street-side items need only not touch it, and no use is put beside a house (its door may open onto that lot).
  --variant 1  案1 空き地の使い道を分ける : only that
  --variant 2  案2 奥にも家を建てる        : first a 路地 (a dead-end lane, as main's 区画道路) is run into the block from a street through a
               gap in the front row, with houses on both sides of it and at its end (each door opens onto the lane, so every house is reached
               from the street); then the rest of the block gets its use as in 案1
A 名所's block (the lots round a landmark up to the streets) holds the landmark and at most one more use (a 運動場 first, else a 児童公園, 祠,
家庭菜園): the others are lifted out first and offered to the bare 空き地 before anything else; nothing is added there (no 路地 in 案2 either), and a big
lawn left bare in it gets at most a few trees (about one per eight lots, counting the trees already beside it).
The 家庭菜園 (new lot use 'veg'): worked soil in four ridges, leafy greens and tomatoes on bamboo canes (none in winter), stepping boards.

usage: fix_emptyblock.py --variant 1|2 --src IN -o OUT  |  --check [--src IN]   (default src: /home/user/name-town/index.html)
Every replacement must match exactly once or nothing is written; never writes under /home/user/name-town."""
import argparse, os, sys
MAIN = '/home/user/name-town/index.html'

A_LAY = "else if(b0)put(S,U,b0[0])})}/* [garden]"
LAY = r"""else if(b0)put(S,U,b0[0])});
  /* [emptyblock] 空き地を分け合う: the street-side items (a car park, a bicycle port, a bus stop, a yard) leave a deep 空き地 bare inside. A 空き地 of 10 open lots or more
     (levels 1-2, not the big park's lawn) with nothing inside it (no ground, park, 祠 or garden) gets a big use moved over from the busiest 空き地 that holds two or more
     (a landmark within two lots counting as one more), so it keeps one, else a new 児童公園 (fewer than two in town), 祠 (none yet) or 家庭菜園; one of 14 lots or more also a 家庭菜園.
     EB 2: first a 路地 runs into it from a street through a gap in the front row, with houses either side and at its end (their doors open onto it).
     A spot keeps main's rules (a way in from a street, three lots from another item, not on a door's lawn: never beside a house); the street-side items do not count
     toward a 空き地's two. Own random stream: the rest of the town is unchanged */
  {const EB=__EB__,q=rng(T.seed^0xeb10c),IN=new Set(['gnd','park','hok','veg']),its=S=>S.filter(c=>c.use&&IN.has(c.use.k)&&(c.use.k!=='gnd'||c.use.a)),
    LMC=all.filter(c=>c.o?.k==='lm'),busy=S=>its(S).length+(S.some(c=>LMC.some(m=>Math.max(Math.abs(m.i-c.i),Math.abs(m.j-c.j))<=2))?1:0),cnt=k=>its(all).filter(c=>c.use.k===k).length,
    /* each 空き地 once (A holds one copy of it per lot) */PS=(()=>{const sn=new Set(),R=[];O.forEach(c=>{if(sn.has(c))return;const S=A.get(c);S.forEach(x=>sn.add(x));R.push(S)});return R})().filter(S=>S[0].e<=2&&!S.some(c=>PL.has(c))),
    /* the plots the use k would take at c in S, or null */at=(S,k,c)=>{const Q=k==='gnd'?[c,nb(c,1,0),nb(c,0,1),nb(c,1,1)]:[c];return Q.every(m=>S.includes(m)&&bare(m)&&!m.use&&!m.uw&&!hu(m)&&m.e===c.e&&!hb(m,'b')&&!hb(m,'lm')&&(k!=='gnd'||!D4.some(([a,b])=>{const n=nb(m,a,b);return n&&n.t==='road'&&!n.rail&&n.e===m.e})))&&!S.some(o=>o.use&&Q.some(c=>Math.max(Math.abs(c.i-o.i),Math.abs(c.j-o.j))<(IN.has(o.use.k)?3:2)))?Q:null},
    /* the use k (its plots' data U, else new) on the best spot in S: a way in, nearest the 空き地's middle, then the shortest walk */
    place=(S,k,U,f)=>{const mi=S.reduce((s,c)=>s+c.i,0)/S.length,mj=S.reduce((s,c)=>s+c.j,0)/S.length;let P=null;S.forEach(c=>{const Q=at(S,k,c);if(!Q)return;const b=best(Q,f||[0,1]);if(!b)return;const g=Q.length>1?.5:0,s=Math.hypot(Q[0].i+g-mi,Q[0].j+g-mj)+b[1]*.5;if(!P||s<P.s)P={Q,b,s}});if(!P)return false;const sd=Math.floor(q()*1e6);put(P.Q,U||P.Q.map((c,i)=>k==='gnd'?{k,sd,a:i===0}:{k,sd}),P.b[0]);return true},
    /* EB 2: open lawn or a lone tree a lane or a house may take (the lane's first lot may be a car park on the street: it moves beside the lane) */
    lt=(c,pk)=>!!c&&c.t==='grass'&&(!c.o||c.o.k==='t')&&(!c.use||pk&&c.use.k==='pk')&&!c.uw&&!c.clear&&!c.flw&&!c.fld&&!c.grv&&!c.pond&&!c.bsn&&!c.wet&&!c.rail&&!c.railCut&&!c.lkp&&!c.fallc&&!c.fore&&!c.fst&&!c.tana&&!c.sandFore&&!PL.has(c)&&!hu(c)&&!D4.some(([a,b])=>{const n=nb(c,a,b);return n&&(isW(n)||n.o?.k==='lm')}),
    lane=S=>{let B=null;all.forEach(r=>{if(r.t!=='road'||r.rail||r.lane||r.e>2)return;D4.forEach(d=>{const run=[];let u=nb(r,...d),p=r;while(run.length<6&&lt(u,!run.length)&&u.e===r.e&&D4.every(([a,b])=>{const n=nb(u,a,b);return !n||n===p||!rdq(n)})){run.push(u);p=u;u=nb(u,...d)}
        while(run.length>=3&&!S.includes(run[run.length-1])&&!S.includes(run[run.length-2]))run.pop();if(run.length<3||!run.some(c=>S.includes(c)))return;
        const H=[],ok=h=>lt(h)&&h.e===r.e&&!run.includes(h)&&!H.includes(h)&&!D4.some(([a,b])=>{const n=nb(h,a,b);return n&&rdq(n)&&!run.includes(n)});run.slice(1).forEach(l=>[[d[1],d[0]],[-d[1],-d[0]]].forEach(([a,b])=>{const h=nb(l,a,b);if(ok(h))H.push(h)}));const e=nb(run[run.length-1],...d);if(ok(e))H.push(e);
        const s=H.length+q()*.5;if(!B||s>B.s)B={r,run,H,d,s}})});
      if(!B||B.H.length<(B.run[0].use?4:3))return;const {r,run,H,d}=B,dir=d[0]?'i':'j';const pk=run[0].use;delete run[0].use;if(pk){const h=H.shift(),d=D4.find(([a,b])=>run.includes(nb(h,a,b)));h.use={...pk,f:d};delete h.o}run.forEach(l=>{delete l.o;l.t='road';l.dir=dir;l.lane=1;if((l.i+l.j)%3===0)l.o={k:'lamp'}});if(r.dir!=='x'){r.dir='x';if(r.o?.k==='lamp')delete r.o}
      H.forEach(h=>{if(q()<.15)return;h.o={k:'b',apt:false,fl:1+(q()<.3?1:0),ridge:dir,wall:pick(q,T.pal.w),roof:pick(q,T.pal.r),a:.3+q()*.07,b:.3+q()*.07,ws:Math.floor(q()*1e9),lv,chim:q()<.08&&(T.ter==='山あい'||T.season==='冬'||T.fx.has('snow')),shop:false,aw:pick(q,['#ff5a3c','#2b8a6e','#2b6fff','#e8a33b'])}})};
    /* a 名所's block: the lots round a landmark up to the streets (no street, bridge, rail, water or raised ground, level steps crossed). The landmark is its sight,
       so it holds at most one more use (a 運動場 first, else a 児童公園, a 祠, a 家庭菜園); the others leave it (they may go to a bare 空き地 elsewhere) and none is added */
    const LK=new Map(),LB=[],_lb=LMC.forEach(m=>{if(LK.has(m))return;const k=LB.length,S=[m];LK.set(m,k);for(let x=0;x<S.length;x++)D4.forEach(([a,b])=>{const o=nb(S[x],a,b);if(o&&!LK.has(o)&&(o.o?.k==='lm'||o.t!=='road'&&o.t!=='bridge'&&!isW(o)&&!o.rail&&!o.railCut&&o.e<=2)){LK.set(o,k);S.push(o)}});LB.push(S)}),
    lmFull=S=>S.some(c=>LK.has(c)&&its(LB[LK.get(c)]).length>=1),lmS=S=>S.some(c=>LK.has(c)),PR={gnd:0,park:1,hok:2,veg:3},
    lift=c0=>{const k=c0.use.k,Q0=k==='gnd'?[c0,nb(c0,1,0),nb(c0,0,1),nb(c0,1,1)]:[c0],U=Q0.map(c=>c.use),W=all.filter(n=>n.uw&&n.uw.some(c=>Q0.includes(c))),WV=W.map(n=>n.uw);Q0.forEach(c=>{delete c.use});W.forEach(n=>{delete n.uw});return {k,Q0,U,W,WV}},
    X=[],_lx=LB.forEach(B=>its(B).sort((a,b)=>PR[a.use.k]-PR[b.use.k]||a.i-b.i||a.j-b.j).slice(1).forEach(c=>X.push(lift(c))));
    PS.filter(S=>S.length>=10&&!its(S).length).sort((a,b)=>b.length-a.length||a[0].i-b[0].i||a[0].j-b[0].j).forEach(S=>{if(lmFull(S))return;if(EB===2&&!lmS(S))lane(S);let done=false;
      for(const x of X){if(x.done)continue;if(place(S,x.k,x.U,x.U[0].f)){x.done=done=true;break}}
      if(!done)for(const P of PS.filter(P=>P!==S&&its(P).length>=2).sort((a,b)=>busy(b)-busy(a)||b.length-a.length)){for(const c0 of its(P).filter(c=>c.use.k!=='veg')){
          const k=c0.use.k,Q0=k==='gnd'?[c0,nb(c0,1,0),nb(c0,0,1),nb(c0,1,1)]:[c0],U=Q0.map(c=>c.use),W=all.filter(n=>n.uw&&n.uw.some(c=>Q0.includes(c))),WV=W.map(n=>n.uw);Q0.forEach(c=>{delete c.use});W.forEach(n=>{delete n.uw});
          if(place(S,k,U,U[0].f)){done=true;break}Q0.forEach((c,i)=>{c.use=U[i]});W.forEach((n,i)=>{n.uw=WV[i]})}if(done)break}
      if(!done)for(const k of [cnt('park')<2&&'park',cnt('hok')<1&&'hok','veg'])if(k&&place(S,k))break;
      if(S.filter(c=>bare(c)).length>=14&&!lmFull(S))place(S,'veg')});
    /* a big lawn left bare in a 名所's block gets only a few trees: about one in eight lots, never beside another tree, a building, the landmark or a way in */
    PS.filter(S=>S.length>=10&&!its(S).length&&lmS(S)).forEach(S=>{const F=S.filter(c=>bare(c)&&!c.use&&!c.uw&&!D4.some(([a,b])=>{const n=nb(c,a,b);return n&&(n.o?.k==='b'||n.o?.k==='lm'||n.use)}));let n=Math.round(S.length/8)-new Set(S.flatMap(c=>D4.map(([a,b])=>nb(c,a,b)).filter(n=>n?.o?.k==='t'))).size;
      while(n-->=1&&F.length){const c=F.splice(Math.floor(q()*F.length),1)[0];if([[1,0],[-1,0],[0,1],[0,-1],[1,1],[1,-1],[-1,1],[-1,-1]].some(([a,b])=>nb(c,a,b)?.o?.k==='t')){n++;continue}
        const tr=[{u:.32+q()*.36,v:.32+q()*.36,s:.8+q()*.45,con:q()<.25,col:pick(q,LEAF[T.season])}];c.o={k:'t',tr}}})}}/* [garden]"""

A_DRAW = "\n  return false};\n/* the lawn's two tufts"
DRAW = r"""
  if(u.k==='veg'){/* [emptyblock] 家庭菜園 (a household vegetable plot, about 6 × 5 m): worked soil in four ridges (畝) along t, two stepping boards from the path;
       spring to autumn leafy greens on two ridges, tomatoes on bamboo canes (支柱, A-frames under a ridge bar) on the third, the fourth just sown; in winter only the ridges */
    Bx(.62,.01,.52,0,0,-.04,'#7a5a3e',false);[-.21,-.07,.07,.21].forEach((s,k)=>{Bx(.09,.014,.46,s,.01,-.04,'#8b6646',false);if(winter||k===3)return;
      if(k<2){for(let t=-.22;t<.16;t+=.074)Sp(.02+q()*.006,s,.034,t,k?'#6fae4a':'#4f9a3c');return}
      for(let t=-.2;t<.16;t+=.09){rod([s-.024,.024,t],[s,.16,t],.0025,'#c9b27a',5);rod([s+.024,.024,t],[s,.16,t],.0025,'#c9b27a',5,.5);Sp(.018,s,.06,t,'#3f8a3a');Sp(.015,s,.105,t+.01,'#3f8a3a');if(q()<.6)Sp(.008,s+.02,.08,t+.02,'#d9442f')}
      rod([s,.164,-.22],[s,.164,.17],.0025,'#c9b27a',5,.3)});
    [.27,.37].forEach(t=>Bx(.1,.006,.05,0,0,t,'#b5824e',false));return true}
  return false};
/* the lawn's two tufts"""

A_CARD = "lot_shed:{t:"
CARD = "lot_veg:{t:'家庭菜園',l:['畝がならぶ、小さな家庭菜園です。',['!冬','トマトの支柱のそばで、葉っぱの野菜がすくすく育っています。'],['冬','冬の畑は、ひと休み。春の種まきを待っています。']]},lot_shed:{t:"


def pairs(v):
    return [(A_LAY, LAY.replace('__EB__', str(v))), (A_DRAW, DRAW), (A_CARD, CARD)]


def apply(t, v):
    for a, b in pairs(v):
        n = t.count(a)
        if n != 1:
            sys.exit('anchor x%d: %s' % (n, a[:70]))
        t = t.replace(a, b)
    return t


if __name__ == '__main__':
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
    if not a.o:
        sys.exit('give -o OUT')
    o = os.path.realpath(a.o)
    if o == '/home/user/name-town' or o.startswith('/home/user/name-town/'):
        sys.exit('refusing: never write under /home/user/name-town')
    open(a.o, 'w', encoding='utf8').write(apply(t, a.variant))
    print('wrote', a.o)
