# builds the three live pages from a frozen copy of the app (index_orig.html). The app itself is never touched.
#   train.html  電車まわり   #C0 = the app unchanged, #C1..#C3 = every train/station/crossing fix + the crossing-sign variant
#   fire.html   花火まわり   #B0 = unchanged, #B1..#B3 = winter fix + launch-site variant
#   misc.html   その他       #A0..#A3 the pagoda at night, #D0..#D3 the chimneys
import hashlib,json,sys
D='/home/user/proposals/newparts/';S=D+'src/'
ORIG=open(D+'index_orig.html',encoding='utf-8').read()
print('source md5',hashlib.md5(ORIG.encode('utf-8')).hexdigest())
R=lambda f:open(S+f,encoding='utf-8').read()
FIX=open('/home/user/review/issues/66_flicker_wall/fix.py',encoding='utf-8').read();ns={};exec(FIX[FIX.index('MAIN=['):FIX.index('# Tunnel v3')],ns);FIXM=ns['MAIN']
class P:
  def __init__(s):s.t=ORIG
  def rep(s,a,b,cnt=1):
    assert s.t.count(a)==cnt,(a[:90],s.t.count(a));s.t=s.t.replace(a,b)
def common(p,cfg):
  p.rep("  R3.buildGen=function*(T){WT.yc=0;","  R3.buildGen=function*(T){WT.yc=0;"+R('common.js')+R('house.js'))
  p.rep("if(!reduce.matches)(R3.still?anim.filter(f=>f.live):anim).forEach(f=>f(t));","if(!reduce.matches&&!window.__simHold)(R3.still?anim.filter(f=>f.live):anim).forEach(f=>f(t));")
  p.rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,","    if(!window.__npLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
  p.rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [newparts] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__npLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__npLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N});window.__R3=R3;""")
  p.rep("    yield;flush(world);flushI(world);","    yield;flush(world);flushI(world);window.__npFlush=(window.__npFlush||0)+1;NPHfin();npClear();")
  p.rep("renderSaved();setMode('one');\n}\n</script>","renderSaved();setMode('one');\nwindow.__NPCFG="+json.dumps(cfg,ensure_ascii=False)+";\n"+R('panel.js')+"\n}\n</script>")
  p.rep("<title>名前からできるまち</title>","<title>"+cfg['title']+"</title>\n<meta name=\"claude:search\" content=\""+cfg['search']+"\">")

def train():
  meta=json.load(open(S+'train_cfg.json',encoding='utf-8'));p=P();common(p,meta)
  # fix.py (issue 66) applied only when fixed (#C1+); #C0 keeps the app's lines
  o,n=FIXM[0];p.rep(o,"if(NPF){"+n+"}else{"+o+"}")
  o,n=FIXM[1];p.rep(o,"if(NPF){"+n+"}else{"+o+"}")
  o,n=FIXM[2];p.rep(o,"if(NPF){"+n+"}else{"+o+"}")
  o,n=FIXM[3];assert o.startswith('if(w===1||w===3)') and n.startswith('if(w===1||w===3)');p.rep(o,"if(w===1||w===3)(NPF?"+n[len('if(w===1||w===3)'):-1]+":"+o[len('if(w===1||w===3)'):-1]+");")
  o,n=FIXM[4];p.rep(o,"if(NPF){M(new THREE.BoxGeometry(L-.02,.016,.15),roof,cx,.258,TZ);[-1,1].forEach(s=>NPbogie(cx,s))}else{"+o+"}")
  o,n=FIXM[5];p.rep(o,"if(NPF){"+n+"}else{"+o+"}")
  # the line: shifted .09 towards the platform when fixed (gap 1 cm); ballast cut back clear of the platform; sleepers as wide as the train is narrow
  p.rep("const TZ=-.5,stc=T.pal.r[1]","const TZ0=-.5,TZ=NPF?-.41:-.5,stc=T.pal.r[1]")
  p.rep("const track=(x0,x1,y0)=>{const L=x1-x0,cx=(x0+x1)/2;B(L,.006,.3,'#8a847a',cx,y0,TZ,{},false);for(let q=0;q<Math.round(L/.075);q++)B(.025,.008,.24,'#7a6a58',",
        "const track=(x0,x1,y0,cut)=>{const L=x1-x0,cx=(x0+x1)/2;if(NPF&&cut){const z0=TZ-.15,z1=-.315;B(L,.006,z1-z0,'#8a847a',cx,y0,(z0+z1)/2,{},false)}else B(L,.006,.3,'#8a847a',cx,y0,TZ,{},false);for(let q=0;q<Math.round(L/.075);q++)B(.025,.008,NPF?.17:.24,'#7a6a58',")
  p.rep("B(1.92,.01,.36,'#9c968c',0,.03,TZ,{},false);track(-.96,.96,.04);","if(NPF){const z0=TZ-.18,z1=-.315;B(1.92,.01,z1-z0,'#9c968c',0,.03,(z0+z1)/2,{},false);track(-.96,.96,.04,1)}else{B(1.92,.01,.36,'#9c968c',0,.03,TZ,{},false);track(-.96,.96,.04)}")
  p.rep("R.cells.every(c=>Math.abs(rc(c)[1]-TZ)<.1)","R.cells.every(c=>Math.abs(rc(c)[1]-TZ0)<.1)")
  p.rep("xs={neg:-.96,pos:.96},xg=[];","xs={neg:-.96,pos:.96},xg=[],XC=[];"+R('train_xing.js')+R('rail_fix.js'))
  # [rail-fix] (#C1+): crossing deck at rail-top height, rails through it at the track's height; no centre dash under it; catenary details; the plot's 4 cm strips; end anchors; cars ride the deck
  p.rep("if(c.t==='road'){B(1,.008,.34,'#4c5058',lx,.012,TZ,{},false);[-1,1].forEach(e=>B(1,.003,.02,'#e9e3c8',lx,.02,TZ+e*.13,{},false));",
        "if(c.t==='road'){if(NPF)RFdeck(lx,topY(c)-y,R.end==='tunnel'&&c===R.cells[R.cells.length-1]?sg:0,Math.min(rc(c)[1]+.5-TZ,TZ-rc(c)[1]+.5));else{B(1,.008,.34,'#4c5058',lx,.012,TZ,{},false);[-1,1].forEach(e=>B(1,.003,.02,'#e9e3c8',lx,.02,TZ+e*.13,{},false))}")
  p.rep("if(c.t==='road'){if(c.dir!=='x'){const al=c.dir==='i';box(al?.3:.05","if(c.t==='road'){if(c.dir!=='x'){const al=c.dir==='i';if(!(NPF&&c.rail))box(al?.3:.05")
  p.rep("rod(lx,.43,TZ-.2,lx,.5,TZ-.1,.004,stl)}","rod(lx,.43,TZ-.2,lx,.5,TZ-.1,.004,stl);if(NPF)RFmast(lx)}")
  p.rep("add(new THREE.BoxGeometry(1,.004,.004),'#3b3f46',lx,.47,TZ,{},false);add(new THREE.BoxGeometry(1,.003,.003),'#3b3f46',lx,.5,TZ-.02,{},false)});",
        "if(NPF){const cl=c===R.cells[R.cells.length-1]&&!(R.end==='tunnel'||(!tunnels&&R.end==='edge'));RFwire(cl&&sg<0?x0+.085:x0,cl&&sg>0?x1-.085:x1)}else{add(new THREE.BoxGeometry(1,.004,.004),'#3b3f46',lx,.47,TZ,{},false);add(new THREE.BoxGeometry(1,.003,.003),'#3b3f46',lx,.5,TZ-.02,{},false)}});")
  p.rep("B(.037,.012,.244,'#ffffff',bx,.114,TZ,{},false)}","B(.037,.012,.244,'#ffffff',bx,.114,TZ,{},false);if(NPF)RFend(xe,sg)}")
  p.rep("rod(mx,.43,TZ-.2,mx,.5,TZ-.1,.004,stl)}","rod(mx,.43,TZ-.2,mx,.5,TZ-.1,.004,stl);if(NPF)RFmast(mx)}")
  p.rep("add(new THREE.BoxGeometry(1.92,.004,.004),'#3b3f46',0,.47,TZ,{},false);add(new THREE.BoxGeometry(1.92,.003,.003),'#3b3f46',0,.5,TZ-.02,{},false);",
        "if(NPF){const ee=k=>{const E=ext&&ext[k];return !E?.96:E.cells.length||E.end==='tunnel'?1:!E.open?.915:.96};RFwire(-ee('neg'),ee('pos'));if(ext)[['neg',-1],['pos',1]].forEach(([k,sg])=>{if(ext[k].cells.length)RFgap(sg)});RFP.mesh(g)}else{add(new THREE.BoxGeometry(1.92,.004,.004),'#3b3f46',0,.47,TZ,{},false);add(new THREE.BoxGeometry(1.92,.003,.003),'#3b3f46',0,.5,TZ-.02,{},false)}")
  p.rep("return {x:a[0],z:a[1],y:cy0(sg.c),hx:hx/hn,hz:hz/hn,","const _rh=window.__rfH?window.__rfH(a[0],a[1],hx/hn,hz/hn):[0,0];return {x:a[0],z:a[1],y:cy0(sg.c)+_rh[0],pt:-_rh[1],hx:hx/hn,hz:hz/hn,")
  p.rep("c.car.position.set(p.x,p.y,p.z);c.car.rotation.y=Math.atan2(p.hx,p.hz);","c.car.position.set(p.x,p.y,p.z);c.car.rotation.order='YXZ';c.car.rotation.y=Math.atan2(p.hx,p.hz);c.car.rotation.x=p.pt||0;")
  p.rep("[-1,1].forEach(e=>B(1,.012,.012,'#c3c7cd',lx,.02,TZ+e*.07,{metalness:.7,roughness:.3},false));\n                /* crossing barriers on both kerbs: black-and-yellow posts, a signal with two red lamps and an arm that lowers while the train is near */\n                [[-1,1],[1,-1]].forEach(([e,f])=>{const px=lx+e*.42,pz=TZ+f*.24;",
        "[-1,1].forEach(e=>B(1,.012,.012,'#c3c7cd',lx,NPF?RBOT:.02,TZ+e*.07,{metalness:.7,roughness:.3},false));\n                {g.updateMatrix();window.__npFoc['xing'+Object.keys(window.__npFoc).filter(k=>k.startsWith('xing')).length]={p:new THREE.Vector3(lx,topY(c)-y+.1,TZ).applyMatrix4(g.matrix),face}}\n                /* crossing barriers on both kerbs: black-and-yellow posts, a signal with two red lamps and an arm that lowers while the train is near */\n                if(NPF)NPX(lx,c,R.end==='tunnel'&&c===R.cells[R.cells.length-1]?sg:0);else [[-1,1],[1,-1]].forEach(([e,f])=>{const px=lx+e*.42,pz=TZ+f*.24;")
  p.rep("const xe=sg*(1+R.cells.length);xs[key]=xe;","const xe=sg*(1+R.cells.length);xs[key]=NPF&&R.end==='tunnel'?xe-sg*.072:xe;")
  # bus stop: the pole behind the sign disc
  # the bus-stop bench: the app's seat floated at .1 with nothing under it, half off the forecourt slab; on the slab now, on two legs
  p.rep("B(.12,.01,.04,'#7d858f',.48,.1,.8)}","B(.12,.01,.04,'#7d858f',NPF?.3:.48,.1,.8);if(NPF)[.255,.345].forEach(x=>B(.01,.058,.03,'#7d858f',x,.042,.8).userData.np=1)}")
  p.rep("CY(.006,.006,.22,6,'#9aa0a6',.4,.03,.78);","CY(.006,.006,NPF?.23:.22,6,'#9aa0a6',.4,NPF?.042:.03,NPF?.769:.78).userData.np=NPF?1:0;")
  # clocks: the clock tower's own face texture (clockTex / clockNow), on both faces of the platform clock and on the station house clock (whose fixed 3:00 hands go)
  p.rep("const ck=add(new THREE.CylinderGeometry(.035,.035,.012,20).rotateX(Math.PI/2),'#ffffff',.3,.38,PZ-.08,{flatShading:false});add(new THREE.TorusGeometry(.035,.005,6,20),'#2b2e36',.3,.38,PZ-.08,{},false);",
        "const ck=add(new THREE.CylinderGeometry(.035,.035,.012,20).rotateX(Math.PI/2),'#ffffff',.3,.38,PZ-.08,{flatShading:false});add(new THREE.TorusGeometry(.035,.005,6,20),'#2b2e36',.3,.38,PZ-.08,{},false);"
        "if(NPF){[1,-1].forEach(s=>{const m=npDial(.029,lit,T);m.position.set(.3,.38,PZ-.08+s*.006);m.rotation.y=s>0?0:Math.PI;g.add(m)})}")
  p.rep("[[0,.025],[.018,0]].forEach(([a,b])=>{const h=add(","if(NPF){const m=npDial(.033,lit,T);m.position.set(0,.43,cz-.004);g.add(m)}else [[0,.025],[.018,0]].forEach(([a,b])=>{const h=add(")
  # the train
  p.rep("const M=(geo,m,x,y,z)=>{const o=new THREE.Mesh(geo,m);o.position.set(x,y,z);o.castShadow=true;tr.add(o);return o};","const M=(geo,m,x,y,z)=>{const o=new THREE.Mesh(geo,m);o.position.set(x,y,z);o.castShadow=true;tr.add(o);return o};"+R('train_tr.js'))
  p.rep("if(ci===1){M(new THREE.BoxGeometry(.06,.01,.06),dark,cx,.272,TZ);","if(ci===1&&NPF)NPpanto(cx);else if(ci===1){M(new THREE.BoxGeometry(.06,.01,.06),dark,cx,.272,TZ);")
  p.rep("[-1,1].forEach(z=>M(SPH(.01,8,6),TM('#fff6c8',{emissive:'#fff2a8',emissiveIntensity:lit?1.5:.2}),nx+s*.028,.13,TZ+z*.055))","if(NPF)NPlights(s,nx);else [-1,1].forEach(z=>M(SPH(.01,8,6),TM('#fff6c8',{emissive:'#fff2a8',emissiveIntensity:lit?1.5:.2}),nx+s*.028,.13,TZ+z*.055))")
  p.rep("tr.position.y=-.038;","tr.position.y=NTY;{g.updateMatrix();const W=(a,b,c)=>new THREE.Vector3(a,b,c).applyMatrix4(g.matrix),F=window.__npFoc;F.station={p:W(0,.2,-.2),face};F.gap={p:W(-.3,.14,-.315),face};F.panto={p:W(0,.42,TZ),face};F.endA={p:W(-.66,.15,TZ),face};F.endB={p:W(.66,.15,TZ),face};F.clockP={p:W(.3,.38,-.27),face};F.clockH={p:W(0,.43,.5),face};F.bus={p:W(.4,.22,.78),face}}")
  p.t=p.t.replace("F.clockP={p:W(.3,.38,-.27),face}","F.clockP={p:W(.3,.38,-.27),face}")
  p.rep("anim.push(t=>{const u=(t%per)/per;","if(NPF)NPanim(oN,oP,aN,aP);else anim.push(t=>{const u=(t%per)/per;")
  # cars and the crossing (fixed only): stop at the line while the warning is on or the gates are not fully up; enter only with room beyond; never stop on the track
  p.rep("        CARS.forEach((c,a)=>{const b=blk[a];if(b>=0&&!(blk[b]===a&&a<b))return;const sg=c.seg;",
        "        CARS.forEach((c,a)=>{const b=blk[a];if(b>=0&&!(blk[b]===a&&a<b))return;const sg=c.seg;const xq=NPF&&XING.length?NPxq(c):null;if(xq&&xq.hold){c.held=1;return}c.held=0;")
  p.rep("if(!sg.kind&&link(sg.c,sg.dout)&&SIG.has(nb(sg.c,sg.dout))&&!SIG.has(sg.c)&&","if(!(xq&&xq.on)&&!sg.kind&&link(sg.c,sg.dout)&&SIG.has(nb(sg.c,sg.dout))&&!SIG.has(sg.c)&&")
  p.rep("if(!sg.kind&&link(sg.c,sg.dout)&&c.s>sg.len-.53){const n=nb(sg.c,sg.dout);if(XR.has(n))","if(!(xq&&xq.on)&&!sg.kind&&link(sg.c,sg.dout)&&c.s>sg.len-.53){const n=nb(sg.c,sg.dout);if(XR.has(n))")
  p.rep("      CARS.forEach(c=>{c.p=pose(c)});\n","      CARS.forEach(c=>{c.p=pose(c)});window.__npCars=CARS;\n"+R('train_cars.js'))
  open(D+'train.html','w',encoding='utf-8').write(p.t);print('train ok',len(p.t))

def fire():
  meta=json.load(open(S+'fire_cfg.json',encoding='utf-8'));p=P();common(p,meta)
  MF={};exec(open(D+'main_fix_fw3d.py',encoding='utf-8').read(),MF)  # the main fix (fireworks package) is the one source of the 3D burst and the launch-boat clearance code
  t=p.t;a=t.index("const yb=new THREE.Group();yb.position.x=.4;pg.add(yb);");b=t.index("yb.add(pl)}",a)+len("yb.add(pl)}")
  body=t[a+len("const yb=new THREE.Group();yb.position.x=.4;pg.add(yb);"):b]
  p.t=t[:a]+"const yb=mkYB();yb.position.x=.4;pg.add(yb);const dy=.072,dark=mat('#5a3a22');"+t[b:]
  p.rep("return new THREE.CanvasTexture(c)})();\n      for(let b=0;b<3;b++){const q=rng(T.seed+b*3)",
        "return new THREE.CanvasTexture(c)})();\n      /* the app's yakatabune, as a function so the comparison can place it as a spectator boat */const mkYB=(light=true,fx=false)=>{/* fx (the comparison's spectator boats only): top rails 12 mm thick (3 mm inside the posts' faces), end beams and boards stop at the side rails, lower boards 3 mm off the deck, one roof half 16 mm shorter, gables 4 mm inside the roof's ends, so no two faces share a plane */const yb=new THREE.Group();"+body.replace("new THREE.Mesh(TR(new THREE.BoxGeometry(cx1-cx0,.04,.006),(cx0+cx1)/2,dy+.02,sd*hw),post)","new THREE.Mesh(TR(new THREE.BoxGeometry(cx1-cx0,fx?.037:.04,.006),(cx0+cx1)/2,dy+(fx?.0215:.02),sd*hw),post)").replace("yb.add(new THREE.Mesh(TR(new THREE.BoxGeometry(cx1-cx0+.02,.014,.014),(cx0+cx1)/2,dy+ph,sd*hw),post))","yb.add(new THREE.Mesh(TR(new THREE.BoxGeometry(cx1-cx0+(fx?.024:.02),.014,fx?.012:.014),(cx0+cx1)/2,dy+ph,sd*hw),post))").replace("[cx0,cx1].forEach(x=>yb.add(new THREE.Mesh(TR(new THREE.BoxGeometry(.014,.014,hw*2),x,dy+ph,0),post),new THREE.Mesh(TR(new THREE.BoxGeometry(.006,.04,hw*2),x,dy+.02,0),post)));","[cx0,cx1].forEach(x=>yb.add(new THREE.Mesh(TR(new THREE.BoxGeometry(fx?.012:.014,.014,hw*2-(fx?.012:0)),x,dy+ph,0),post),new THREE.Mesh(TR(new THREE.BoxGeometry(.006,fx?.037:.04,hw*2-(fx?.006:0)),x,dy+(fx?.0215:.02),0),post)));").replace("const g=new THREE.BoxGeometry(RL,.016,rw);","const g=new THREE.BoxGeometry(RL-(fx&&sd>0?.016:0),.016,rw);").replace("g.translate(x,dy+ph+.005,0);","g.translate(x+(fx?(x<0?.004:-.004):0),dy+ph+.005,0);").replace("{const pl=new THREE.PointLight('#ffa850',.7,.9,1.6);","if(light){const pl=new THREE.PointLight('#ffa850',.7,.9,1.6);")+"return yb};\n      "+MF['FIT_JS']+R('fire.js')+"\n      for(let b=0;b<3;b++){const q=rng(T.seed+b*3)")
  p.rep("const sx=site?WX(site.i)+.5:0,sz=site?WX(site.j)+.5:0,y0=site&&!isW(site)?site.e*STEP:WY;","const NL=NPB&&NPB<4&&site?NPlaunch(site,b):null,FP=NPB===4&&site&&FWsel.get(site),sx=NL?NL.x:FP?FP.x:site?WX(site.i)+.5:0,sz=NL?NL.z:FP?FP.z:site?WX(site.j)+.5:0,y0=NL?NL.y:site&&!isW(site)?site.e*STEP:WY;")
  # [fw3d] #E1/#E2 the 3D burst, #B1..#B4 the launch-boat clearance (#B4: the app's yakatabune with main's fix); the strings come from main_fix_fw3d.py
  p.rep(MF['O_RAYS'],"const cM=new THREE.Color(),pe=NPE===2&&b===1;if(NPE){"+MF['N_LOOP']+"}else{"+MF['O_RAYS']+"}")
  p.rep(MF['O_QUAT'],"if(!NPE)"+MF['O_QUAT'])
  p.rep(MF['O_UPD'],"if(NPE)"+MF['N_UPD']+"else{"+MF['O_UPD']+"}")
  p.rep(MF['O_SAIL0'],MF['N_SAIL0']);p.rep(MF['O_SAIL1'],MF['N_SAIL1'])
  p.rep(MF['O_SITE'],"site=rk.length?(NPB&&NPB!==2?FWpick(rk,"+MF['IDX']+",NPB===4?FWyb:FWbar,NPB!==4):rk["+MF['IDX']+"]):null;")
  p.rep(MF['O_ROT'],MF['N_ROT'])
  p.rep("anim.push(t=>{const u=reduce.matches?.55:((t/P+ph)%1),","anim.push(NPfwT(t=>{const u=reduce.matches?.55:((t/P+ph)%1),")
  p.rep("tg.attributes.color.needsUpdate=true})}}","tg.attributes.color.needsUpdate=true}))}}")
  p.rep("const burst=new THREE.Group();burst.add(lines,tips,core);","const burst=new THREE.Group();burst.add(lines,tips,core);burst.userData.fwb=1;")
  p.rep("burst.position.set(sx,by,sz);world.add(burst);","burst.position.set(sx,by,sz);world.add(burst);window.__npFoc['burst'+b]={p:burst.position.clone(),face:0};")
  p.rep("if(site){const w=isW(site),pg=new THREE.Group();if(w){","if(NL){burst.userData.pad=NL.pad;if(b===2)NPspect()}else if(site){const w=isW(site),pg=new THREE.Group();if(w){")
  p.rep("world.add(pg);pg.userData.f=flash;","world.add(pg);if(w)NPfp('yb',pg.position.x,pg.position.z,pg.rotation.y,FWyb);{const k=Object.keys(window.__npFoc).filter(s=>s.startsWith('launch')).length;window.__npFoc['launch'+k]={p:pg.position.clone().setY(pg.position.y+.1),face:pg.rotation.y};if(w&&!window.__npFoc.boat0)window.__npFoc.boat0=window.__npFoc['launch'+k]}pg.userData.f=flash;")
  # the season's own name for the fireworks in the town's description and the collection (winter: 冬花火; spring/autumn: 花火)
  p.rep("if(f.includes('nocloud')&&T.time==='夜')return '雲ひとつない夜空';return t};","if(f.includes('nocloud')&&T.time==='夜')return '雲ひとつない夜空';return window.__NP&&window.__NP.fw&&t==='夏祭りの花火'?(T.season==='冬'?'冬花火':T.season==='夏'?t:'花火'):t};")
  open(D+'fire.html','w',encoding='utf-8').write(p.t);print('fire ok',len(p.t))

def misc():
  meta=json.load(open(S+'misc_cfg.json',encoding='utf-8'));p=P();common(p,meta)
  p.rep("const px=-.66,pz=-.38;B(.42,.06,.42,stone,px,T6,pz);let y=T6+.06;","const px=-.66,pz=-.38;B(.42,.06,.42,stone,px,T6,pz);let y=T6+.06;const NPst=[];")
  p.rep("lit&&t%2?winLit:'#f3ede0',px+Math.sin(a)*(w/2+.004),y+h*.5,pz+Math.cos(a)*(w/2+.004),lit&&t%2?emis:{},false).rotation.y=a}","lit&&t%2&&!NPA?winLit:NPA?'#7a4a2e':'#f3ede0',px+Math.sin(a)*(w/2+.004),y+h*.5,pz+Math.cos(a)*(w/2+.004),lit&&t%2&&!NPA?emis:{},false).rotation.y=a}")
  p.rep("y+=h;B(w+.04,.02,w+.04,'#5a321e',px,y,pz);","y+=h;NPst.push([w,y]);B(w+.04,.02,w+.04,'#5a321e',px,y,pz);")
  p.rep("for(let r=0;r<7;r++)add(new THREE.TorusGeometry(.02,.004,5,12).rotateX(Math.PI/2),gold,px,y+.07+r*.028,pz);add(SPH(.015,10,8),gold,px,y+.33,pz)}",
        "for(let r=0;r<7;r++)add(new THREE.TorusGeometry(.02,.004,5,12).rotateX(Math.PI/2),gold,px,y+.07+r*.028,pz);add(SPH(.015,10,8),gold,px,y+.33,pz);"+R('pagoda.js')+"}")
  p.rep("chim:!apt&&R()<.4,","chim:!apt&&((r,v)=>v===1?r<.08&&(T.ter==='山あい'||T.season==='冬'||T.fx.has('snow')):v>=2?false:r<.4)(R(),(window.__NP||{}).D|0),")
  p.rep("if(o.chim){box(.09,.3,.09,x0-w*.25,zt+.05,z0-d*.2,'#9a5f48');box(.12,.04,.12,x0-w*.25,zt+.35,z0-d*.2,'#5b3b30')}",
        "if(o.chim){box(.09,.3,.09,x0-w*.25,zt+.05,z0-d*.2,'#9a5f48');box(.12,.04,.12,x0-w*.25,zt+.35,z0-d*.2,'#5b3b30');if(NPD===1)window.__npInfo.chim=(window.__npInfo.chim||0)+1}if(NPD>=2)NPhouse(o,c,x0,ty,z0,w,d,y0,zt,door,al,Lr,Wr,Hr);NPfh(x0,ty,z0,door,c);")
  open(D+'misc.html','w',encoding='utf-8').write(p.t);print('misc ok',len(p.t))
for f in (sys.argv[1:] or ['train','fire','misc']):globals()[f]()
