# builds index.html = app copy (index_orig.html, md5 noted in README of the report) + tunnel variants + test panel
import hashlib
D='/home/user/proposals/tunnel/'
src=open(D+'index_orig.html',encoding='utf-8').read()
print('src md5',hashlib.md5(src.encode('utf-8')).hexdigest())
V=open(D+'variants.js',encoding='utf-8').read()
TR=open(D+'traffic.js',encoding='utf-8').read()
P=open(D+'panel.js',encoding='utf-8').read()
def rep(a,b,cnt=1):
    global src
    assert src.count(a)==cnt,(a[:70],src.count(a))
    src=src.replace(a,b)
# builder, defined early in R3.build
rep("    R3.tunAt=tunAt;\n","    R3.tunAt=tunAt;\n"+V+"\n")
# the bored hill
rep("if(ty-.08>-.3)box(gw,ty-.08+.3,gd,gx,-.3,gz,rockSide?'#958a7f':'#8d603f');","if(ty-.08>-.3){if(!(TV&&!NT&&tunCarve(c,ty-.08,rockSide?'#958a7f':'#8d603f'))){if(window.__SCAN&&!TV&&tunSides(c).length)tScan(new THREE.BoxGeometry(gw,ty-.08+.3,gd).translate(gx,-.3+(ty-.08+.3)/2,gz),'soil0');box(gw,ty-.08+.3,gd,gx,-.3,gz,rockSide?'#958a7f':'#8d603f')}}")
# road portal
rep("if(n&&!isW(n)&&topY(n)>ty+.3&&tunAt(c,a,b)){/* the road runs on into the hill: stone tunnel portal */",
    "if(n&&!isW(n)&&topY(n)>ty+.3&&tunAt(c,a,b)){/* the road runs on into the hill: stone tunnel portal */if(TV){tunRoad(c,n,a,b,x0,z0,ty);return}TUNP.push({c,n,a,b,x:x0+a*.5,z:z0+b*.5,ty,D:.06,oF:.06,oB:.02,r:.3,hs:.12,k:0,v0:1});/* (v0: where the app's portal is, for the camera presets only) */")
# merged unlit parts of the road portals go into the world after the road-ends pass
rep("    /* flights between two terraces: steps stand against the face on the lower ground",
    "    TUNX.forEach((gs,k)=>{const m=new THREE.Mesh(BGU.mergeGeometries(gs,false),TMAT[k]);m.userData.nosnow=1;if(k==='film')m.renderOrder=1;world.add(m)});TUNX.clear();\n    /* flights between two terraces: steps stand against the face on the lower ground")
# rail portal
rep("if(R.end==='tunnel'){/* a concrete portal in the hillside, a dark mouth the line runs into */const fx=",
    "if(R.end==='tunnel'&&TV){const hl=(()=>{const lx=xe+sg*.5,lz=TZ,dx=lx*Math.cos(face)+lz*Math.sin(face),dz=-lx*Math.sin(face)+lz*Math.cos(face);return C[Math.floor(x+dx+N/2)]?.[Math.floor(z+dz+N/2)]})();R.tinfo=tunRail(g,xe,sg,TZ,hl?topY(hl)-y:.6,hl?capC(hl):'#8cc063',hl)}\n            else if(R.end==='tunnel'){/* a concrete portal in the hillside, a dark mouth the line runs into */const fx=")
# train: clip at the cap, darken in the bore, run on until wholly inside
rep("const CLP=[new THREE.Plane(new THREE.Vector3(-1,0,0),xs.pos-.005),new THREE.Plane(new THREE.Vector3(1,0,0),-xs.neg-.005)]",
    "const tcO=R=>TV&&R&&R.tinfo?R.tinfo.oB+.004:.005,CLP=[new THREE.Plane(new THREE.Vector3(-1,0,0),xs.pos-tcO(ext&&ext.pos)),new THREE.Plane(new THREE.Vector3(1,0,0),-xs.neg-tcO(ext&&ext.neg))]")
rep("const TM=(c,o)=>new THREE.MeshStandardMaterial(Object.assign({color:c,roughness:.45,clippingPlanes:CLP},o||{})),tr=new THREE.Group();",
    "const TRU=tUni();if(TV&&window.__tunRail){const q=window.__tunRail;TRU.uTO.value.set(q.x,q.y,q.z);TRU.uTD.value.set(q.dx,0,q.dz);TRU.uTa.value=q.info.oF;TRU.uTb.value=q.info.oB;TRU.uTn.value=1}\n          const TM=(c,o)=>{const m=new THREE.MeshStandardMaterial(Object.assign({color:c,roughness:.45,clippingPlanes:CLP},o||{}));return TV&&window.__tunRail?tDark(m,TRU):m},tr=new THREE.Group();")
rep("aN=xs.neg-.8,aP=xs.pos+.8,per=16000;","aN=xs.neg-(TV&&ext&&ext.neg.tinfo?1.35:.8),aP=xs.pos+(TV&&ext&&ext.pos.tinfo?1.35:.8),per=16000;")
rep("R3.build=T=>{WT.yc=0;","R3.build=T=>{WT.yc=0;window.__tunRail=null;window.__tunScan=[];window.__tunB=(window.__tunB||0)+1;window.__tunReal=!R3.still;window.__tunName=[T.name,T.season,T.time,T.lay&&T.lay.N,T.key,T.ter].join(':');")
# traffic
rep("      const enter=car=>{",TR+"      const enter=car=>{")
rep("if(sg.kind==='out'){if(!ports.length||!enter(car))car.s=sg.len;return}","if(sg.kind==='out'){if(TV&&tunOut(car))return;if(!ports.length||!enter(car))car.s=sg.len;return}")
rep("else{const h=DIR[sg.dout];car.seg=line(sg.X,[sg.X[0]+h[0]*1.1,sg.X[1]+h[1]*1.1],sg.c,'out')}};",
    "else{const h=DIR[sg.dout],pr=TV?tunPair(sg.c,sg.dout):null,L=pr?1:1.1;car.seg=line(sg.X,[sg.X[0]+h[0]*L,sg.X[1]+h[1]*L],sg.c,'out');car.outD=sg.dout;car.thru=pr;car.thruD=sg.dout}};")
rep("if(lit){[-.09,.09].forEach(o=>{const sp=new THREE.Sprite(headMat);sp.scale.setScalar(.28/sc);sp.position.set(o/sc,.07/sc,.2/sc);car.add(sp)})}",
    "if(lit){[-.09,.09].forEach(o=>{const sp=new THREE.Sprite(headMat);sp.scale.setScalar(.28/sc);sp.position.set(o/sc,.07/sc,.2/sc);car.add(sp)});if(TV){if(!R3.tailMat){R3.tailMat=glowMat.clone();R3.tailMat.color.set('#ff2a14')}[-.05,.05].forEach(o=>{const sp=new THREE.Sprite(R3.tailMat);sp.userData.tail=1;sp.scale.setScalar(.07/sc);sp.position.set(o/sc,.06/sc,-.19/sc);car.add(sp)})}}")
rep("const cs={car,mats,seg:segOf(c,din,choose(c,din)),s:0};","const cs={car,mats,seg:segOf(c,din,choose(c,din)),s:0};if(TV&&TUNP.length){cs.U=tUni();mats.forEach(m=>tDark(m,cs.U))}")
rep("c.car.visible=al>0&&(p.vis||c.seg.kind!=='out'&&c.seg.kind!=='in')})})}",
    "c.car.visible=al>0&&(p.vis||c.seg.kind!=='out'&&c.seg.kind!=='in');if(TV)tunCar(c)})})\n      R3.tunCars=CARS;R3.tunSend=(pi=0,s0,inC)=>{const p=TUNP[pi],cs=CARS[0];if(!p||!cs)return false;const d=DIR.findIndex(([x,z])=>x===p.a&&z===p.b),din=opp(d),c=p.c;/* the car comes up the cell behind and drives straight into the portal */const pc=C[c.i-p.a]?.[c.j-p.b];const st=!inC&&pc&&isRd(pc)&&link(pc,d)?pc:c;cs.seg=segOf(st,d,d);cs.s=s0!=null?s0:st===c?0:.15;cs.nd=st===c?null:d;cs.thru=null;cs.car.visible=true;return true}}")
rep("  R3.reveal=done=>{","  R3.rvBusy=()=>!!RV;R3.reveal=done=>{")
# the world's inverse, for the vehicles' darkening
rep("    applySnow(winter,L.maxE*STEP+3);","    applySnow(winter,L.maxE*STEP+3);R3.animRef=()=>anim;")
rep("    R3.rvTick();","    R3.rvTick();if(world)TUNU_INV&&TUNU_INV(world);")
# a fixed clock for the checks: window.__T freezes the animations at that time
rep("if(!reduce.matches)(R3.still?anim.filter(f=>f.live):anim).forEach(f=>f(t));","if(!reduce.matches)(R3.still?anim.filter(f=>f.live):anim).forEach(f=>f(window.__T!=null?window.__T:t));")
# camera: presets bypass the zoom-height rule while active
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,Math.max(0,(d-controls.minDistance)/(controls.maxDistance-controls.minDistance))),lo=",
    "    if(!window.__TCAM){const d=camera.position.distanceTo(controls.target),f=Math.min(1,Math.max(0,(d-controls.minDistance)/(controls.maxDistance-controls.minDistance))),lo=")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [tunnel] camera presets */
  R3.tunView=(kind,pi=0)=>{if(!world)return false;world.updateMatrixWorld(true);controls.autoRotate=false;zoomTo=null;rotLeft=0;
    if(kind==='all'){window.__TCAM=false;controls.maxPolarAngle=THREE.MathUtils.degToRad(80);resetPose(camera,fitD);controls.target.set(0,-N*.22,0);controls.update();syncUI();return true}
    const P=window.__tunP||[],isR=kind.startsWith('rail'),p=isR?null:P[Math.min(pi,P.length-1)],q=window.__tunRail;let F,O,ty;if(isR)kind={rail:'front',railo:'oblique',raill:'low'}[kind]||'front';
    if(p){F=new THREE.Vector3(p.x,p.ty,p.z);O=new THREE.Vector3(-p.a,0,-p.b);ty=p.ty}else if(q&&isR){F=new THREE.Vector3(q.x,q.y,q.z);O=new THREE.Vector3(-q.dx,0,-q.dz);ty=q.y}else return false;
    const D=(p||q.info).D,T0=F.clone().addScaledVector(O,D).setY(ty+.24),side=new THREE.Vector3(O.z,0,-O.x);
    const cfg={front:[2.3,.13,0],oblique:[2.6,.3,.75],low:[1.25,.0,.32],car:[2.5,.36,.62]}[kind]||[2.3,.13,0];if(kind==='car'){T0.addScaledVector(O,.35);T0.y=ty+.1}
    /* turn to whichever side has open ground for the eye (not inside a house, a tree or a higher terrace), trying smaller angles and closer views */
    const mk=(ang,dist)=>{const dir=O.clone().applyAxisAngle(new THREE.Vector3(0,1,0),ang);return T0.clone().addScaledVector(dir,dist*Math.cos(cfg[1])).setY(T0.y+dist*Math.sin(cfg[1])+(kind==='low'?-.14:0))};
    const free=v=>!window.__tunFree||[.35,.6,.8,1].every(f=>{const q=T0.clone().lerp(v,f);return window.__tunFree(q.x,q.z,q.y)});
    let pos=null;for(const sc of [1,.8,.62])for(const s of cfg[2]?[1,-1,.66,-.66,.4,-.4]:[0,.25,-.25,.5,-.5]){if(pos)break;const v=mk(cfg[2]?cfg[2]*s:s,cfg[0]*sc);if(free(v))pos=v}if(!pos)pos=mk(cfg[2],cfg[0]);
    window.__TCAM=true;controls.maxPolarAngle=THREE.MathUtils.degToRad(89.5);controls.minDistance=Math.min(controls.minDistance,.5);
    const tw=world.localToWorld(T0.clone()),pw=world.localToWorld(pos.clone());if(kind==='low')tw.y-=.06;controls.target.copy(tw);camera.position.copy(pw);controls.update();syncUI();
    if(kind==='car'&&R3.tunSend)R3.tunSend(Math.min(pi,P.length-1));return true};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,composer,anim:typeof R3.animRef==='function'?R3.animRef():null});window.__R3=R3;""")
# the inverse-world uniform updater (module level, next to the camera code)
rep("  let rotLeft=0,zoomTo=null;","  let rotLeft=0,zoomTo=null;const TUNU_INV=w=>{if(window.__TUNU)window.__TUNU.uInvW.value.copy(w.matrixWorld).invert()};")
rep("const TV=window.__TV|0,TUNP=[],TUNX=new Map(),TUNU={uInvW:{value:new THREE.Matrix4()}};","const TV=window.__TV|0,TUNP=[],TUNX=new Map(),TUNU=window.__TUNU||(window.__TUNU={uInvW:{value:new THREE.Matrix4()}});")
rep("renderSaved();setMode('one');\n","renderSaved();setMode('one');\n"+P+"\n")
rep("<title>名前からできるまち</title>","<title>トンネル 比較</title>\n<meta name=\"claude:search\" content=\"名前からできるまちのトンネル（坑門）の比較用試作ページ。今のトンネルと、コンクリートの面壁型、明治のれんが・石積み、夜の灯り付き、草の土手から突き出すベルマウス型の4案を切り替え、季節・昼夜・カメラ位置を変えて見比べる。車や電車が坑口に入っていく様子も見られる低ポリゴンの3Dのまち。\">")
open(D+'index.html','w',encoding='utf-8').write(src)
print('ok',len(src))
