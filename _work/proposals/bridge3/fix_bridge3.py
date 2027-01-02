#!/usr/bin/env python3
"""[bridge3] livelier ways for the bridge of a two-person town (two districts either side of the river) to come together after the reveal.

Builds on fix_bridgefit.py (its common() staging, imported, not copied): the bridge waits hidden until the town has come down, its abutments
stay, cars wait at the bridge's end until it is done (R3.brShut) and none starts on it, 「できました」 comes after, reduced motion shows the
bridge at once, and at the end (or when a new build stops it) everything is put back exactly as built. Apply this script to the main file
on its own (not on top of fix_bridgefit.py or fix_bridgefit2.py: the variants of the three scripts are alternatives).
On top of that staging this script splits the bridge into four tags (RVBR the deck with its footway and kerb, RVBK the railing, RVBN the
newel posts with their lamps, RVBA the arch body) and lets each show last as long as it needs (per run: e.D). The camera never moves.

  v5 クレーン船で (起重機船による架設): the arches rise out of the river; a floating crane on each side of the bridge (or two, or one, on one
     side, wherever open river leaves room) pops up and swings the deck in, piece after piece from both banks inward: each piece appears on
     the hook high over its place, is lowered and sets down with a little ぽよん and a puff of dust, the hook rises and the jib slews on to
     the next; the middle piece goes in last with sparkles, the cars start, and the cranes raise their jibs and pop away.
  v6 はね橋 (跳開橋の閉合, 勝鬨橋): the arches stand from the start; the two leaves of the deck pop up standing upright on their hinges at
     the banks, sway, and swing down together, gathering speed, to meet in the middle with a clunk, two small rebounds and a puff of dust;
     the cars start, and the railing and the newel posts spring up along the deck from both ends to the middle.
  v7 船が運んでくる (大ブロック一括架設): the arches rise out of the river; a floating crane comes up the river (where the river runs
     straight enough; else it pops up in place) with the whole deck hanging from its jib, already strung with a red ribbon between the newel
     posts at each end, turning into line as it comes; it lowers the deck onto the arches (ぽよん, dust at the ends), the hook rises, the
     ribbons are cut and drop away, confetti bursts from both ends, the cars start, and the crane backs away and pops away.
  v8 空から落ちてくる (町のぽよんと同じ落ち方): the finished bridge falls from the sky as the town's own pieces do (the reveal's own drop
     curve, twice as high): a soft shadow grows on the water first, the bridge lands with the same squash and hop, dust puffs at both ends,
     wave rings spread on the river beside it, and the waiting cars start across.
Where no open river is found for a crane (a railway or something standing beside the bridge), its pieces drop from the sky as in v8.

usage: fix_bridge3.py --variant 5|6|7|8 --src IN -o OUT  |  --check --src IN   (OUT is required and may never be inside /home/user/name-town/)"""
import argparse, os, sys
sys.path.insert(0, '/home/user/proposals/bridgefit')
import fix_bridgefit as F
APP = '/home/user/name-town'

# ---- the tags, on top of fix_bridgefit's (these anchors are found in the text after common() has been applied) ----
TAGS = [
    ("const RVSN=65535,RVGR=65534,RVBR=65533;", "const RVSN=65535,RVGR=65534,RVBR=65533,RVBK=65532,RVBN=65531,RVBA=65530;"),
    ("RVBR = the bridge joining a two-person town's districts (fits into place after the reveal) */",
     "RVBR = the bridge joining a two-person town's districts (fits into place after the reveal): its deck, footway and kerb; RVBK its railing, RVBN its newel posts with their lamps, RVBA its arch body */"),
    ("if(CV.body==='arch'){", "RVT=T.two?RVBA:1;if(CV.body==='arch'){"),
    ("          [-1,1].forEach(s=>{\n            /* 親柱 (the newel", "          [-1,1].forEach(s=>{RVT=T.two?RVBR:1;\n            /* 親柱 (the newel"),
    ("            /* the railing stands on the kerb:", "            RVT=T.two?RVBK:1;/* the railing stands on the kerb:"),
    ("            /* 親柱, standing on the kerb and the footway */", "            RVT=T.two?RVBN:1;/* 親柱, standing on the kerb and the footway */"),
    ("it.c.tg===1||it.c.tg===RVBR:", "it.c.tg===1||it.c.tg>=RVBA&&it.c.tg<=RVBR:"),
    ("br:BR,fx:FX,", "br:BR,fx:FX,brR:BRR,brD:BRR.reduce((d,e)=>Math.max(d,e.D),0),"),
    ("if(RV.t<DUR+(RV.M.br.length?BFD:0)){", "if(RV.t<DUR+RV.M.brD){"),
]

# ---- the gathering, in pieces: each variant takes the helpers it uses ----
GATHER = """    /* [bridge3] the bridge joining a two-person town's districts (tags RVBR, RVBK, RVBN, RVBA) does not drop with the town: it waits hidden until the town has come
       down, then this variant's show puts it in place (brMove). Per run of bridge cells (BRR) its triangles are listed with their tag, where they lie along the road
       (u from the run's start; u0..u1 the stretch a triangle covers), across it (a from the road's axis) and their height (y the middle, y1 the top); the lamps' light
       pool on the deck (rvBr) goes with them (w). They are then gathered under pivots of their own (BR); a pivot holding only part of the span is drawn with copies of
       its materials whose clipping planes cut it exactly at its ends, and they move with it. Everything made here is thrown away at the end (temps, FX) */
    const BR=[],BRR=[],FX=[];{const v=new THREE.Vector3(),P=new THREE.Vector3(),cellAt=(x,z)=>rvL.C[Math.floor(x+N/2)]?.[Math.floor(z+N/2)],runs=new Map(),
        run=q=>{const r=q._br;let e=runs.get(r);if(!e){runs.set(r,e={al:r.al,s0:r.s0,L:r.L,c:(r.al?q.j:q.i)-N/2+.5,T:[],w:[],P:[]});BRR.push(e)}return e};
      items.forEach(it=>{const tg=it.c?.tg;if(!(tg>=RVBA&&tg<=RVBR))return;const b=it.bb,q=cellAt((b.min.x+b.max.x)/2,(b.min.z+b.max.z)/2);if(!q?._br)return;it.c.moved=1;
        const e=run(q),o=it.o,ps=o.geometry.attributes.position,ix=o.geometry.index?.array,id=o.matrix.equals(new THREE.Matrix4());
        for(const t of it.c.tris){v.set(0,0,0);let u0=1e9,u1=-1e9,y1=-1e9;for(let k=0;k<3;k++){P.fromBufferAttribute(ps,ix?ix[t*3+k]:t*3+k);if(!id)P.applyMatrix4(o.matrix);v.add(P);
            const u=(e.al?P.x:P.z)-e.s0;u0=Math.min(u0,u);u1=Math.max(u1,u);y1=Math.max(y1,P.y)}
          v.divideScalar(3);e.T.push({o,t,tg,u:(e.al?v.x:v.z)-e.s0,u0,u1,y:v.y,y1,a:e.al?v.z-e.c:e.c-v.x})}});
      brW.forEach(o=>{const q=cellAt(o.position.x,o.position.z);if(!q?._br)return;wholes.add(o);const e=run(q);e.w.push({o,u:(e.al?o.position.x:o.position.z)-e.s0})});
      /* a point (or with d a direction) of a run's own frame, u along the road, y up, a across it, in the town */
      const at=(e,u,y,a,d)=>e.al?new THREE.Vector3((d?0:e.s0)+u,y,(d?0:e.c)+a):new THREE.Vector3((d?0:e.c)-a,y,(d?0:e.s0)+u),
        /* the carriageway's top at u, and the lowest middle of the listed triangles (a piece's foot) */
        top=(e,u)=>e.T.reduce((m,x)=>x.tg===RVBR&&Math.abs(x.a)<.3&&Math.abs(x.u-u)<.08?Math.max(m,x.y1):m,-9),foot=T=>T.reduce((m,x)=>Math.min(m,x.y),9),
        /* a pivot holding the listed triangles and whole meshes; lo / hi (null: the run's end) clip it there */
        piv=(e,T,ws=[],lo=null,hi=null)=>{const pv=new THREE.Group();pv.matrixAutoUpdate=false;pv.visible=false;pv.name='rvBridge';W.add(pv);temps.push(pv);
          const g={pv,T,cp:[],lp:[]},by=new Map(),cm=new Map();
          [[lo,1],[hi,-1]].forEach(([u,s])=>{if(u===null)return;g.lp.push(new THREE.Plane().setFromNormalAndCoplanarPoint(at(e,s,0,0,1),at(e,u,0,0)));g.cp.push(new THREE.Plane())});
          T.forEach(x=>{let l=by.get(x.o);if(!l)by.set(x.o,l=[]);l.push(x.t)});
          by.forEach((tr,o)=>{const m=twin(o,subGeo(o.geometry,tr));if(g.cp.length){let mt=cm.get(o.material);if(!mt){mt=o.material.clone();mt.onBeforeCompile=o.material.onBeforeCompile;
              mt.customProgramCacheKey=o.material.customProgramCacheKey;mt.clippingPlanes=g.cp;mt.clipShadows=true;FX.push(mt);cm.set(o.material,mt)}m.material=mt}pv.add(m)});
          ws.forEach(o=>pv.add(o));BR.push(g);return g},
        tex=draw=>{const cv=document.createElement('canvas');cv.width=cv.height=64;draw(cv.getContext('2d'));const t=new THREE.CanvasTexture(cv);FX.push(t);return t},
        puffT=tex(x=>{const gr=x.createRadialGradient(32,32,0,32,32,32);gr.addColorStop(0,'rgba(255,252,244,.95)');gr.addColorStop(.5,'rgba(240,232,214,.6)');gr.addColorStop(1,'rgba(232,222,200,0)');x.fillStyle=gr;x.fillRect(0,0,64,64)}),
        /* a sprite shown from t0 for d s, moving from p by v (eased), growing from s0 to s1 and fading */
        spr=(e,map,p,v,t0,d,s0,s1)=>{const m=new THREE.SpriteMaterial({map,transparent:true,depthWrite:false,opacity:0});FX.push(m);const s=new THREE.Sprite(m);s.visible=false;W.add(s);temps.push(s);e.P.push({s,p,v,t0,d,s0,s1})},
        /* a ring of n dust puffs of size r round (u,y,a) at t0 */
        puff=(e,u,y,a,t0,n,r)=>{for(let k=0;k<n;k++){const q=k/n*Math.PI*2+u+a;spr(e,puffT,at(e,u+Math.cos(q)*r*.3,y,a+Math.sin(q)*r*.3),at(e,Math.cos(q)*r,.05+.04*(k%2),Math.sin(q)*r,1),t0+.03*(k%3),.6,r,r*2.4)}}@HELPERS@;
@MAKE@
      if(BR.length)R3.brShut=true}
"""

# helpers only some variants use
PART = """,
        /* the stretch lo..hi of the span (null: from or to the run's end), without the arch body: its triangles and its light pools */
        part=(e,lo,hi)=>[e.T.filter(x=>x.tg!==RVBA&&x.u1>(lo===null?-9:lo)+1e-4&&x.u0<(hi===null?9:hi)-1e-4),e.w.filter(x=>(lo===null||x.u>=lo)&&(hi===null||x.u<hi)).map(x=>x.o)]"""
MAT = """,
        mat=c=>{const m=new THREE.MeshStandardMaterial({color:c,roughness:.7,metalness:0,flatShading:true});FX.push(m);return m},geo=g=>{FX.push(g);return g},
        /* a group in a run's own frame: its children are placed in (u,y,a) */
        runFrame=e=>{const g=new THREE.Group();g.position.copy(at(e,0,0,0));g.rotation.y=e.al?0:-Math.PI/2;W.add(g);temps.push(g);return g}"""
WET = """,
        /* open river at (u,a): no railway over it and nothing standing in it; a footprint of half sizes hu, ha round (u,a) all on it */
        wet=(e,u,a)=>{const p=at(e,u,0,a),q=cellAt(p.x,p.z);return !!q&&q.t==='river'&&!q.rail&&!q.o},fits=(e,u,a,hu,ha)=>[-1,0,1].every(i=>[-1,0,1].every(j=>wet(e,u+i*hu,a+j*ha)))"""
CRANE = """,
        /* a toy floating crane (起重機船) in frame F with its pontoon's middle at (u,a), its house on the side away from the bridge (s): a red pontoon drawing a little
           water, a yellow house, a luffing jib Lj long slewing on it, a wire and a hook block; aim(H) slews and luffs the jib so the hook hangs at H (a point of the frame) */
        crane=(F,u,a,s,Lj)=>{const g=new THREE.Group(),sl=new THREE.Group(),jb=new THREE.Group(),red=mat('#d4553a'),yel=mat('#f2c14e'),dk=mat('#3b3f46'),iv=new THREE.Matrix4(),one=new THREE.Vector3(1,1,1),
            box=(w,h,d,x,y,z,m,p)=>{const o=new THREE.Mesh(geo(new THREE.BoxGeometry(w,h,d)),m);o.position.set(x,y,z);o.castShadow=true;p.add(o);return o};
          g.position.set(u,0,a);g.visible=false;F.add(g);box(.46,.13,.76,0,.17,0,red,g);box(.26,.2,.26,0,.335,s*.17,yel,g);box(.09,.06,.09,0,.45,s*.17,dk,g);
          sl.position.set(0,.45,s*.17);g.add(sl);sl.add(jb);const j=new THREE.Mesh(geo(new THREE.BoxGeometry(.065,.065,Lj).translate(0,0,Lj/2)),yel);j.castShadow=true;jb.add(j);box(.085,.085,.085,0,0,Lj,dk,jb);
          const w=new THREE.Mesh(geo(new THREE.CylinderGeometry(.008,.008,1,5).translate(0,-.5,0)),dk),hk=box(.07,.07,.07,0,0,0,mat('#e9a92c'),sl);sl.add(w);
          return {g,aim:H=>{const q=H.clone().applyMatrix4(iv.compose(g.position,g.quaternion,one).invert()),du=q.x,da=q.z-s*.17,r=Math.min(Lj*.97,Math.hypot(du,da)),b=Math.acos(r/Lj),ty=Lj*Math.sin(b),hy=q.y-.45;
            sl.rotation.y=Math.atan2(du,da);jb.rotation.x=-b;w.position.set(0,ty,r);w.scale.y=Math.max(.001,ty-hy);hk.position.set(0,hy+.035,r)}}}"""
STAR = """,
        starT=tex(x=>{x.fillStyle='#ffc23a';x.beginPath();for(let k=0;k<8;k++){const a=k*Math.PI/4,r=k%2?7:31;x.lineTo(32+Math.cos(a)*r,32+Math.sin(a)*r)}x.fill();const gr=x.createRadialGradient(32,32,0,32,32,10);gr.addColorStop(0,'#fffdf2');gr.addColorStop(1,'rgba(255,240,190,0)');x.fillStyle=gr;x.fillRect(0,0,64,64)})"""

# the arches rising out of the river (v5, v7)
RISE = """        e.A=piv(e,e.T.filter(x=>x.tg===RVBA));e.A.h=e.T.reduce((h,x)=>x.tg===RVBA?Math.max(h,x.y1):h,-9)+.2;"""

MAKE = {}
MAKE[5] = """      /* [bridge3] v5 クレーン船で: per run the arch body (A, rises out of the river) and the deck in S pieces (S, each with its railing, newels and pools); the cranes'
         pontoons go where open river leaves room beside the bridge, one each side if it can. Each crane takes the pieces on its own side of the middle, from the bank
         inward, a pick every second (the second crane .35 s later); the middle piece is the first crane's last. With no room for a crane the pieces drop from the sky */
      BRR.forEach(e=>{const L=e.L,S=2*Math.ceil(L/2)+1,sl=L/S,F=runFrame(e);
""" + RISE + """
        e.S=[];for(let k=0;k<S;k++){const lo=k?k*sl:null,hi=k<S-1?(k+1)*sl:null,[T,ws]=part(e,lo,hi),g=piv(e,T,ws,lo,hi);g.u=(k+.5)*sl;g.f=foot(T);g.H=at(e,g.u,top(e,g.u)+.1,0);g.h=new THREE.Vector3(g.u,g.H.y,0);e.S.push(g)}
        const spot=(s,w)=>{let b=null;for(let u=.25;u<=L-.25+1e-6;u+=.05)if(fits(e,u,s*1.05,.26,.41)&&(b===null||Math.abs(u-w)<Math.abs(b-w)))b=u;return b===null?null:{s,u:b}};
        let C=[spot(-1,L/4),spot(1,3*L/4)];if(!C[0]||!C[1]){const s=C[0]?-1:1,a=spot(s,L/4),b=spot(s,3*L/4);C=a&&b&&b.u-a.u>=.5?[a,b]:[a||b].filter(Boolean)}
        C.sort((p,q)=>p.u-q.u);C.forEach(c=>c.p=[]);
        const ord=[];for(let i=0;i<S;i++)ord.push(i%2?S-1-(i>>1):i>>1);
        ord.forEach((k,i)=>{const g=e.S[k],j=C.length===2&&k>(S-1)/2?1:0,c=C[j];if(c){g.t0=.45+j*.35+c.p.length;c.p.push(g);g.tl=g.t0+.5}else{g.t0=.45+i*.35;g.tl=g.t0+.4}
          puff(e,g.u-sl/2,g.H.y-.06,0,g.tl,4,.13);puff(e,g.u+sl/2,g.H.y-.06,0,g.tl,4,.13)});
        C.forEach(c=>{c.cr=crane(F,c.u,c.s*1.05,c.s,Math.max(2.1,1.4*Math.max(...c.p.map(g=>Math.hypot(g.u-c.u,1.22)))));c.p.forEach((g,i)=>g.n=c.p[i+1])});
        e.C=C;e.J=Math.max(...e.S.map(g=>g.tl));e.D=e.J+(C.length?1:.5);
        for(let k=0;k<6;k++){const q=k/6*Math.PI*2;spr(e,starT,at(e,L/2,e.S[(S-1)/2].H.y+.1,0),at(e,Math.cos(q)*.5,.1,Math.sin(q)*.5,1),e.J,.6,.16,.08)}});"""

MAKE[6] = """      /* [bridge3] v6 はね橋: the arch body stands as built from the start (its pivot shown from the first frame). Per run two leaves (H: the deck with its footway and kerb, each half
         clipped at the middle) hinged at the banks on an axis across the road at the kerb's top over the bridge's end (so no part of a leaf ever swings back over
         the bank), and the railing with the newel posts and their pools in slices along the road (K), each springing up from its own foot */
      BRR.forEach(e=>{const L=e.L,m=L/2;piv(e,e.T.filter(x=>x.tg===RVBA)).pv.visible=true;
        e.H=[-1,1].map(s=>{const u=s<0?0:L,g=piv(e,e.T.filter(x=>x.tg===RVBR&&(s<0?x.u0<m-1e-4:x.u1>m+1e-4)),[],s<0?null:m,s<0?m:null);
          g.s=s;g.P=at(e,u,e.T.reduce((h,x)=>x.tg===RVBR&&Math.abs(x.u-u)<.1?Math.max(h,x.y1):h,-9),0);g.ax=at(e,0,0,1,1);return g});
        const n=Math.max(4,L*4);e.K=[];for(let k=0;k<n;k++){const lo=k?k*L/n:null,hi=k<n-1?(k+1)*L/n:null,T=e.T.filter(x=>(x.tg===RVBK||x.tg===RVBN)&&x.u1>(lo===null?-9:lo)+1e-4&&x.u0<(hi===null?9:hi)-1e-4),
            g=piv(e,T,e.w.filter(x=>(lo===null||x.u>=lo)&&(hi===null||x.u<hi)).map(x=>x.o),lo,hi);g.f=foot(T);g.t0=1.4+.3*Math.min(k+.5,n-k-.5)/(n/2);e.K.push(g)}
        e.J=1.3;e.D=2.15;[-.3,.3].forEach(a=>puff(e,m,top(e,m)+.03,a,1.3,5,.17));[0,L].forEach(u=>puff(e,u,top(e,u)+.03,0,1.3,4,.13))});"""

MAKE[7] = """      /* [bridge3] v7 船が運んでくる: per run the arch body (A, rises out of the river) and the whole deck in one block (B) with a ribbon at each end strung between the
         newel posts' inner faces (3 mm clear of them) and a rosette in its middle; the crane's pontoon goes where open river leaves room beside the bridge and, where
         the river beside it is open all the way, it comes in from .8 further out. Confetti (its own seeded stream, never the town's) bursts from both ribbons */
      BRR.forEach(e=>{const L=e.L,F=runFrame(e),red=mat('#d8432b'),wh=mat('#f6f4ee');
""" + RISE + """
        const [T,ws]=part(e,null,null);e.B=piv(e,T,ws);e.B.f=foot(T);e.B.H=at(e,L/2,top(e,L/2)+.1,0);e.R=[];
        [.045,L-.045].forEach(u=>{const y=top(e,u)+.1;[-1,1].forEach(s=>{const m=new THREE.Mesh(geo(new THREE.BoxGeometry(.008,.024,.417).translate(0,0,-s*.2085)),red);
            m.position.copy(at(e,u,y,s*.417));m.rotation.order='YXZ';m.rotation.y=e.al?0:-Math.PI/2;m.castShadow=true;e.B.pv.add(m);e.R.push({m,s})});
          const ro=new THREE.Mesh(geo(new THREE.SphereGeometry(.03,10,8)),wh);ro.position.copy(at(e,u,y,0));e.B.pv.add(ro);e.R.push({m:ro});
          puff(e,u,y-.08,-.3,2.05,3,.13);puff(e,u,y-.08,.3,2.05,3,.13)});
        let c=null;for(const s of [1,-1])for(const u of [L/2,L/2-.25,L/2+.25,.25,L-.25])if(u>=.25&&u<=L-.25&&fits(e,u,s*1.05,.32,.42)){const run=[...Array(9).keys()].every(k=>fits(e,u,s*(1.05+k*.1),.32,.42));
            if(!c||run&&!c.run)c={s,u,run}}
        if(c){c.a0=c.s*(c.run?1.85:1.05);c.cr=crane(F,c.u,c.a0,c.s,Math.max(2.1,1.6*Math.hypot(L/2-c.u,1.22)))}e.C=c;
        let sd=0x5bd1e995;const rnd=()=>(sd=(sd*1664525+1013904223)>>>0)/4294967296,n=48,CF=new THREE.InstancedMesh(geo(new THREE.PlaneGeometry(.08,.055)),
          new THREE.MeshStandardMaterial({roughness:.6,metalness:0,side:THREE.DoubleSide}),2*n),cc=new THREE.Color();FX.push(CF.material,CF);CF.frustumCulled=false;CF.visible=false;W.add(CF);temps.push(CF);
        e.CF={m:CF,l:[...Array(2*n).keys()].map(i=>{const u=i<n?.045:L-.045,q=rnd()*Math.PI*2,h=.2+.35*rnd();CF.setColorAt(i,cc.set(['#d8432b','#f2c14e','#3fa66b','#f6f4ee','#e98aa6','#f08a3c'][i%6]));
          return {p:at(e,u,top(e,u)+.1,0),v:at(e,Math.cos(q)*h+(i<n?.25:-.25),1.1+.6*rnd(),Math.sin(q)*h,1),ax:new THREE.Vector3(rnd()-.5,rnd()-.5,rnd()-.5).normalize(),w:8+10*rnd()}})};
        e.dir=(u,y,a)=>at(e,u,y,a,1);e.J=c?2.45:1.6;e.D=e.J+1.05});"""

MAKE[8] = """      /* [bridge3] v8 空から落ちてくる: per run the whole bridge (body, deck, railing, newels, pools) in one pivot (G) falling about its foot; a soft shadow on the water under it;
         wave rings on the open river beside each of its cells */
      const shT=tex(x=>{x.filter='blur(5px)';x.fillStyle='#1e2830';x.fillRect(9,9,46,46)}),ringG=new THREE.RingGeometry(.86,1,40).rotateX(-Math.PI/2);FX.push(ringG);
      BRR.forEach(e=>{const L=e.L,F=runFrame(e),T=e.T;e.G=piv(e,T,e.w.map(x=>x.o));e.G.F=at(e,L/2,foot(T),0);
        const sm=new THREE.MeshBasicMaterial({map:shT,transparent:true,depthWrite:false,opacity:0});FX.push(sm);e.sh=new THREE.Mesh(new THREE.PlaneGeometry(L+.3,1.15).rotateX(-Math.PI/2),sm);FX.push(e.sh.geometry);
        e.sh.position.set(L/2,.206,0);e.sh.visible=false;F.add(e.sh);e.R=[];
        [-1,1].forEach(s=>{for(let k=0;k<L;k++)if(wet(e,k+.5,s*.66))[.77,.95].forEach(t0=>{const m=new THREE.Mesh(ringG,new THREE.MeshBasicMaterial({color:'#ffffff',transparent:true,depthWrite:false,opacity:0}));
          FX.push(m.material);m.position.set(k+.5,.208,s*.66);m.visible=false;F.add(m);e.R.push({m,t0})})});
        [0,L].forEach(u=>[-.3,.3].forEach(a=>puff(e,u,top(e,u)+.02,a,.77,4,.15)));e.J=.95;e.D=1.9});"""

HELPERS = {5: PART + MAT + WET + CRANE + STAR, 6: '', 7: PART + MAT + WET + CRANE, 8: MAT + WET}

# ---- the shows ----
MOVE0 = """  /* [bridge3] what every show shares: placing a pivot (its clipping planes follow it), the sprites on their own clocks */
  const TM=new THREE.Matrix4(),place=(M,g,m)=>{g.pv.visible=true;g.pv.matrix.copy(m);g.pv.matrixWorldNeedsUpdate=true;g.lp.forEach((p,i)=>g.cp[i].copy(p).applyMatrix4(TM.multiplyMatrices(M.W.matrixWorld,m)))},
    pfx=(e,tt)=>e.P.forEach(f=>{const q=(tt-f.t0)/f.d,on=q>0&&q<1;f.s.visible=on;if(!on)return;const k=oc(q);f.s.position.copy(f.p).addScaledVector(f.v,k);f.s.scale.setScalar(f.s0+(f.s1-f.s0)*k);f.s.material.opacity=.9*(1-q*q)})"""
# a piece set down on its place with the town's own ぽよん (the drop's squash and hop, the hop scaled by h) about its foot f at the middle of P
SET = """,
    setDown=(M,g,P,f,p,h)=>{const r=drop(.42+.58*p);M.c.makeTranslation(P.x,f+r.y*h,P.z).multiply(M.a.makeScale(r.sx,r.sy,r.sx)).multiply(M.b.makeTranslation(-P.x,-f,-P.z));place(M,g,M.c)},
    /* a crane's wire paid out: from HI over the place to nothing, slow at first */
    pay=s=>HI*(1-(3*s*s-s*s*s)/2),HI=.85,
    rise=(M,e,tt)=>{const g=e.A;M.c.makeTranslation(0,-g.h*(1-oc(cl(tt/.45))),0);place(M,g,M.c)},
    eio=p=>p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2"""
MOVE = {}
MOVE[5] = """;
  /* [bridge3] v5 クレーン船で: the arches rise out of the river (.45 s) while the cranes pop up; a pick: the piece pops up on the hook HI over its place (.1 s), is
     lowered (.4 s), sets down (.25 s, dust), and the hook rises and slews on to the next pick's place (.25 s; the hook is followed in the run's frame). At the middle piece's landing: sparkles, and the cars
     go; .35 s later the cranes raise their jibs and pop away. A piece with no crane drops from the sky as the town's pieces do */
  const brMove=(M,t)=>{const tt=t-DUR;M.brR.forEach(e=>{if(tt<=0)return;R3.brShut=tt<e.J;rise(M,e,tt);
      e.S.forEach(g=>{const q=tt-g.t0,P=g.H;if(q<=0)return;if(!e.C.length){const r=drop(cl(q/.95));M.c.makeTranslation(P.x,g.f+r.y,P.z).multiply(M.a.makeScale(r.sx,r.sy,r.sx)).multiply(M.b.makeTranslation(-P.x,-g.f,-P.z));place(M,g,M.c);return}
        if(q<.1){const s=pop(q/.1);M.c.makeTranslation(P.x,P.y+HI,P.z).multiply(M.a.makeScale(s,s,s)).multiply(M.b.makeTranslation(-P.x,-P.y,-P.z));place(M,g,M.c)}
        else if(q<.5){M.c.makeTranslation(0,pay((q-.1)/.4),0);place(M,g,M.c)}else setDown(M,g,P,g.f,cl((q-.5)/.25),.4)});
      e.C.forEach(c=>{const out=tt-e.J-.35,s=tt<.3?pop(tt/.3):out>.25?1-oc(cl((out-.25)/.3)):1,cr=c.cr;cr.g.visible=s>0;if(s<=0)return;cr.g.scale.setScalar(Math.max(1e-4,s));
        let g=c.p[0];for(const p of c.p)if(tt>=p.t0)g=p;const q=tt-g.t0,H=g.h.clone();
        if(q<.1)H.y+=HI;else if(q<.5)H.y+=pay((q-.1)/.4);else if(q>=.75){const k=eio(cl((q-.75)/.25));H.lerp(g.n?g.n.h:g.h,k).y+=HI*Math.min(1,k*3)}
        if(out>0)H.lerp(new THREE.Vector3(c.u,H.y+.4,c.s*1.22),.5*oc(cl(out/.25)));cr.aim(H)});pfx(e,tt)})};
"""
MOVE[6] = """;
  /* [bridge3] v6 はね橋: the leaves pop up standing on their hinges (.3 s), sway a little, swing down together gathering speed (.6 to 1.3 s), meet with a clunk, dust
     and two small rebounds; the cars go; the railing and newels spring up from both ends to the middle (from 1.4 s, .22 s each) */
  const brMove=(M,t)=>{const tt=t-DUR;M.brR.forEach(e=>{if(tt<=0)return;R3.brShut=tt<e.J;
      const D=Math.PI/2,th=tt<.6?D-.04*Math.sin(Math.max(0,tt-.3)*12):tt<1.3?D*(1-((tt-.6)/.7)**2):tt<1.5?.11*Math.sin(Math.PI*(tt-1.3)/.2):tt<1.62?.03*Math.sin(Math.PI*(tt-1.5)/.12):0,sc=tt<.3?pop(tt/.3):1;
      e.H.forEach(g=>{const P=g.P;M.c.makeTranslation(P.x,P.y,P.z).multiply(M.a.makeRotationAxis(g.ax,-g.s*th)).multiply(M.b.makeScale(sc,sc,sc)).multiply(TM.makeTranslation(-P.x,-P.y,-P.z));place(M,g,M.c)});
      e.K.forEach(g=>{const q=(tt-g.t0)/.22;if(q<=0)return;const k=q>=1?1:pop(q);M.c.makeTranslation(0,g.f,0).multiply(M.a.makeScale(1,Math.max(1e-3,k),1)).multiply(M.b.makeTranslation(0,-g.f,0));place(M,g,M.c)});pfx(e,tt)})};
"""
MOVE[7] = """;
  /* [bridge3] v7 船が運んでくる: the arches rise out of the river (.45 s) while the crane pops up with the deck on its hook HI+.1 over its place; it comes in (.3 to
     1.35 s, turning into line from a slight angle), lowers the deck (1.4 to 1.95 s), sets it down (to 2.2 s, dust at the ends), the hook rises; at the cut (J) the
     ribbons drop and shrink, the rosettes pop away, confetti flies, the cars go; the crane backs off .45 and pops away. With no crane the deck drops from the sky */
  const OB=new THREE.Object3D(),brMove=(M,t)=>{const tt=t-DUR;M.brR.forEach(e=>{if(tt<=0)return;R3.brShut=tt<e.J;rise(M,e,tt);const c=e.C,B=e.B,P=B.H;
      if(!c){const q=tt-.3;if(q>0){const r=drop(cl(q/.95));M.c.makeTranslation(P.x,B.f+r.y,P.z).multiply(M.a.makeScale(r.sx,r.sy,r.sx)).multiply(M.b.makeTranslation(-P.x,-B.f,-P.z));place(M,B,M.c)}}
      else{const cr=c.cr,mv=eio(cl((tt-.3)/1.05)),back=oc(cl((tt-2.55)/.5)),da=c.a0+(c.s*1.05-c.a0)*mv+c.s*.45*back,s=tt<.3?pop(tt/.3):1-oc(cl((tt-2.9)/.3)),
          lift=tt<1.4?HI+.1:tt<1.95?pay((tt-1.4)/.55)*(HI+.1)/HI:0,ha=da-c.s*1.05;
        cr.g.visible=s>0;cr.g.position.z=da;cr.g.rotation.y=c.run?c.s*.3*(1-mv):0;cr.g.scale.setScalar(Math.max(1e-4,s));
        const off=e.dir(0,lift,ha);
        if(tt<1.95){const k=tt<.3?s:1;M.c.makeTranslation(P.x+off.x,P.y+off.y,P.z+off.z).multiply(M.a.makeScale(k,k,k)).multiply(M.b.makeTranslation(-P.x,-P.y,-P.z));place(M,B,M.c)}else setDown(M,B,P,B.f,cl((tt-1.95)/.25),.5);
        if(s>0)cr.aim(new THREE.Vector3(e.L/2,P.y+(tt<1.95?lift:HI*oc(cl((tt-2.25)/.25))),ha))}
      const k=tt-e.J;e.R.forEach(r=>{if(k<=0)return;if(r.s){r.m.rotation.x=-r.s*Math.PI/2*oc(cl(k/.35));r.m.scale.setScalar(Math.max(1e-4,1-cl((k-.35)/.25)))}else r.m.scale.setScalar(Math.max(1e-4,1-cl(k/.12)))});
      const CF=e.CF.m;CF.visible=k>0&&k<1.05;if(CF.visible){e.CF.l.forEach((f,i)=>{OB.position.copy(f.p).addScaledVector(f.v,k);OB.position.y-=1.6*k*k;OB.position.y=Math.max(OB.position.y,f.p.y-.12);
          OB.quaternion.setFromAxisAngle(f.ax,f.w*k);OB.scale.setScalar(Math.max(1e-4,1-cl((k-.8)/.25)));OB.updateMatrix();CF.setMatrixAt(i,OB.matrix)});CF.instanceMatrix.needsUpdate=true}pfx(e,tt)})};
"""
MOVE[8] = """;
  /* [bridge3] v8 空から落ちてくる: the town's own drop (falling, then the squash and the hop), twice as high, from .35 s over 1 s; the shadow on the water darkens and
     grows as it comes down and goes as it lands (.77 s); dust and wave rings from the landing; the cars go at .95 s */
  const brMove=(M,t)=>{const tt=t-DUR;M.brR.forEach(e=>{if(tt<=0)return;R3.brShut=tt<e.J;const p=cl((tt-.35)/1),P=e.G.F;
      if(p>0){const r=drop(p);M.c.makeTranslation(P.x,P.y+2*r.y,P.z).multiply(M.a.makeScale(r.sx,r.sy,r.sx)).multiply(M.b.makeTranslation(-P.x,-P.y,-P.z));place(M,e.G,M.c)}
      const s=cl(tt/.77);e.sh.visible=tt<.95;e.sh.material.opacity=.4*oc(s)*(1-cl((tt-.77)/.18));e.sh.scale.setScalar(.55+.45*s*s);
      e.R.forEach(r=>{const q=(tt-r.t0)/.9,on=q>0&&q<1;r.m.visible=on;if(on){r.m.scale.setScalar(.12+.5*oc(q));r.m.material.opacity=.7*(1-q)}});pfx(e,tt)})};
"""
USES_SET = {5: True, 6: False, 7: True, 8: False}
V = sorted(MAKE)


def edits(v):
    E = F.common() + TAGS
    g = GATHER.replace('@HELPERS@', HELPERS[v]).replace('@MAKE@', MAKE[v])
    mv = MOVE0 + (SET if USES_SET[v] else '') + MOVE[v]
    E.append(("    /* a cut mesh is hidden; its still part stays in place as a stand-in */", g + "    /* a cut mesh is hidden; its still part stays in place as a stand-in */"))
    E.append(("  /* only what is moving is touched: a landed object is put back once,", mv + "  /* only what is moving is touched: a landed object is put back once,"))
    return E


def apply(t, v):
    """each anchor must occur exactly once in the text as it stands when its edit is applied"""
    for a, b in edits(v):
        n = t.count(a)
        if n != 1:
            sys.exit('anchor x%d: %s' % (n, a[:80]))
        t = t.replace(a, b)
    return t


def refused(o):
    """why an output path may not be written (None if it may): none given, or inside the app's folder (the main file included)"""
    if not o:
        return 'refusing: give -o'
    out, app = os.path.realpath(o), os.path.realpath(APP)
    if out == app or out.startswith(app + os.sep):
        return 'refusing: never write inside ' + APP
    return None


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--variant', type=int, choices=V)
    p.add_argument('--src', required=True)
    p.add_argument('-o')
    p.add_argument('--check', action='store_true')
    a = p.parse_args()
    t = open(a.src, encoding='utf8').read()
    if a.check:
        for v in V:
            apply(t, v)
        print('check ok')
        sys.exit()
    if a.variant is None:
        sys.exit('give --variant ' + '|'.join(map(str, V)))
    why = refused(a.o)
    if why:
        sys.exit(why)
    open(a.o, 'w', encoding='utf8').write(apply(t, a.variant))
    print('wrote', os.path.realpath(a.o))
