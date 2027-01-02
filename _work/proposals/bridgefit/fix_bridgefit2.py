#!/usr/bin/env python3
"""[bridgefit] more ways for the bridge of a two-person town to come together after the reveal (see fix_bridgefit.py for what is shared: the bridge waits
hidden until the town has come down, the abutments stay, cars wait at the bridge's end, 「できました」 comes after, reduced motion shows the bridge at once,
and everything is put back exactly as built at the end). Variants 1 and 2 stay in fix_bridgefit.py; this adds:
  v3 アーチの閉合 (石造アーチの架設: 支保工と要石): the bridge is a stone arch, so it is built as one is. Its piers rise out of the river, wooden centering
     (支保工) stands up under each arch, the voussoirs (輪石) are laid in courses from both springings with the spandrel filling in behind them, the keystone
     (要石) goes in last at the crown, closing the arch, the centering is struck and sinks away, and the deck, kerbs, railings and newel
     posts rise from both ends to the middle.
  v4 閉合と開通 (両岸から＋旗振り): the halves grow from each bank as in v2, with no flash; a flagger (交通誘導員) at each end holds the waiting cars with a
     red flag, and when the halves meet lowers it and waves them on with a white flag, and the cars start across at once.
usage: fix_bridgefit2.py --variant 3|4 --src IN -o OUT  |  --check [--src IN]   (OUT may never be inside /home/user/name-town/)"""
import argparse, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fix_bridgefit as F
MAIN = F.MAIN
APP = '/home/user/name-town'

# ---- v3: the stone arch's own tags (the piers and spandrel walls; the arch ring) so the reveal can build them in order ----
TAGS = [
    ("const RVSN=65535,RVGR=65534,RVBR=65533;", "const RVSN=65535,RVGR=65534,RVBR=65533,RVBA=65532,RVBK=65531;"),
    ("RVBR = the bridge joining a two-person town's districts (fits into place after the reveal) */",
     "RVBR = the bridge joining a two-person town's districts (fits into place after the reveal); of its stone arch, RVBA = the piers and spandrel walls, RVBK = the arch ring */"),
    ("            slab(ua,ub,u=>f(u)-.014,[[ub,bed],", "            RVT=T.two?RVBA:1;slab(ua,ub,u=>f(u)-.014,[[ub,bed],"),
    ("put(g,CV.body2)}}", "RVT=T.two?RVBK:1;put(g,CV.body2)}RVT=T.two?RVBR:1}"),
    ("it.c.tg===1||it.c.tg===RVBR:", "it.c.tg===1||it.c.tg>=RVBK&&it.c.tg<=RVBR:"),
]

GATHER3 = """    /* [bridgefit] v3: the bridge joining a two-person town's districts (tags RVBR, RVBA, RVBK) does not drop: it waits hidden until the town has come down, then is
       built as a stone arch is (brMove). Per run of bridge cells its triangles are gathered, under pivots of their own: per cell the piers and spandrel walls (RVBA), each
       drawn with its own copy of its material whose two clipping planes keep the part over the arch hidden until the ring under it is laid; per cell the arch ring (RVBK)
       in nine courses by their angle round the arch (the keystone the middle one), measured from the ring itself (its springing, its outer and inner width there and the crown of its soffit);
       the deck with its kerbs, railings, newel posts and lamps in six slices a cell along the road (RVBR), with the lamps' light pool on the deck (rvBr) in its slice.
       Under each arch, wooden centering (支保工: a lagging just under the soffit on six posts from the river bed, tied above the water); it stays until the ring is closed */
    const BR=[],FX=[];{const v=new THREE.Vector3(),P=new THREE.Vector3(),cellAt=(x,z)=>rvL.C[Math.floor(x+N/2)]?.[Math.floor(z+N/2)],runs=new Map(),
        run=q=>{const r=q._br;let e=runs.get(r);if(!e)runs.set(r,e={r,o:(r.al?q.j:q.i)-N/2+.5,bed:9,A:[],K:[],D:[]});return e},
        bag=(l,k)=>l[k]||(l[k]={by:new Map(),w:[],y0:9,y1:-9,n:0,u:0}),
        add=(b,o,t,u,y)=>{let l=b.by.get(o);if(!l)b.by.set(o,l=[]);l.push(t);b.y0=Math.min(b.y0,y);b.y1=Math.max(b.y1,y);b.n++;b.u+=u},
        piv=()=>{const pv=new THREE.Group();pv.matrixAutoUpdate=false;pv.visible=false;pv.name='rvBridge';W.add(pv);temps.push(pv);return pv},
        fill=(pv,b)=>{b.by.forEach((tr,o)=>pv.add(twin(o,subGeo(o.geometry,tr))));b.w.forEach(o=>pv.add(o))};
      items.forEach(it=>{const tg=it.c?.tg;if(!(tg>=RVBK&&tg<=RVBR))return;const b=it.bb,q=cellAt((b.min.x+b.max.x)/2,(b.min.z+b.max.z)/2);if(!q?._br)return;it.c.moved=1;
        const e=run(q),r=e.r,o=it.o,ps=o.geometry.attributes.position,ix=o.geometry.index?.array,id=o.matrix.equals(new THREE.Matrix4());if(tg===RVBA)e.bed=Math.min(e.bed,b.min.y);
        for(const t of it.c.tris){v.set(0,0,0);const vs=[];for(let k=0;k<3;k++){P.fromBufferAttribute(ps,ix?ix[t*3+k]:t*3+k);if(!id)P.applyMatrix4(o.matrix);v.add(P);vs.push([(r.al?P.x:P.z)-r.s0,P.y])}v.divideScalar(3);
          const u=(r.al?v.x:v.z)-r.s0,ci=Math.min(r.L-1,Math.max(0,Math.floor(u)));
          if(tg===RVBA)add(bag(e.A,ci),o,t,u,v.y);else if(tg===RVBK)e.K.push({o,t,ci,u:u-ci-.5,y:v.y,vs:vs.map(([a,y])=>[a-ci-.5,y])});else add(bag(e.D,Math.min(r.L*6-1,Math.max(0,Math.floor(u*6)))),o,t,u,v.y)}});
      brW.forEach(o=>{const q=cellAt(o.position.x,o.position.z);if(!q?._br)return;const e=run(q),u=(e.r.al?o.position.x:o.position.z)-e.r.s0,b=bag(e.D,Math.min(e.r.L*6-1,Math.max(0,Math.floor(u*6))));wholes.add(o);b.w.push(o);b.y0=Math.min(b.y0,o.position.y)});
      const wood=new THREE.MeshStandardMaterial({color:'#b5895a',roughness:.85,metalness:0,flatShading:true});FX.push(wood);
      runs.forEach(e=>{const r=e.r,al=r.al,X=(u,y,o)=>al?new THREE.Vector3(r.s0+u,y,e.o+o):new THREE.Vector3(e.o-o,y,r.s0+u),bed=e.bed<9?e.bed:-.18,ring=[],RM=[];
        e.K.forEach(k=>(ring[k.ci]||(ring[k.ci]=[])).push(k));
        ring.forEach((l,ci)=>{if(!l)return;let y0=9,ai=9,ao=0,yi=9;l.forEach(k=>k.vs.forEach(([,y])=>{y0=Math.min(y0,y)}));
          l.forEach(k=>k.vs.forEach(([a,y])=>{if(Math.abs(y-y0)<.002){ai=Math.min(ai,Math.abs(a));ao=Math.max(ao,Math.abs(a))}if(Math.abs(a)<.02)yi=Math.min(yi,y)}));
          RM[ci]=ao;const hi=yi-y0,B=[];l.forEach(k=>{const th=Math.atan2(Math.max(0,(k.y-y0)/hi),k.u/ai);add(bag(B,Math.min(8,Math.floor(th/Math.PI*9))),k.o,k.t,k.u,k.y)});
          B.forEach((b,i)=>{if(!b)return;const pv=piv(),d=Math.min(i,8-i);fill(pv,b);BR.push({pv,kind:'K',d,al,P:X(ci+.5+b.u/b.n,d===4?b.y1:(b.y0+b.y1)/2,0)})});
          /* the centering: the lagging 4 mm under the soffit, 2 cm deep, .84 across (inside the barrel); posts from the bed into it; a tie each side 3 cm over the water */
          const cw=ai-.004,ch=hi-.004,iw=cw-.02,ih=ch-.018,sh=new THREE.Shape(),pv=piv(),c=X(ci+.5,0,0);
          for(let m=0;m<=24;m++){const a=Math.PI*m/24;m?sh.lineTo(cw*Math.cos(a),y0+ch*Math.sin(a)):sh.moveTo(cw,y0)}for(let m=24;m>=0;m--){const a=Math.PI*m/24;sh.lineTo(iw*Math.cos(a),y0+ih*Math.sin(a))}
          const lag=new THREE.ExtrudeGeometry(sh,{depth:.84,bevelEnabled:false,curveSegments:1}).translate(0,0,-.42);
          const tim=(g,u,y,o)=>{if(!al)g.rotateY(-Math.PI/2);g.translate(c.x,0,c.z);const m=new THREE.Mesh(g,wood);if(u!==undefined){const p=X(ci+.5+u,y,o);m.position.set(p.x-c.x,y,p.z-c.z)}m.castShadow=true;pv.add(m)};
          tim(lag);[-.22,0,.22].forEach(u=>[-.3,.3].forEach(o=>{const top=y0+ih*Math.sqrt(1-(u/iw)**2)+.004;tim(new THREE.BoxGeometry(.024,top-bed,.024).translate(0,(top-bed)/2,0),u,bed,o)}));
          [-.3,.3].forEach(o=>tim(new THREE.BoxGeometry(.48,.016,.016),0,.23,o));BR.push({pv,kind:'C',P:{y:bed}})});
        /* the piers and spandrel walls of each cell, clipped over the arch (the cut follows the ring's courses) */
        e.A.forEach((b,ci)=>{if(!b)return;const pv=piv(),cp=[new THREE.Plane(),new THREE.Plane()];
          b.by.forEach((tr,o)=>{const m=twin(o,subGeo(o.geometry,tr)),mt=o.material.clone();mt.onBeforeCompile=o.material.onBeforeCompile;mt.customProgramCacheKey=o.material.customProgramCacheKey;
            mt.clippingPlanes=cp;mt.clipIntersection=true;mt.clipShadows=true;FX.push(mt);m.material=mt;pv.add(m)});
          BR.push({pv,kind:'A',P:{y:bed},ao:RM[ci]||0,cp,c:r.s0+ci+.5,n:al?new THREE.Vector3(1,0,0):new THREE.Vector3(0,0,1)})});
        e.D.forEach((b,s)=>{if(!b)return;const pv=piv();fill(pv,b);BR.push({pv,kind:'D',d:Math.min(s,r.L*6-1-s),P:{y:b.y0}})})});
      if(BR.length)R3.brShut=true}
"""

MOVE3 = """  /* [bridgefit] v3 アーチの閉合 (石造アーチの架設): the piers rise out of the river (.45 s), the centering stands up under each arch (.3 to .65 s), the ring is laid
     in four courses from both springings, each a pair of voussoirs growing into place (.2 s each from .7 s) with the spandrel's cut following them, and the keystone
     goes in at the crown last (1.5 s), growing down from its top, closing the arch; the centering is struck and sinks into the river
     (1.95 to 2.25 s) and the deck and its railings rise slice by slice from both ends to the middle (from 1.85 s). Before its turn each part is hidden */
  const BFD=2.6,brCut=(tt,ao)=>{let w=ao;for(let d=0;d<5;d++){const s=d<4?.7+d*.2:1.5;if(tt>s)w+=((d<4?ao*Math.cos((d+1)*Math.PI/9):0)-w)*oc(cl((tt-s)/.2))}return w},
    brMove=(M,t)=>{const tt=t-DUR,WM=M.W.matrixWorld;M.br.forEach(g=>{const pv=g.pv,P=g.P;let k;
      if(g.kind==='A')k=tt<=0?0:.03+.97*oc(cl(tt/.45));else if(g.kind==='C')k=tt<1.95?oc(cl((tt-.3)/.35)):1-Math.pow(cl((tt-1.95)/.3),2);
      else if(g.kind==='K')k=oc(cl((tt-(g.d<4?.7+g.d*.2:1.5))/.2));else k=oc(cl((tt-1.85-g.d*.08)/.25));
      if(k<=0){pv.visible=false;return}pv.visible=true;
      if(g.kind==='K')M.c.makeTranslation(P.x,P.y,P.z).multiply(g.al?M.a.makeScale(k,k,1):M.a.makeScale(1,k,k)).multiply(M.b.makeTranslation(-P.x,-P.y,-P.z));
      else M.c.makeTranslation(0,P.y,0).multiply(M.a.makeScale(1,k,1)).multiply(M.b.makeTranslation(0,-P.y,0));
      if(g.kind==='A'){const w=g.ao?brCut(tt,g.ao):0;g.cp[0].normal.copy(g.n).negate();g.cp[0].constant=g.c-w;g.cp[1].normal.copy(g.n);g.cp[1].constant=-(g.c+w);g.cp.forEach(p=>p.applyMatrix4(WM))}
      pv.matrix.copy(M.c);pv.matrixWorldNeedsUpdate=true})};
"""

# ---- v4: v2's growth with flaggers instead of the flash, and the cars let go at the join ----
FX4 = """/* a flagger (交通誘導員) on the pavement at each end of the run, found by looking straight down from above: five rays over a small round spot, all landing on one
           level top (a pavement, or the raised one on an approach ramp: never the carriageway, a lamp or a tree); none where no such spot is found. Each faces the waiting cars
           with a red flag held out over the road on the road side and a white flag in the other hand */
        W.updateMatrixWorld(true);const hitL=[];W.traverse(o=>{if(!o.isMesh)return;for(let q=o;q&&q!==W;q=q.parent)if(!q.visible||q.name==='rvBridge'||q.userData.rvCar||q.userData.bird||q.userData.person)return;hitL.push(o)});
        const rc=new THREE.Raycaster(),dn=new THREE.Vector3(0,-1,0),wv=new THREE.Vector3(),nv=new THREE.Vector3(),
          ground=(x,z)=>{wv.set(x,3,z);W.localToWorld(wv);rc.set(wv,dn);rc.far=4;const h=rc.intersectObjects(hitL,false)[0];if(!h)return null;
            nv.copy(h.face.normal).transformDirection(h.object.matrixWorld);return nv.y>.95?W.worldToLocal(h.point.clone()).y:null},
          C=c=>new THREE.MeshStandardMaterial({color:c,roughness:.7,metalness:0,flatShading:true,side:THREE.DoubleSide}),
          mV=C('#e9883e'),mP=C('#3c3f48'),mH=C('#f3f0e8'),mF=C('#f1c9a5'),mR=C('#cf4b3d'),mW=C('#f6f4ee'),mS=C('#5c4b3b');FX.push(mV,mP,mH,mF,mR,mW,mS);
        const flagger=(x,y,z,face,sx)=>{const p=new THREE.Group(),G=g=>{FX.push(g);return g};p.position.set(x,y,z);p.rotation.y=face;
            [-1,1].forEach(s=>{const l=new THREE.Mesh(G(new THREE.CylinderGeometry(.009,.01,.05,6)),mP);l.position.set(s*.012,.025,0);p.add(l)});
            const b=new THREE.Mesh(G(new THREE.CapsuleGeometry(.026,.036,3,8)),mV);b.position.y=.094;const h=new THREE.Mesh(G(new THREE.SphereGeometry(.025,10,8)),mF);h.position.y=.152;
            const hm=new THREE.Mesh(G(new THREE.SphereGeometry(.027,10,6,0,Math.PI*2,0,Math.PI/2)),mH);hm.position.y=.158;p.add(b,h,hm);
            const arm=(s,m)=>{const a=new THREE.Group();a.position.set(s*.03,.115,0);const st=new THREE.Mesh(G(new THREE.CylinderGeometry(.0035,.0035,.12,5).translate(0,.06,0)),mS),
              fl=new THREE.Mesh(G(new THREE.PlaneGeometry(.056,.04).translate(.028,0,0)),m);fl.position.set(0,.1,0);a.add(st,fl);p.add(a);return a};
            p.userData.r=arm(sx,mR);p.userData.w=arm(-sx,mW);p.userData.sx=sx;p.scale.setScalar(1e-4);p.visible=false;W.add(p);temps.push(p);return p};
        [...grp.values()].forEach(e=>{const g=e[-1]||e[1],r=g.r,ax=(u,o)=>r.al?[u,g.o+o]:[g.o-o,u];e.fg=[];
          [[-1,r.s0],[1,r.s0+r.L]].forEach(([s,u0])=>{for(const du of [.16,.24,.32])for(const so of [s,-s]){const [x,z]=ax(u0+s*du,so*.435),y=ground(x,z);if(y===null||y<.33||y>.5)continue;
            if(![[.035,0],[-.035,0],[0,.035],[0,-.035]].every(([a,b])=>{const yy=ground(x+a,z+b);return yy!==null&&Math.abs(yy-y)<.006}))continue;
            const [fx,fz]=r.al?[s,0]:[0,s],face=Math.atan2(fx,fz),lx=Math.cos(face),lz=-Math.sin(face),[rx,rz]=ax(u0+s*du,0),sx=Math.sign((rx-x)*lx+(rz-z)*lz)||1;
            e.fg.push(flagger(x,y,z,face,sx));return}})})"""

MOVE4 = """  /* [bridgefit] v4 閉合と開通 (両岸から＋旗振り): each half of the span grows out from its own bank and the two meet in the middle after 1.5 s, as in v2 but with no flash;
     the flaggers pop up as the span starts, each holding its red flag out over the road with a slight bob; at the join the red flag comes down, the white one is
     swung up twice to wave the cars on, and the cars start across at once; the flaggers then pop away before the end. Before its turn the span is hidden */
  const BFD=2.45,eio=p=>p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2,brMove=(M,t)=>{const tt=t-DUR,seen=new Set();R3.brShut=tt<1.5;M.br.forEach(g=>{const pv=g.pv,r=g.r,e=g.e;
      if(!seen.has(e)){seen.add(e);const a=cl(tt/.28),z=cl((tt-2.17)/.25);e.fg.forEach(p=>{const s=tt<=0||z>=1?0:(z>0?1-z*z*(3-2*z):pop(a));p.visible=s>0;if(!s)return;p.scale.setScalar(s);
        const sx=p.userData.sx,q=cl((tt-1.5)/.2),wv=cl((tt-1.55)/.6);p.userData.r.rotation.z=-sx*(Math.PI/2+.04*Math.sin(tt*7)+q*(Math.PI/2-.15));
        p.userData.w.rotation.z=sx*(Math.PI-.15-(wv>0?(Math.PI-.5)*Math.sin(Math.PI*2*wv)**2:0))})}
      if(tt<=0){pv.visible=false;return}
      const k=.02+.98*eio(cl(tt/1.5)),P=g.s<0?r.s0:r.s0+r.L;pv.visible=true;
      if(r.al)M.c.makeTranslation(P,0,0).multiply(M.a.makeScale(k,1,1)).multiply(M.b.makeTranslation(-P,0,0));else M.c.makeTranslation(0,0,P).multiply(M.a.makeScale(1,1,k)).multiply(M.b.makeTranslation(0,0,-P));
      pv.matrix.copy(M.c);pv.matrixWorldNeedsUpdate=true})};
"""

V = {3: None, 4: None}

def edits(v):
    E = F.common()
    if v == 3:
        E += TAGS
        g = GATHER3
        mv = MOVE3
    else:
        d = F.V[2]
        g = F.GATHER % (d['per'], d['arg'], d['side'], d['call'].replace('%s', 'v'), d['call'].replace('%s', 'o.position'), FX4)
        mv = MOVE4
    E.append(("    /* a cut mesh is hidden; its still part stays in place as a stand-in */", g + "    /* a cut mesh is hidden; its still part stays in place as a stand-in */"))
    E.append(("  /* only what is moving is touched: a landed object is put back once,", mv + "  /* only what is moving is touched: a landed object is put back once,"))
    return E

def apply(t, v):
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
    p.add_argument('--variant', type=int, choices=sorted(V))
    p.add_argument('--src', default=MAIN)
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
        sys.exit('give --variant 3|4')
    why = refused(a.o)
    if why:
        sys.exit(why)
    open(a.o, 'w', encoding='utf8').write(apply(t, a.variant))
    print('wrote', os.path.realpath(a.o))
