#!/usr/bin/env python3
"""[bridgefit] A town made from two names (two districts either side of the river): once the town has come down in the reveal, the bridge
joining the districts fits into place (about 2 s, once; no camera move), and only then does 「できました」 appear. Until then the river reads as
uncrossed: the bridge's deck, body, kerbs, railings, newel posts and lamps (and their light pool on the deck at dusk and night) are hidden; the
abutments in the banks stay. Cars wait at the bridge's end while it is missing and none starts on it. With reduced motion there is no reveal,
so the bridge is simply there. When it ends (or a new build stops it) everything is put back exactly as built: the final scene is unchanged.
  v1 はめ込み (橋桁の架設): the whole span is lowered from above on a crane's slings, a little tilted, levelled and seated on its abutments
     with a slight settle; the slings are then released and rise away.
  v2 両岸から (張り出し架設の閉合): the two halves of the deck grow out from each bank and meet in the middle, where a small soft flash and
     a ring of sparkles mark the join.
usage: fix_bridgefit.py --variant 1|2 --src IN -o OUT  |  --check [--src IN]"""
import argparse, sys
MAIN = '/home/user/name-town/index.html'

def common():
    E = []
    # the tag for the bridge's parts
    E.append(("const RVSN=65535,RVGR=65534;", "const RVSN=65535,RVGR=65534,RVBR=65533;"))
    E.append(("RVGR = the mountain's forest (grows in place) */",
              "RVGR = the mountain's forest (grows in place), RVBR = the bridge joining a two-person town's districts (fits into place after the reveal) */"))
    E.append(("if(c.t==='bridge'){RVT=1;const CV=", "if(c.t==='bridge'){RVT=T.two?RVBR:1;const brN0=world.children.length;const CV="))
    # the abutments stay still: the bridge fits into them
    E.append(("          ends.forEach(e=>{const [x,z]=P(e*.48,0),top=f(e*.5)-.02;",
              "          /* [bridgefit] the abutments and wing walls belong to the banks: they stay while the span fits into them */RVT=1;ends.forEach(e=>{const [x,z]=P(e*.48,0),top=f(e*.5)-.02;"))
    E.append(("box(al?.039:.055,RY+.188,al?.055:.039,x,-.174,z,'#a8a196')}}));",
              "box(al?.039:.055,RY+.188,al?.055:.039,x,-.174,z,'#a8a196')}}));RVT=T.two?RVBR:1;"))
    # the newel lamps' light pool on the deck goes with the bridge
    E.append(("if(lit){glow(x,y+N.lamp+.03,z,.55);pool(x,f(u),z,.9)}}})});RVT=0}",
              "if(lit){glow(x,y+N.lamp+.03,z,.55);pool(x,f(u),z,.9)}}})});RVT=0;/* [bridgefit] the lamps' light pool on the deck is the bridge's too */if(T.two)world.children.slice(brN0).forEach(o=>{if(o.isMesh)o.userData.rvBr=1})}"))
    # cars: none starts on the bridge that will fit in, and none drives onto it while it is missing
    E.append(("{const c=roads[(k*7919+3)%roads.length],ds=",
              "{let ri=(k*7919+3)%roads.length;/* [bridgefit] no car starts on a bridge that will fit into place after the reveal */while(T.two&&!reduce.matches&&roads[ri].t==='bridge')ri=(ri+1)%roads.length;const c=roads[ri],ds="))
    E.append(("CARS.forEach((c,a)=>{if(c.rev)return;const b=blk[a];if(b>=0&&!(blk[b]===a&&a<b))return;const sg=c.seg;",
              "CARS.forEach((c,a)=>{if(c.rev)return;const b=blk[a];if(b>=0&&!(blk[b]===a&&a<b))return;const sg=c.seg;/* [bridgefit] while the bridge is not yet in place, wait at its end */if(R3.brShut&&!sg.kind&&sg.c.t!=='bridge'&&link(sg.c,sg.dout)&&nb(sg.c,sg.dout).t==='bridge'&&c.s>sg.len-.3)return;"))
    # the reveal
    E.append(("handrails, walls, bridges, tunnel portals",
              "handrails, walls, bridges (the one joining a two-person town's districts waits and then fits into place: [bridgefit]), tunnel portals"))
    E.append(("for(const o of kids){yield;if(!o.visible||o.userData.bird||o.userData.rvStill||sat(o))continue;",
              "const brW=[];for(const o of kids){yield;if(!o.visible||o.userData.bird||o.userData.rvStill||sat(o))continue;if(o.userData.rvBr){brW.push(o);continue}"))
    E.append(("it.st=it.c&&it.c.tg?it.c.tg===1:", "it.st=it.c&&it.c.tg?it.c.tg===1||it.c.tg===RVBR:"))
    E.append(("return {W,kids,wholes,temps,srcs,hid,isave,units,iu,pops,gnd,", "return {W,kids,wholes,temps,srcs,hid,isave,units,iu,pops,gnd,br:BR,fx:FX,"))
    E.append(("if(RV.t<DUR){move(RV.M,RV.t);return}", "if(RV.t<DUR+(RV.M.br.length?BFD:0)){move(RV.M,RV.t);return}"))
    E.append(("  const move=(M,t)=>{const o=M.m;", "  const move=(M,t)=>{const o=M.m;brMove(M,t);"))
    E.append(("  const land=M=>{const W=M.W;",
              "  const land=M=>{const W=M.W;/* [bridgefit] the bridge's pivots give back their pool meshes; their own pieces and the effects are thrown away */R3.brShut=false;M.br.forEach(g=>[...g.pv.children].forEach(c=>{g.pv.remove(c);if(!M.wholes.has(c))c.geometry.dispose()}));M.fx.forEach(x=>x.dispose());"))
    return E

# the bridge's pieces gathered under pivots (per run of bridge cells; per half in v2), before the stand-ins are made
GATHER = """    /* [bridgefit] the bridge joining a two-person town's districts (tag RVBR) does not drop: it waits hidden until the town has come down, then fits into place (brMove).
       Its triangles are gathered per run of bridge cells%s under a pivot of its own; the lamps' light pool on its deck (rvBr) goes with them. top: the deck's crest */
    const BR=[],FX=[];{const grp=new Map(),v=new THREE.Vector3(),cellAt=(x,z)=>rvL.C[Math.floor(x+N/2)]?.[Math.floor(z+N/2)],
        get=%s=>{const r=q._br,s=%s;let e=grp.get(r);if(!e)grp.set(r,e={top:0});if(!e[s]){const pv=new THREE.Group();pv.matrixAutoUpdate=false;pv.visible=false;pv.name='rvBridge';
          e[s]={pv,r,s,e,o:(r.al?q.j:q.i)-N/2+.5,c:r.s0+r.L/2,by:new Map()};BR.push(e[s])}return e[s]};
      items.forEach(it=>{if(it.c?.tg!==RVBR)return;const b=it.bb,q=cellAt((b.min.x+b.max.x)/2,(b.min.z+b.max.z)/2);if(!q?._br)return;it.c.moved=1;const o=it.o,ps=o.geometry.attributes.position,ix=o.geometry.index?.array,id=o.matrix.equals(new THREE.Matrix4());
        for(const t of it.c.tris){v.set(0,0,0);for(let k=0;k<3;k++){const i=ix?ix[t*3+k]:t*3+k;v.x+=ps.getX(i)/3;v.y+=ps.getY(i)/3;v.z+=ps.getZ(i)/3}if(!id)v.applyMatrix4(o.matrix);
          const r=q._br,g=get(%s);if(Math.abs((r.al?v.z:v.x)-g.o)<.3&&v.y>g.e.top)g.e.top=v.y;let l=g.by.get(o);if(!l)g.by.set(o,l=[]);l.push(t)}});
      brW.forEach(o=>{const q=cellAt(o.position.x,o.position.z);if(!q?._br)return;wholes.add(o);get(%s).pv.add(o)});
      BR.forEach(g=>{g.by.forEach((tr,o)=>g.pv.add(twin(o,subGeo(o.geometry,tr))));W.add(g.pv);temps.push(g.pv)});
      if(BR.length){R3.brShut=true;%s}}
"""

V = {}
# v1: lowered from above on slings
V[1] = dict(
    per=' (one span)', arg='q', call='q', side='0',
    fx="""/* a crane's rigging over each span: one wire from above to a hook block, two slings from the hook to the deck */
        const wM=new THREE.MeshStandardMaterial({color:'#34363a',roughness:.6,transparent:true}),hM=new THREE.MeshStandardMaterial({color:'#e9a92c',roughness:.5,transparent:true});FX.push(wM,hM);
        const rope=(a,b,r,m,rig)=>{const g=new THREE.CylinderGeometry(r,r,a.distanceTo(b),6);g.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0,1,0),b.clone().sub(a).normalize()));g.translate((a.x+b.x)/2,(a.y+b.y)/2,(a.z+b.z)/2);FX.push(g);rig.add(new THREE.Mesh(g,m))};
        BR.forEach(g=>{const r=g.r,P=(u,y)=>r.al?new THREE.Vector3(u,y,g.o):new THREE.Vector3(g.o,y,u),y=g.e.top,hk=P(g.c,y+.62),rig=new THREE.Group();rig.matrixAutoUpdate=false;rig.visible=false;
          rope(hk,P(g.c,y+9),.009,wM,rig);[-1,1].forEach(s=>rope(P(g.c+s*(r.L/2-.28),y+.005),P(g.c+s*.02,y+.58),.006,wM,rig));
          const hb=new THREE.BoxGeometry(r.al?.07:.05,.1,r.al?.05:.07).translate(hk.x,hk.y,hk.z);FX.push(hb);rig.add(new THREE.Mesh(hb,hM));W.add(rig);temps.push(rig);g.rig=rig;g.wM=wM;g.hM=hM;g.T=new THREE.Matrix4()})""",
    move="""  /* [bridgefit] v1 はめ込み (橋桁の架設): the span comes down from 1.2 above on its slings, slowing as a crane lowers a girder onto its bearings, a little tilted at first and
     levelled before it touches; it seats with a slight settle (1 cm), then the slings are let go and rise away, fading. Before its turn it is hidden */
  const BFD=2,brMove=(M,t)=>{const tt=t-DUR;M.br.forEach(g=>{const pv=g.pv,rig=g.rig;if(tt<=0){pv.visible=rig.visible=false;return}
      const c=g.c,y0=g.e.top,a=oc(cl(tt/.2)),d=cl(tt/1.35),y=1.2*Math.pow(1-d,3)-(tt>1.35&&tt<1.65?.01*Math.sin(Math.PI*(tt-1.35)/.3):0),th=.045*(1-THREE.MathUtils.smoothstep(tt,0,1.2)),
        [px,pz]=g.r.al?[c,g.o]:[g.o,c];
      pv.visible=true;M.c.makeTranslation(px,y0+y,pz).multiply(g.r.al?M.a.makeRotationZ(th):M.a.makeRotationX(th)).multiply(M.b.makeScale(a,a,a)).multiply(g.T.makeTranslation(-px,-y0,-pz));
      pv.matrix.copy(M.c);pv.matrixWorldNeedsUpdate=true;
      const rs=cl((tt-1.5)/.5);rig.visible=rs<1;rig.matrix.copy(M.c).premultiply(M.a.makeTranslation(0,2.6*rs*rs,0));rig.matrixWorldNeedsUpdate=true;g.wM.opacity=g.hM.opacity=1-rs})};
""")
# v2: the two halves grow out from the banks and close in the middle
V[2] = dict(
    per=' and per half (which side of the run\'s middle each triangle lies)', arg='(q,p)', call='q,%s', side='(r.al?p.x:p.z)<r.s0+r.L/2?-1:1',
    fx="""/* the closing's light: one soft flash over the deck where the halves meet and a ring of small sparkles, warm gold (drawn over what is in front: it lasts .6 s) */
        const tex=draw=>{const cv=document.createElement('canvas');cv.width=cv.height=64;draw(cv.getContext('2d'));const t=new THREE.CanvasTexture(cv);FX.push(t);return t},
          glowT=tex(x=>{const gr=x.createRadialGradient(32,32,0,32,32,32);gr.addColorStop(0,'rgba(255,250,228,1)');gr.addColorStop(.25,'rgba(255,205,90,.9)');gr.addColorStop(.6,'rgba(255,184,60,.35)');gr.addColorStop(1,'rgba(255,176,50,0)');x.fillStyle=gr;x.fillRect(0,0,64,64)}),
          starT=tex(x=>{x.fillStyle='#ffc23a';x.beginPath();for(let k=0;k<8;k++){const a=k*Math.PI/4,r=k%2?7:31;x.lineTo(32+Math.cos(a)*r,32+Math.sin(a)*r)}x.fill();const gr=x.createRadialGradient(32,32,0,32,32,10);gr.addColorStop(0,'#fffdf2');gr.addColorStop(1,'rgba(255,240,190,0)');x.fillStyle=gr;x.fillRect(0,0,64,64)}),
          sp=map=>{const m=new THREE.SpriteMaterial({map,transparent:true,depthWrite:false,depthTest:false,toneMapped:false,opacity:0});FX.push(m);const s=new THREE.Sprite(m);s.renderOrder=10;s.visible=false;W.add(s);temps.push(s);return s};
        [...grp.values()].forEach(e=>{const g=e[-1]||e[1];e.fl=sp(glowT);e.sk=Array.from({length:6},()=>sp(starT));e.at=g.r.al?[g.c,g.o]:[g.o,g.c]})""",
    move="""  /* [bridgefit] v2 両岸から (張り出し架設の閉合): each half of the span grows out from its own bank (from its abutment along the road) and the two meet in the middle
     after 1.5 s; there a soft warm flash swells and fades with six small sparkles spreading round it. Before its turn the span is hidden */
  const BFD=2.1,eio=p=>p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2,brMove=(M,t)=>{const tt=t-DUR,seen=new Set();M.br.forEach(g=>{const pv=g.pv,r=g.r,e=g.e;if(tt<=0){pv.visible=false;e.fl.visible=false;e.sk.forEach(s=>s.visible=false);return}
      const k=.02+.98*eio(cl(tt/1.5)),P=g.s<0?r.s0:r.s0+r.L;pv.visible=true;
      if(r.al)M.c.makeTranslation(P,0,0).multiply(M.a.makeScale(k,1,1)).multiply(M.b.makeTranslation(-P,0,0));else M.c.makeTranslation(0,0,P).multiply(M.a.makeScale(1,1,k)).multiply(M.b.makeTranslation(0,0,-P));
      pv.matrix.copy(M.c);pv.matrixWorldNeedsUpdate=true;if(seen.has(e))return;seen.add(e);
      const q=(tt-1.42)/.62,on=q>0&&q<1,[x,z]=e.at,y=e.top+.16;e.fl.visible=on;e.sk.forEach(s=>s.visible=on);if(!on)return;
      e.fl.position.set(x,y,z);e.fl.scale.setScalar(.3+.9*oc(cl(q/.45)));e.fl.material.opacity=q<.12?q/.12:1-(q-.12)/.88;
      e.sk.forEach((s,i)=>{const a=i/6*Math.PI*2+.3,d=.1+.5*oc(q);s.position.set(x+Math.cos(a)*d,y+.06+.14*Math.sin(Math.PI*q),z+Math.sin(a)*d);s.scale.setScalar(.16*(1-q*.5));s.material.rotation=q*2+i;s.material.opacity=1-q*q})})};
""")

def edits(v):
    E = common()
    d = V[v]
    E.append(("    /* a cut mesh is hidden; its still part stays in place as a stand-in */",
              GATHER % (d['per'], d['arg'], d['side'], d['call'].replace('%s', 'v'), d['call'].replace('%s', 'o.position'), d['fx']) + "    /* a cut mesh is hidden; its still part stays in place as a stand-in */"))
    E.append(("  /* only what is moving is touched: a landed object is put back once,", d['move'] + "  /* only what is moving is touched: a landed object is put back once,"))
    return E

def apply(t, v):
    for a, b in edits(v):
        n = t.count(a)
        if n != 1:
            sys.exit('anchor x%d: %s' % (n, a[:80]))
        t = t.replace(a, b)
    return t

if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--variant', type=int, default=1, choices=sorted(V))
    p.add_argument('--src', default=MAIN)
    p.add_argument('-o')
    p.add_argument('--check', action='store_true')
    a = p.parse_args()
    t = open(a.src, encoding='utf8').read()
    if a.check:
        [apply(t, v) for v in V]
        print('check ok')
        sys.exit()
    if not a.o or a.o == MAIN or a.o == a.src and a.src == MAIN:
        sys.exit('refusing: give -o, never the main file')
    import os
    if os.path.realpath(a.o) == os.path.realpath(MAIN):
        sys.exit('refusing: never the main file')
    open(a.o, 'w', encoding='utf8').write(apply(t, a.variant))
    print('wrote', a.o)
