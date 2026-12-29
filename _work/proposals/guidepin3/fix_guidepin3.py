#!/usr/bin/env python3
"""案内ピン 3 (「案内ピンだけど、観覧車とか意味わからないところに着けている。あと、線とかもなくて良い」, and 「最初の案内の時の吹き出しの場所がずれていることが多い」).
Standalone on main (it does NOT include fix_guidepin2; that proposal's leader line is dropped with it).

Before:
 - a landmark's card (its character's chip, a tap on it, the tour's stops) pinned on whatever its plot showed highest or biggest: the tour took the outline
   point highest on the stage (the top of the Ferris wheel's or the windmill's sweep, i.e. air; the station's far catenary poles; the pagoda's finial), a chip took
   the largest solid part of the group nearest the plot's middle (a turf slope at the station, the windmill's sails), and a lighthouse or a clock tower
   (no group of their own) took the plot's middle at the height of the highest roof anywhere on the plot;
 - a card with a box (a chip's landmark) or set "low" (the mountain) stood clear of the box or at the stage's bottom, so its tail did not reach its pin: the
   opening card often stood away from its pin;
 - birds: the first bird made, wherever it flies (often out of view: no card); boats: the water in the middle of a boat's cell (the boat sails elsewhere);
   trees, orchards, bamboo: the middle of a cell, often bare lawn between the trees.
After:
 - every landmark kind has its main thing named (AMAIN: the station building, the temple's main hall, the school block, the hospital ward, the new tower...;
   the plot's middle for the lighthouse, the clock tower, the windmill's cap, the torii, the tower, the fountain, the heart, the zoo; the Ferris wheel: the top
   of its rim, which stays put while it turns), and its pin stands on the top surface there, found by a ray that passes poles, flags, trees, figures, cars,
   the train, the sails and anything else that moves. The same pin for a chip, a tap and the tour. The Ferris wheel gets a pin only from its own card
 - a card stands right above its pin, its tail on it (below it, tail up, where there is more room); no box keeps it off, no "low" card at the
   stage's bottom: the mountain's card stands beside its top, its tail out of its side (where it fits; else below it)
 - birds and boats: the one followed, or (when it leaves the view) the one in view nearest the stage's middle; a boat at its middle (on its sail);
   trees: the top of the town tree's crown, on its trunk's line (the cell's middle was often a neighbour's eaves); orchards, bamboo: the top of the tallest crown on the cell
 - no leader line anywhere: the bubbles' dead line code and its styles are removed
usage: fix_guidepin3.py --check | [--src IN] -o OUT   (never writes inside /home/user/name-town/; IN defaults to the main file)"""
import os, sys, argparse
MAIN = '/home/user/name-town/index.html'
TOWN = '/home/user/name-town'

def rep(t, a, b):
    n = t.count(a)
    if n != 1:
        sys.exit('anchor x%d: %s' % (n, a[:90]))
    return t.replace(a, b)

def apply(t):
    # ---- no leader line: its styles, and the bubbles' line code (never reached: the only bubble laid out is a card of the sky, with no point)
    t = rep(t, ".co circle{fill:#fffaf2;stroke:#c8452b;stroke-width:2}.co line{stroke:#c8452b;stroke-width:1.6;stroke-linecap:round}",
            ".co circle{fill:#fffaf2;stroke:#c8452b;stroke-width:2}")
    t = rep(t, "\n.co line.ld{stroke-dasharray:4 4;stroke-width:1.5}", "")
    t = rep(t, "kept inside the stage and off the cards and the other bubbles; a bubble pushed off its point keeps a thin leader line to it. A thing out of view (or gone) shows no bubble */",
            "kept inside the stage and off the cards and the other bubbles. A thing out of view (or gone) shows no bubble */")
    t = rep(t, "function lay(list){const S=keepOff(),out=[],ln=[],w=", "function lay(list){const S=keepOff(),out=[],w=")
    t = rep(t, "d.classList.toggle('dn',dn);\n        if(!q.sky&&!it.scr){const ty=dn?y-G+2:y+bh+G-2,far=Math.hypot(q.x-(x+tx),q.y-ty)>3;ln.push(`<circle cx=\"${q.x.toFixed(1)}\" cy=\"${q.y.toFixed(1)}\" r=\"${ph?3.5:4}\"/>`+(far?`<line x1=\"${q.x.toFixed(1)}\" y1=\"${q.y.toFixed(1)}\" x2=\"${(x+tx).toFixed(1)}\" y2=\"${(dn?y:y+bh).toFixed(1)}\"/>`:''))}});\n      svg.innerHTML=ln.join('')}",
            "d.classList.toggle('dn',dn)});\n      svg.innerHTML=''}")
    t = rep(t, "(as in 4): a chip draws a leader line to its thing and opens the same card.", "(as in 4): a chip opens the same card at its thing.")
    t = rep(t, "the ring on the point; from a chip, a dashed leader line; a thing of the whole sky", "the ring on the point; a thing of the whole sky")
    # ---- a landmark's pin: its main thing, named per kind
    t = rep(t, """    /* a landmark's top (c: one of its cells): the highest roof over its plot */
    const lmTop0=c=>{const r=c.o.ref,S=r.S||2,x0=r.gi-1-town.lay.N/2,z0=r.gj-1-town.lay.N/2;let y=-9;
      for(let a=.2;a<S;a+=(S-.4)/4)for(let b=.2;b<S;b+=(S-.4)/4)y=Math.max(y,topAt(x0+a,z0+b,-9));return fixed([x0+S/2,Math.max(y,c.e*.3)+.03,z0+S/2])};
    const lmTop=c=>{const f0=lmTop0(c);let A=null;const f=()=>{if(!A){const g=lmGroup(c);if(g)A=aimMain(g)}return A?A():f0()};f.bb=()=>A?A.bb():null;return f};
""", """    /* [guidepin3] a landmark's pin (c: one of its cells), the same for its chip, a tap on it and the tour: on its main thing, as a map app's pin stands on the place
       itself (the station building, the temple's main hall, the lighthouse's lantern), never on a pole, a flag, a tree, a figure, a car, the train or anything else
       that moves, nor on a taller neighbour. AMAIN: the main thing's spot in the landmark's own frame (from its plot's middle, turned with it); the pin stands on the
       top surface there (the farm: its red barn). [x, z, y]: that very point (the stadium: over the pitch's middle, at the rim of its stands). A kind not listed has its main thing over the
       plot's middle (the lighthouse, the clock tower, the windmill's cap, the torii, the tower, the fountain, the heart, the zoo, the lookout). The Ferris wheel:
       the top of its rim, which stays where it is while the wheel turns */
    const AMAIN={hall:[-.36,-.62],hospital:[-.36,-.53],school:[0,-.56],park:[-.46,-.34],stage:[0,-.62],stadium:[0,-.08,.37],library:[0,-.41],newtown:[-.5,-.5],castle:[0,-.24],temple:[0,-.44],station:[0,.3],onsen:[0,-.45],farm:[-.65,.54]},
      MOVES=['person','rvCar','tree','train','gond','mill','sp','bird','boat','swing','flag'],SZ=new WeakMap();
    /* a part a pin may stand on: solid, still (no part of MOVES), not see-through, not an instanced plant or lamp, not thin (a pole, a mast, a finial: under 6 cm across) */
    const still=o=>{if(!solid(o)||o.isInstancedMesh||o.material&&o.material.transparent&&o.material.opacity<.3)return false;for(let q=o;q&&q!==world;q=q.parent)if(MOVES.some(k=>q.userData[k]))return false;
      let s=SZ.get(o);if(!s){s=new THREE.Box3().setFromObject(o).getSize(new THREE.Vector3()).divide(world.getWorldScale(V));SZ.set(o,s)}return s.x>=.06||s.z>=.06};
    const lmPin=c=>{let q=null;return ()=>{if(!q){const r=c.o.ref,S=r.S||2,N=town.lay.N,cx=r.gi-1-N/2+S/2,cz=r.gj-1-N/2+S/2,s=AMAIN[r.lm==='zoo'&&town.fx.has('small')?'farm':r.lm]||[0,0];world.updateMatrixWorld(true);
        const g=world.children.find(o=>o.userData.rvLm&&Math.abs(o.position.x-cx)<.01&&Math.abs(o.position.z-cz)<.01);let wh=null;if(r.lm==='wheel'&&g)g.traverse(o=>{if(o.userData.gond)wh=o});
        if(wh){let R=0;wh.traverse(m=>{const p=m.geometry&&m.geometry.type==='TorusGeometry'&&m.geometry.parameters;if(p)R=Math.max(R,p.radius+p.tube)});q=world.worldToLocal(wh.getWorldPosition(new THREE.Vector3())).add(F.set(0,R+.01,0))}
        else{q=new THREE.Vector3(s[0],s[2]||0,s[1]);if(g)q.applyMatrix4(g.matrix);else q.set(cx+s[0],0,cz+s[1]);
          if(s[2]===undefined){ray.set(world.localToWorld(V.set(q.x,60,q.z)),DN);ray.far=200;ray.camera=camera;const h=ray.intersectObject(world,true).find(i=>still(i.object));q.y=(h?world.worldToLocal(h.point.clone()).y:c.e*.3)+.01}}}
      return world.localToWorld(W.copy(q))}};
    /* [guidepin3] a cell of trees (an orchard's, a bamboo grove's): the top of the tallest crown on it. A town tree stands where its lot puts it (o.tr, toward the
       lot's edges: the lot's middle is often bare lawn, or under a neighbour's eaves), so the pin goes on its trunk's line; elsewhere the highest of a grid over the cell.
       The cell is one with the most cells of its kind around it (inside the wood, not at its edge beside a house, whose roof would take the pin) */
    const atTop=cs=>{const K=new Set(cs.map(c=>c.i+','+c.j)),nb=c=>{let k=0;for(let a=-1;a<2;a++)for(let d=-1;d<2;d++)k+=K.has((c.i+a)+','+(c.j+d));return k},m=Math.max(0,...cs.map(nb)),c=rep(cs.filter(c=>nb(c)===m));if(!c)return null;const n=town.lay.N,x0=c.i-n/2,z0=c.j-n/2,S=c.o&&c.o.tr?c.o.tr.map(t=>[t.u,t.v]):[];
      if(!S.length)for(let a=.15;a<.9;a+=.175)for(let d=.15;d<.9;d+=.175)S.push([a,d]);let b=null;for(const [a,d] of S){const y=topAt(x0+a,z0+d,-9);if(!b||y>b[1])b=[x0+a,y,z0+d]}
      return fixed([b[0],Math.max(b[1],c.e*.3)+.03,b[2]])};
    /* [guidepin3] one of a kind of things that move (birds, boats): the one followed; when it leaves the view, the one in view nearest the stage's middle. at(o): its point in the world */
    const follow=(b,at,o0)=>{let cur=o0||b[0];const on=o=>{if(!o.visible)return null;const q=proj(at(o));return q&&q.in?q:null};
      return ()=>{if(!on(cur)){let bd=1e9;for(const o of b){const q=on(o);if(q){const d=Math.hypot(q.x-q.w/2,q.y-q.h/2);if(d<bd){bd=d;cur=o}}}}return at(cur)}};
""")
    t = rep(t, "const bird=()=>{const b=[];world.traverse(o=>{if(o.userData.bird)b.push(o)});return b.length?mv(()=>world.localToWorld(W.copy(b[0].position))):null};",
            "const bird=()=>{const b=[];world.traverse(o=>{if(o.userData.bird)b.push(o)});return b.length?mv(follow(b,o=>o.getWorldPosition(W))):null};\n"
            "      /* [guidepin3] the boats on the sea: a boat at its middle (on its sail), the one nearest the boats' middle cell first */\n"
            "      const boat=()=>{const n=Lay.N,b=[];world.updateMatrixWorld(true);world.traverse(o=>{if(o.userData.boat&&o.visible&&Lay.C[Math.floor(o.position.x+n/2)]?.[Math.floor(o.position.z+n/2)]?.t==='sea')b.push(o)});if(!b.length)return null;\n"
            "        const M=new Map(b.map(o=>[o,o.worldToLocal(new THREE.Box3().setFromObject(o).getCenter(new THREE.Vector3()))])),c=rep(cells(c=>c.o&&c.o.k==='boat')),d=o=>c?Math.hypot(o.position.x-(c.i-n/2+.5),o.position.z-(c.j-n/2+.5)):0;\n"
            "        return follow(b,o=>o.localToWorld(W.copy(M.get(o))),b.reduce((a,o)=>d(o)<d(a)?o:a))};")
    t = rep(t, "if(e.lm){const c=all.find(c=>c.o&&c.o.k==='lm'&&c.o.ref&&c.o.ref.lm===e.lm);if(c)return lmTop(c)}",
            "if(e.lm){const c=all.find(c=>c.o&&c.o.k==='lm'&&c.o.ref&&c.o.ref.lm===e.lm);if(c)return lmPin(c)}")
    t = rep(t, "if(f.includes('boats'))return at(cells(c=>c.o&&c.o.k==='boat'),1)||at(cells(c=>c.t==='sea'),1);",
            "if(f.includes('boats'))return boat()||at(cells(c=>c.t==='sea'),1);")
    t = rep(t, "if(f.includes('orchard'))return at(cells(c=>c.o&&c.o.k==='orc'))||mid();", "if(f.includes('orchard'))return atTop(cells(c=>c.o&&c.o.k==='orc'))||mid();")
    t = rep(t, "if(f.includes('bamboo'))return at(cells(c=>c.o&&c.o.k==='bam'))||mid();", "if(f.includes('bamboo'))return atTop(cells(c=>c.o&&c.o.k==='bam'))||mid();")
    t = rep(t, "if(f.includes('forest'))return at(cells(c=>c.o&&c.o.k==='t'))||mid();", "if(f.includes('forest'))return atTop(cells(c=>c.o&&c.o.k==='t'))||mid();")
    t = rep(t, "if(e.season||f.includes('snow'))return at(cells(c=>c.o&&c.o.k==='t'))||mid();", "if(e.season||f.includes('snow'))return atTop(cells(c=>c.o&&c.o.k==='t'))||mid();")
    # taps: a landmark's own card has the same pin; the old picks (the largest part, the group nearest the plot's middle) go
    t = rep(t, "A landmark's own card: its main thing (the largest solid part, with what stands on it: the fountain, the building), the top over its middle; a part told apart",
            "A landmark's own card: its pin (lmPin), wherever it is tapped; a part told apart")
    t = rep(t, """    /* a landmark's main thing: the largest solid part (not the ground of its plot, not a lamp or a bench), with all that stands within it */
    function aimMain(top){const L=lmMeshes(top),A=new THREE.Box3();L.forEach(e=>A.union(e.b));const S=A.getSize(new THREE.Vector3());let best=null,bv=0;
      const st=L.filter(e=>!e.mov&&!(e.s.x>.7*S.x&&e.s.z>.7*S.z));st.forEach(e=>{if(e.s.y<.03)return;const v=e.s.x*e.s.y*e.s.z;if(v>bv){bv=v;best=e}});if(!best)return null;
      const bx=best.b,sel=st.filter(e=>e.b.min.x>bx.min.x-.03&&e.b.max.x<bx.max.x+.03&&e.b.min.z>bx.min.z-.03&&e.b.max.z<bx.max.z+.03);return aimOn(sel)}
    /* the landmark group a cell of the layout belongs to (the one nearest its plot's middle) */
    function lmGroup(c){const r=c.o.ref,S=r.S||2,N=TT?TT.lay.N:town.lay.N,x=r.gi-1-N/2+S/2,z=r.gj-1-N/2+S/2;let g=null,d=S*.75;
      world.children.forEach(o=>{if(!o.userData.rvLm)return;const p=o.position,e=Math.hypot(p.x-x,p.z-z);if(e<d){d=e;g=o}});return g}
""", """    /* the landmark cell whose plot holds a point of the island (x, z), or undefined */
    const lmCellAt=(T,p)=>{const N=T.lay.N,ii=Math.floor(p.x+N/2),jj=Math.floor(p.z+N/2);return T.lay.all.find(q=>q.o&&q.o.k==='lm'&&q.o.ref&&(()=>{const r=q.o.ref,S=r.S||2;return ii>=r.gi-1&&ii<r.gi-1+S&&jj>=r.gj-1&&jj<r.gj-1+S})())};
""")
    t = rep(t, """      if(top&&top.userData.rvLm){const L=lmMeshes(top),pr=APART[k];
        if(pr){const sel=L.filter(e=>pr(e.l)),sub=sel.filter(e=>inXZ(e,lp.x,lp.z,.005));f=sub.length?aimOn(sub,lp.x,lp.z):aimOn(sel)}
        else if(!AFLAT.has(k)&&!/^(tree|snow|forest|bench|lamp|person|flowers)$/.test(k))f=aimMain(top);
        if(f)return {k,pt:f}}""", """      {const c=lmCellAt(T,lp);if(c&&(k===c.o.ref.lm||k==='farm'))return {k,pt:lmPin(c)}}
      if(top&&top.userData.rvLm&&APART[k]){const pr=APART[k],sel=lmMeshes(top).filter(e=>pr(e.l)),sub=sel.filter(e=>inXZ(e,lp.x,lp.z,.005));f=sub.length?aimOn(sub,lp.x,lp.z):aimOn(sel);
        if(f)return {k,pt:f}}""")
    t = rep(t, "const lm=Lay.all.find(q=>q.o&&q.o.k==='lm'&&q.o.ref&&(()=>{const r=q.o.ref,S=r.S||2;return ii>=r.gi-1&&ii<r.gi-1+S&&jj>=r.gj-1&&jj<r.gj-1+S})());",
            "const lm=lmCellAt(T,p);")
    t = rep(t, "S=r.S||2,x=r.gi-1-n/2+S/2,z=r.gj-1-n/2+S/2,pt=lmTop(c),q=pt();", "S=r.S||2,x=r.gi-1-n/2+S/2,z=r.gj-1-n/2+S/2,pt=lmPin(c),q=pt();")
    # ---- the card stands on its pin
    t = rep(t, "card={k,el,pt,chip,sky:!pt||sky,show:1,bb:pt&&pt.bb||null};", "card={k,el,pt,chip,sky:!pt||sky,show:1};")
    t = rep(t, """    /* a card at its thing: above it, or below it when there is more room there, never over it (it may pass over the name card for the while it is open);
       its text box gets the height left on that side and scrolls if it needs more */
    function pin(q){const d=card.el,ib=d.firstChild;if(!q){d.style.visibility='hidden';card.vis=0;svg.innerHTML='';return}
      const w=cvs.clientWidth,h=cvs.clientHeight,G=w<600?10:12,BB=card.bb&&card.bb(),R=BB?scrRect(BB):null,up=(R?Math.min(q.y,R.t):q.y)-G-6,dw=h-(R?Math.max(q.y,R.b):q.y)-G-6;ib.style.maxHeight='';const bh0=d.offsetHeight,dn=card.low||bh0>up&&dw>up;const yb=dn&&R?Math.max(q.y,Math.min(h-8,R.b)):q.y;
      ib.style.maxHeight=Math.max(60,Math.min(dn?dw:up,330))+'px';const bw=d.offsetWidth,bh=d.offsetHeight,x=Math.min(w-6-bw,Math.max(6,q.x-bw/2)),y=card.low?h-6-bh:dn?yb+G:(R?Math.min(q.y,R.t):q.y)-G-bh;""",
            """    /* [guidepin3] a card on its pin, as a map app's bubble stands on its pin: right above it, the tail's tip on the pin (below it, tail up, when there is more room
       there; it may pass over the name card for the while it is open). A card set beside its thing (sd: the mountain's stop) stands right or left of the pin, the tail
       out of its side, where it fits. Its text box gets the height left on that side and scrolls if it needs more */
    function pin(q){const d=card.el,ib=d.firstChild;if(!q){d.style.visibility='hidden';card.vis=0;svg.innerHTML='';return}
      const w=cvs.clientWidth,h=cvs.clientHeight,G=w<600?10:12,up=q.y-G-6,dw=h-q.y-G-6;ib.style.maxHeight='';const bw0=d.offsetWidth,bh0=d.offsetHeight,
        sd=card.sd?(w-q.x-G-6>=bw0&&w-q.x>=q.x?'rt':q.x-G-6>=bw0?'lf':w-q.x-G-6>=bw0?'rt':''):'',dn=!sd&&bh0>up&&dw>up;
      ib.style.maxHeight=Math.max(60,Math.min(sd?h-12:dn?dw:up,330))+'px';const bw=d.offsetWidth,bh=d.offsetHeight,
        x=sd==='rt'?q.x+G:sd==='lf'?q.x-G-bw:Math.min(w-6-bw,Math.max(6,q.x-bw/2)),y=sd?Math.min(h-6-bh,Math.max(6,q.y-bh/2)):dn?q.y+G:q.y-G-bh;""")
    t = rep(t, "const tx=Math.min(bw-18,Math.max(18,q.x-x));d.style.setProperty('--tx',tx.toFixed(1)+'px');d.classList.toggle('dn',dn);\n      svg.innerHTML=`<circle",
            "const tx=Math.min(bw-18,Math.max(18,q.x-x));d.style.setProperty('--tx',tx.toFixed(1)+'px');d.classList.toggle('dn',dn);\n"
            "      d.style.setProperty('--ty',Math.min(bh-16,Math.max(16,q.y-y)).toFixed(1)+'px');d.classList.toggle('rt',sd==='rt');d.classList.toggle('lf',sd==='lf');\n      svg.innerHTML=`<circle")
    # a card beside its pin: the tail out of its side
    t = rep(t, ".cob.dn{transform-origin:var(--tx,50%) 0}.cob.dn::after{top:auto;bottom:100%;border-top:0;border-bottom:7px solid #fffaf2}",
            ".cob.dn{transform-origin:var(--tx,50%) 0}.cob.dn::after{top:auto;bottom:100%;border-top:0;border-bottom:7px solid #fffaf2}"
            ".cob.rt{transform-origin:0 var(--ty,50%)}.cob.lf{transform-origin:100% var(--ty,50%)}.cob.rt::after,.cob.lf::after{top:var(--ty,50%);margin:-7px 0 0;border:7px solid transparent}"
            ".cob.rt::after{left:auto;right:100%;border-right-color:#fffaf2;border-left:0}.cob.lf::after{left:100%;border-left-color:#fffaf2;border-right:0}")
    # ---- the tour: a landmark's stop points at its pin; no card set low
    t = rep(t, "if(!best)return null;/* the card's point: the landmark's top as seen from there */rectOf(B,best.P);let A=B[0],ay=-1e9;for(const p of B){const y=E.copy(p).project(cam).y;if(y>ay){ay=y;A=p}}\n      return {it,P:best.P,g:2100,pt:()=>W.copy(A)}};",
            "if(!best)return null;/* [guidepin3] its card stands on its pin, as anywhere */return {it,P:best.P,g:2100,pt:lmPin(c)}};")
    t = rep(t, "it is seen whole from the front (the town's side), from a little farther, and its card stands low on the stage under it (low) */",
            "it is seen whole from the front (the town's side), from a little farther, and its card stands beside its top (sd), so it hides neither the top nor the slopes */")
    t = rep(t, "return Math.max(Math.abs(P.x),Math.abs(P.z))<m?{it,P,g:2100}:{it,P:{...pose(it,P0,-.6),r:P0.r*.85},g:2100,low:1}};",
            "return Math.max(Math.abs(P.x),Math.abs(P.z))<m?{it,P,g:2100}:{it,P:{...pose(it,P0,-.6),r:P0.r*.85},g:2100,sd:1}};")
    t = rep(t, "openCard(it.k,it.sky?null:s.pt||it.pt,null,it.sky);if(card&&s.low){card.low=1;tplace()}tour.hold=", "openCard(it.k,it.sky?null:s.pt||it.pt,null,it.sky);if(card&&s.sd){card.sd=1;tplace()}tour.hold=")
    # [guidepin3] the tour's glide: no going up and down. The eye's line to the point it looks at must clear the ground; where it would not, each frame
    # (clearSight) lifts the eye just for that frame. A glide whose turn swept that line across the mountain was lifted for a few frames and dropped again
    # (the 「がたつき」 going to the station or the wheel), and a planned rise and fall over it was still an up and a down. Now a glide goes straight from its
    # start view to its end view, as they are drawn (each lifted over the ground where clearSight lifts it): the height the eye looks at, the eye's height
    # over it and its distance out from it each change one way, so the eye rises or sinks, and the view tilts, one way all through the glide; the mountain
    # may pass in front of the eye for a moment, and clearSight leaves the glide be. Its stops are the same.
    t = rep(t, "  const clearSight=()=>{const t=controls.target,o=camera.position.clone().sub(t),{y0,k,hit}=losAt(t,o);if(!hit)return false;\n"
               "    const d=o.length(),a=y0-t.y,ph=THREE.MathUtils.clamp(Math.acos(Math.min(1,a/(d*Math.hypot(1,k))))-Math.atan(k),.05,Math.acos(o.y/d)),th=Math.atan2(o.x,o.z);\n",
            "  /* sightPh: the slant (polar angle) that clears it for the point t and the eye t+o, or null when the eye sees t already */\n"
            "  const sightPh=(t,o)=>{const {y0,k,hit}=losAt(t,o);if(!hit)return null;const d=o.length();return THREE.MathUtils.clamp(Math.acos(Math.min(1,(y0-t.y)/(d*Math.hypot(1,k))))-Math.atan(k),.05,Math.acos(o.y/d))};\n"
            "  const clearSight=()=>{const t=controls.target,o=camera.position.clone().sub(t),ph=sightPh(t,o);if(ph===null)return false;\n"
            "    const d=o.length(),th=Math.atan2(o.x,o.z);\n")
    t = rep(t, "if(!RV){const moved=clearSight(),lift=", "if(!RV){const moved=!(R3.co&&R3.co.glides())&&clearSight(),lift=")
    t = rep(t, """    /* the view a share u (eased) of the way from a to b; set each frame right after the controls (the app keeps the height it looks at, as for any zoom;
       ey: that height for the view's distance and slant, set at once) */
    const glide=(a,b,u,ey)=>{const c={x:a.x+(b.x-a.x)*u,z:a.z+(b.z-a.z)*u,r:a.r+(b.r-a.r)*u,ph:a.ph+(b.ph-a.ph)*u,th:a.th+wrap(b.th-a.th)*u};
      controls.target.x=c.x;controls.target.z=c.z;if(ey)controls.target.y=ey(c.r,c.ph);S1.set(c.r,c.ph,c.th);camera.position.copy(controls.target).add(O.setFromSpherical(S1));camera.lookAt(controls.target)};""",
            """    /* the view a share u (eased) of the way from a to b; set each frame right after the controls (ey: the height the app looks at for a view's distance and slant).
       [guidepin3] a view as it is drawn (vw): the height it looks at (y), the eye's height over that point (h) and its distance out from it (w), lifted over the ground
       as clearSight lifts it. Each goes straight from a's to b's, so the eye's height and the view's tilt change one way all through the glide (no rise and fall);
       the point's place and the turn as before. While it glides clearSight leaves it be (glides): the mountain may pass in front for a moment */
    const vw=(P,ey)=>{const t=new THREE.Vector3(P.x,ey?ey(P.r,P.ph):controls.target.y,P.z),o=new THREE.Vector3().setFromSpherical(S1.set(P.r,P.ph,P.th)),ph=sightPh(t,o)??P.ph;return {y:t.y,h:P.r*Math.cos(ph),w:P.r*Math.sin(ph)}};
    const glide=(a,b,u,ey)=>{const A=vw(a,ey),B=vw(b,ey),th=a.th+wrap(b.th-a.th)*u,w=A.w+(B.w-A.w)*u;
      controls.target.set(a.x+(b.x-a.x)*u,A.y+(B.y-A.y)*u,a.z+(b.z-a.z)*u);camera.position.set(controls.target.x+w*Math.sin(th),controls.target.y+A.h+(B.h-A.h)*u,controls.target.z+w*Math.cos(th));camera.lookAt(controls.target)};""")
    t = rep(t, "if(!tour.rm)glide(tour.a,s.P,u,eyeY);", "tour.u=u;if(!tour.rm)glide(tour.a,s.P,u,eyeY);")
    # its ease: the cubic in and out turned from full speeding up to full slowing down in one frame at the glide's middle (a jolt); the quintic
    # (smootherstep) speeds up and slows down with no jolt anywhere
    t = rep(t, "const ease=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,wrap=", "const ease=x=>x*x*x*(x*(x*6-15)+10)/* [guidepin3] smootherstep: no jolt at the middle */,wrap=")
    t = rep(t, "return {go,stop,place:tplace,tick,list}})();", "return {go,stop,place:tplace,tick,list,glides:()=>!!tour&&!tour.rm&&tour.u<1}})();")
    for gone in ('lmTop', 'aimMain', 'lmGroup', 'card.bb', 'card.low', 's.low', 'low:1', 'ln.push', '<line'):
        if gone in t:
            sys.exit('left over: ' + gone)
    return t

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--src', default=MAIN)
    p.add_argument('-o')
    p.add_argument('--check', action='store_true')
    a = p.parse_args()
    t = open(a.src, encoding='utf-8').read()
    if a.check:
        apply(t)
        print('check ok')
        sys.exit(0)
    if not a.o:
        sys.exit('refusing: give -o OUT')
    o = os.path.realpath(a.o)
    if o == os.path.realpath(TOWN) or o.startswith(os.path.realpath(TOWN) + os.sep):
        sys.exit('refusing: never write inside %s' % TOWN)
    open(o, 'w', encoding='utf-8').write(apply(t))
    print('wrote', o)
