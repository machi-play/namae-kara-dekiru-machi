#!/usr/bin/env python3
# writes chk/main_rail_xing_fix.py (the app fix) from src/rail_fix.js + the replacement list below
import json
D='/home/user/proposals/newparts/'
RF=open(D+'src/rail_fix.js',encoding='utf-8').read()
arm_old="const arm=new THREE.Group();arm.position.set(px,.12,pz);g.add(arm);for(let q=0;q<6;q++){const m=new THREE.Mesh(new THREE.BoxGeometry(.07,.012,.012),mat(q%2?'#1d1f24':'#f3c623'));m.position.set(-e*(.04+q*.07),0,f*.02);m.castShadow=true;arm.add(m)}"
arm_new=("/* the barrier machine stands on its own beside the warning post (outboard on the pavement; by a tunnel mouth tucked close to the post), the arm on a hub on its front, "
 "clear of the lamps; raised it stands at 88.8 deg beside them; lowered it covers the pavement and the entering lane to the centre line */"
 "const yb=topY(c)-y+.035,uh=e===ts?.024:.072,mw=e===ts?.02:.03,Lr=(e===ts?.39:.40)+uh,mx=px+e*uh;B(mw,.1,.06,'#f3c623',mx,yb,pz+f*.015);B(mw,.012,.06,'#1d1f24',mx,yb+.1,pz+f*.015);"
 "const arm=new THREE.Group();arm.position.set(mx,yb+.085,pz+f*.054);arm.userData.up=1.55;g.add(arm);const am=(geo,cc,ax,ay,az)=>{const m=new THREE.Mesh(geo,mat(cc));m.position.set(ax,ay,az);m.castShadow=true;arm.add(m)};"
 "am(new THREE.CylinderGeometry(.009,.009,.012,14).rotateX(Math.PI/2),'#1d1f24',0,0,-f*.003);am(new THREE.BoxGeometry(e===ts?.012:.016,e===ts?.02:.024,.012),'#4a4d52',e*(e===ts?.004:.0165),e===ts?-.0185:-.014,0);"
 "{const n=Math.max(1,Math.round((Lr-.0085)/.07)),sl=(Lr-.0085)/n;for(let q=0;q<n;q++)am(new THREE.BoxGeometry(sl,.012,.012),q%2?'#1d1f24':'#f3c623',-e*(.0085+(q+.5)*sl),0,0)}")
P=[
 ("R3.buildGen=function*(T){WT.yc=0;","R3.buildGen=function*(T){WT.yc=0;window.__rfX=[];"),
 ("xs={neg:-.96,pos:.96},xg=[];","xs={neg:-.96,pos:.96},xg=[];\n"+RF),
 ("if(c.t==='road'){if(c.dir!=='x'){const al=c.dir==='i';box(al?.3:.05","if(c.t==='road'){if(c.dir!=='x'){const al=c.dir==='i';if(!c.rail)box(al?.3:.05"),
 ("if(c.t==='road'){B(1,.008,.34,'#4c5058',lx,.012,TZ,{},false);[-1,1].forEach(e=>B(1,.003,.02,'#e9e3c8',lx,.02,TZ+e*.13,{},false));[-1,1].forEach(e=>B(1,.012,.012,'#c3c7cd',lx,.02,TZ+e*.07,{metalness:.7,roughness:.3},false));",
  "if(c.t==='road'){RFdeck(lx,topY(c)-y,R.end==='tunnel'&&c===R.cells[R.cells.length-1]?sg:0,Math.min(rc(c)[1]+.5-TZ,TZ-rc(c)[1]+.5));[-1,1].forEach(e=>B(1,.012,.012,'#c3c7cd',lx,RBOT,TZ+e*.07,{metalness:.7,roughness:.3},false));"),
 ("[[-1,1],[1,-1]].forEach(([e,f])=>{const px=lx+e*.42,pz=TZ+f*.24;","[[-1,1],[1,-1]].forEach(([e,f])=>{/* posts beyond the pavement's grade (it meets the pavement .28 from the track); by a tunnel mouth the post stands at .39 and its lamps hang 4 cm to the road side, clear of the portal */const ts=R.end==='tunnel'&&c===R.cells[R.cells.length-1]?sg:0,px=lx+e*(e===ts?.39:.40),hx=px-(e===ts?e*.04:0),pz=TZ+f*.30;"),
 ("B(.09,.03,.014,'#1d1f24',px,.21,pz+f*.012,{},false);","B(.09,.03,.014,'#1d1f24',hx,.21,pz+f*.012,{},false);"),
 ("emissiveIntensity:0}),px+m*.028,.225,pz+f*.022,{},false);lm.userData.m=m;xg.push(lm)});","emissiveIntensity:0}),hx+m*.028,.225,pz+f*.022,{},false);lm.userData.m=m;xg.push(lm)});"),
 (arm_old,arm_new),
 ("o.rotation.z+=((cl?0:-o.userData.e*1.4)-o.rotation.z)*.08","o.rotation.z+=((cl?0:-o.userData.e*(o.userData.up||1.4))-o.rotation.z)*.08"),
 ("rod(lx,.43,TZ-.2,lx,.5,TZ-.1,.004,stl)}","rod(lx,.43,TZ-.2,lx,.5,TZ-.1,.004,stl);RFmast(lx)}"),
 ("add(new THREE.BoxGeometry(1,.004,.004),'#3b3f46',lx,.47,TZ,{},false);add(new THREE.BoxGeometry(1,.003,.003),'#3b3f46',lx,.5,TZ-.02,{},false)});",
  "{const cl=c===R.cells[R.cells.length-1]&&!(R.end==='tunnel'||(!tunnels&&R.end==='edge'));RFwire(cl&&sg<0?x0+.085:x0,cl&&sg>0?x1-.085:x1)}});"),
 ("B(.037,.012,.244,'#ffffff',bx,.114,TZ,{},false)}","B(.037,.012,.244,'#ffffff',bx,.114,TZ,{},false);RFend(xe,sg)}"),
 ("rod(mx,.43,TZ-.2,mx,.5,TZ-.1,.004,stl)}","rod(mx,.43,TZ-.2,mx,.5,TZ-.1,.004,stl);RFmast(mx)}"),
 ("add(new THREE.BoxGeometry(1.92,.004,.004),'#3b3f46',0,.47,TZ,{},false);add(new THREE.BoxGeometry(1.92,.003,.003),'#3b3f46',0,.5,TZ-.02,{},false);",
  "{const ee=k=>{const E=ext&&ext[k];return !E?.96:E.cells.length||E.end==='tunnel'?1:!E.open?.915:.96};RFwire(-ee('neg'),ee('pos'));if(ext)[['neg',-1],['pos',1]].forEach(([k,sg])=>{if(ext[k].cells.length)RFgap(sg)});RFP.mesh(g)}"),
 ("return {x:a[0],z:a[1],y:cy0(sg.c)+(br?br.h:0),pt:br?-Math.atan(br.k*(br.al?hx:hz)/hn):0,",
  "const _rh=window.__rfH?window.__rfH(a[0],a[1],hx/hn,hz/hn):[0,0];return {x:a[0],z:a[1],y:cy0(sg.c)+(br?br.h:0)+_rh[0],pt:br?-Math.atan(br.k*(br.al?hx:hz)/hn):-_rh[1],"),
 ("c.car.rotation.y=Math.atan2(p.hx,p.hz);c.car.rotation.x=p.pt;","c.car.rotation.order='YXZ';c.car.rotation.y=Math.atan2(p.hx,p.hz);c.car.rotation.x=p.pt;"),
]
src='''#!/usr/bin/env python3
"""Exact-once fix for the app (name-town/index.html): level crossings, overhead line and line ends.  usage: main_rail_xing_fix.py IN.html OUT.html
 - crossing: deck at rail-top height (rails continuous through road and pavements, crossing panels flush, one even grade to the cell's edge each side),
   posts beyond the pavement's grade, a separate barrier machine beside each warning post (arm off the post, clear of the lamps, raised 88.8 deg,
   covering pavement + entering lane), cars ride over the deck (height + pitch from the axles; car Euler order YXZ so pitch is about the car's own axis)
 - overhead line: messenger straight above the contact wire and hung under each bracket, droppers, steady arms; the plot's 4 cm strips filled (track + wires)
 - dead ends: wires end in insulators on an end mast beyond the buffer stop, guy wire to a ground anchor
Asserts every pattern occurs exactly once; writes OUT (never touches IN unless OUT is the same path)."""
import sys,json
P=json.loads(%s)
i,o=sys.argv[1:3];t=open(i,encoding='utf-8').read()
for a,b in P:
  n=t.count(a);assert n==1,(n,a[:100]);t=t.replace(a,b)
open(o,'w',encoding='utf-8').write(t);print('ok',len(P),'replacements ->',o)
'''
open(D+'chk/main_rail_xing_fix.py','w',encoding='utf-8').write(src%repr(json.dumps(P,ensure_ascii=False)))
