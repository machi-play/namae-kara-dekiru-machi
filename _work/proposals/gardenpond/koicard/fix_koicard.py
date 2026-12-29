#!/usr/bin/env python3
"""日本庭園の池 (on top of fix_gardenpond.py --variant 3, 錦鯉5ひき): 「鯉のカードを作ろう」「鯉が少しういているように見えるかも？水の上から」「雪見灯籠に穴が開いて無くて違和感」.
- Tap a koi: its own card opens (錦鯉（紅白）, 大正三色, 昭和三色, 丹頂, 白写り), pointing at the fish and following it; a few rings spread over it.
  A koi is found on the screen (within 22 px of its body, snout to tail) under a tap whose hit is the pond, so the water surface over it is no obstacle.
  A tap on open water keeps its old reaction, now working with the one-mesh koi: they all come to the spot, a little quicker, and wait there a moment.
- Under the water: the koi are drawn before the water, so its tint, ripples and shine lie over them, and once more over it at opacity KO.
  --look 1 少し深く: a centimetre deeper, a light tint (KO .6).  --look 2 水の色をかぶせる: a little deeper, a stronger tint (KO .4) and a faint shadow of each koi on the bed.
- The 雪見灯籠's 火袋 becomes a hollow stone box with a window through its front (toward the pond) and back: --window square 四角い窓, --window lattice 丸窓に格子.
  Lit, a warm light stands inside and shows through the windows.
usage: fix_koicard.py --look 1|2 --window square|lattice [--src IN] -o OUT  |  --check [--src IN]
(IN: main with fix_gardenpond.py --variant 3 applied; without --src that is made from main)"""
import argparse,os,sys
MAIN='/home/user/name-town/index.html'
A=[]
def R(old,new):A.append((old,new))
# depth
R("ky0=wy-.017,KD=.004;","ky0=wy-@@DEP@@,KD=.004;")
# drawn under the water, then over it at KO; the koi's state for the tap
R("          const km=new THREE.Mesh(kg,new THREE.MeshStandardMaterial({map:tx,vertexColors:true,transparent:true,side:THREE.DoubleSide,roughness:.36,metalness:0}));\n          km.frustumCulled=false;km.renderOrder=2;km.userData.nosnow=1;km.userData.rvStill=1;world.add(km);",
"          /* under the water: drawn before the water (renderOrder 0), so the surface's tint, ripples and shine lie over them, then once more over the water at KO, so they stay clear */\n"
"          const KO=@@KO@@,kM=new THREE.MeshStandardMaterial({map:tx,vertexColors:true,transparent:true,side:THREE.DoubleSide,roughness:.36,metalness:0}),km=new THREE.Mesh(kg,kM),kt=new THREE.Mesh(kg,kM.clone());kt.material.opacity=KO;kt.material.depthWrite=false;\n"
"          [km,kt].forEach((m,i)=>{m.frustumCulled=false;m.renderOrder=i*2;m.userData.nosnow=1;m.userData.rvStill=1;world.add(m)});@@SH@@\n"
"          /* for a tap: which koi is where (koiAt), and come(x,z): each koi makes for a spot round a touch on the water (open water deep enough for it, clear of the lotus; by the bank, the nearest such spot toward the middle), a little quicker; how many come */\n"
"          km.userData.koi={KS,KN,wy,A1,A2,come:(x,z)=>{let n=0;KS.forEach(s=>{for(const f of [0,.2,.4,.6])for(const r of [.05,.08,.11])for(let j=0;j<8;j++){const a=(s.k/NK+j/8)*6.283,px=x+(cx-x)*f+Math.cos(a)*r,pz=z+(cz-z)*f+Math.sin(a)*r;\n"
"            if([[0,0],[.04,0],[-.04,0],[0,.04],[0,-.04]].every(([u,v])=>deep(px+u,pz+v,s.ky))&&lotD(px,pz)>.06&&KS.every(o=>o===s||!(o.hu>0)||Math.hypot(o.tx-px,o.tz-pz)>.06)){s.tx=px;s.tz=pz;s.w=0;s.blk=0;s.hu=6;n++;return}}});return n}};")
R("tx:x,tz:z,blk:0,","tx:x,tz:z,blk:0,hu:0,")
R("KS.forEach(s=>{let vt=s.vm*.08,om=0,hd=null;","KS.forEach(s=>{s.hu-=dt;let vt=s.vm*.08,om=0,hd=null;")
R("if(dd<.025){s.w=kq()<.6?3+kq()*5:0;pickT(s)}else{hd=Math.atan2(-dz,dx);vt=s.vm*Math.min(1,.3+dd/.05)}}",
  "if(dd<.025){s.w=s.hu>0?2+kq()*2:kq()<.6?3+kq()*5:0;s.hu=0;pickT(s)}else{hd=Math.atan2(-dz,dx);vt=s.vm*Math.min(1,.3+dd/.05)*(s.hu>0?2.5:1)}}")
# the lantern's 火袋
R("box(.05,.04,.05,x,gy+.082,z,lit?winLit:'#d9d2c3',lit?emis:{});",
"\n          /* the 火袋: a hollow stone box, its thin walls standing on the 中台 (its floor) under the 笠, with a window (火口) through its front (toward the pond) and its back; lit, a warm light inside shows through them */\n"
"          {const ry=Math.atan2(cx-x,cz-z),WT=.006,HB=.0395,at=(g,lx,ly,lz)=>TR(TR(g,lx,ly,lz),x,gy+.082,z,ry),\n"
"            wall=z0=>{const s=new THREE.Shape();s.moveTo(-.025,0);s.lineTo(.025,0);s.lineTo(.025,HB);s.lineTo(-.025,HB);s.closePath();s.holes.push(@@HOLE@@);return at(new THREE.ExtrudeGeometry(s,{depth:WT,bevelEnabled:false,curveSegments:24}),0,0,z0)};\n"
"            [.025-WT,-.025].forEach(z0=>{put(wall(z0),st);@@BARS@@});[-1,1].forEach(e=>put(at(new THREE.BoxGeometry(WT,HB,.05-2*WT),e*(.025-WT/2),HB/2,0),st));\n"
"            if(lit)put(at(new THREE.CylinderGeometry(.006,.006,.014,10),0,.007,0),winLit,lampE)}\n          ")
# the tap
R("    function hitAt(T,i,cx,cy){",
"    /* [koicard] a koi under a tap on the garden pond's water: the nearest within 22 px of its body (snout to tail) on the screen, as a koi is small and on the move; its card follows it */\n"
"    function koiAt(cx,cy){const K=world.children.find(o=>o.userData.koi);if(!K)return null;const {KS,KN,wy,A1,A2}=K.userData.koi;let s0=null,dm=22;\n"
"      KS.forEach(s=>{const c=Math.cos(s.h),n=Math.sin(s.h),a=proj(world.localToWorld(Q.set(s.x+c*A1,s.ky,s.z-n*A1)),0),b=a&&proj(world.localToWorld(Q.set(s.x-c*A2,s.ky,s.z+n*A2)),0);if(!b)return;\n"
"        const dx=b.x-a.x,dy=b.y-a.y,t=Math.max(0,Math.min(1,((cx-a.x)*dx+(cy-a.y)*dy)/(dx*dx+dy*dy||1))),d=Math.hypot(cx-a.x-dx*t,cy-a.y-dy*t);if(d<dm){dm=d;s0=s}});\n"
"      if(!s0)return null;const s=s0,f=()=>world.localToWorld(W.set(s.x,s.ky+.012,s.z));f.bb=()=>wbox(new THREE.Box3(new THREE.Vector3(s.x-.05,s.ky-.01,s.z-.05),new THREE.Vector3(s.x+.05,s.ky+.012,s.z+.05)));\n"
"      return {k:'koi_'+KN[s.k],pt:f,koi:new THREE.Vector3(s.x,wy,s.z)}}\n"
"    function hitAt(T,i,cx,cy){")
R("      return aimHit(T,i,k,fo,lp)}","      if(k==='pond'&&!fo){const q=koiAt(cx,cy);if(q)return q}\n      return aimHit(T,i,k,fo,lp)}")
R("k==='polaris'?'dipper':","k==='polaris'?'dipper':/^koi_/.test(k)?'pond':")
# a tapped koi: rings over it, and its card opens at once; the water: the koi come
R("    function rxKoi(lp){const K=world.children.filter(o=>o.userData.rvStill&&o.userData.nosnow&&o.children.length>=2&&o.children[0].geometry&&o.children[0].geometry.type==='SphereGeometry'&&Math.hypot(o.position.x-lp.x,o.position.z-lp.z)<1.2);if(!K.length)return null;\n      const off=(g,k)=>{const w=g.userData.rxw&&g.userData.rxw[k];return w?w.off:0};\n      K.forEach((g,i)=>{const d=i*.15;rxGo(g,()=>({t0:0,f(dt,n){const a=(n-this.t0)/1000,E=rxBump(a,d,d+1.1,2.6,3.8),bx=g.position.x-off(g,'positionx'),bz=g.position.z-off(g,'positionz'),dx=lp.x-bx,dz=lp.z-bz,L=Math.hypot(dx,dz)||1,r=Math.max(0,L-.05-.03*i)/L;\n          rx(g,'position','x',dx*r*E);rx(g,'position','z',dz*r*E);const ya=Math.atan2(-dz,dx)-(g.rotation.y-off(g,'rotationy'));rx(g,'rotation','y',Math.atan2(Math.sin(ya),Math.cos(ya))*Math.min(1,E*1.6));return a<3.9},\n        end(){rx(g,'position','x',0);rx(g,'position','z',0);rx(g,'rotation','y',0)}}),(e,n)=>{e.t0=n})});rxRings(lp,.12);return K}\n",
"    function rxKoi(lp){const K=world.children.find(o=>o.userData.koi);if(!K||!K.userData.koi.come(lp.x,lp.z))return null;rxRings(lp,.12);return [K]}\n")
R("      if(k==='pond'){const K=rxKoi(lp);","      if(f.koi){rxRings(f.koi,.07);return null}\n      if(k==='pond'){const K=rxKoi(lp);")
# the cards
G="'色や模様を楽しむ錦鯉は、「泳ぐ宝石」とよばれます。'"
KC=[('紅白','白い体に赤い模様の、いちばん有名な品種です。'),
    ('大正三色','白い体に赤と黒の模様。大正時代に生まれました。'),
    ('昭和三色','黒い体に赤と白の模様。昭和のはじめに生まれました。'),
    ('丹頂','白い体で、頭にだけ赤い丸。タンチョウヅルににています。'),
    ('白写り','黒い体に白い模様の、すみ絵のような品種です。')]
R("pond:{t:'池',l:['飛び石と雪見灯籠のある、日本庭園の池です。',['!冬','のぞきこむと、水の下をコイがゆったり泳いでいます。'],['冬','氷のはった池は、まるで大きな鏡のようです。']]},",
  "pond:{t:'池',l:['雪見灯籠のある、日本庭園の池です。',['!冬','のぞきこむと、水の下をコイがゆったり泳いでいます。'],['冬','氷のはった池は、まるで大きな鏡のようです。']]},\n"
  "      /* [koicard] a koi of the garden pond, by its variety */\n"+''.join("      'koi_%s':{t:'錦鯉（%s）',l:['%s',%s]},\n"%(n,n,l,G) for n,l in KC).rstrip('\n'))
LOOK={1:dict(DEP='.028',KO='.6',SH=''),
 2:dict(DEP='.022',KO='.4',SH=("\n          /* a faint shadow of each koi on the bed: the koi flattened onto a level a little under them, moved away from the sun as far as that depth throws it */\n"
  "          {const ks=new THREE.Mesh(kg,new THREE.MeshBasicMaterial({color:'#15302a',transparent:true,opacity:.45,depthWrite:false})),KY=ky0-.016,LV=new THREE.Vector3(),QI=new THREE.Quaternion();\n"
  "            ks.frustumCulled=false;ks.renderOrder=-1;ks.raycast=()=>{};ks.scale.y=.02;ks.userData.nosnow=1;world.add(ks);\n"
  "            anim.push(()=>{LV.copy(sun.position).applyQuaternion(QI.copy(world.quaternion).invert()).normalize();const e=Math.max(.35,LV.y),d=(ky0-KY)/e;ks.position.set(-LV.x*d,KY-.02*ky0,-LV.z*d)})}"))}
WIN={'square':dict(HOLE="new THREE.Path().moveTo(-.0145,.007).lineTo(.0145,.007).lineTo(.0145,.033).lineTo(-.0145,.033).closePath()",BARS=''),
 'lattice':dict(HOLE="new THREE.Path().absarc(0,.02,.013,0,Math.PI*2,true)",
  BARS="[-.0065,0,.0065].forEach(bx=>put(at(new THREE.BoxGeometry(.0022,2*Math.sqrt(.013**2-bx*bx)+.002,.003),bx,.02,z0+WT/2),st));put(at(new THREE.BoxGeometry(.028,.0022,.003),0,.02,z0+WT/2),st)")}
def apply(t,look,win):
    for o,_ in A:
        if t.count(o)!=1: sys.exit('anchor x%d: %s'%(t.count(o),o[:70]))
    S={**LOOK[look],**WIN[win]}
    for o,n in A:
        for k,v in S.items(): n=n.replace('@@'+k+'@@',v)
        assert '@@' not in n
        t=t.replace(o,n)
    return t
p=argparse.ArgumentParser();p.add_argument('--look',type=int,default=1,choices=[1,2]);p.add_argument('--window',default='square',choices=list(WIN));p.add_argument('--src');p.add_argument('-o');p.add_argument('--check',action='store_true')
a=p.parse_args()
if a.src:t=open(a.src,encoding='utf8').read()
else:# no --src: main with fix_gardenpond.py --variant 3 applied
    import subprocess,tempfile
    with tempfile.TemporaryDirectory() as d:
        o=os.path.join(d,'b.html');subprocess.run([sys.executable,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','fix_gardenpond.py'),'--variant','3','--src',MAIN,'-o',o],check=True,stdout=subprocess.DEVNULL);t=open(o,encoding='utf8').read()
if a.check: [apply(t,l,w) for l in LOOK for w in WIN];print('check ok');sys.exit()
if not a.o or os.path.realpath(a.o).startswith(os.path.realpath(os.path.dirname(MAIN))+'/'): sys.exit('refusing: give -o, never under '+os.path.dirname(MAIN))
open(a.o,'w',encoding='utf8').write(apply(t,a.look,a.window));print('wrote',a.o)
