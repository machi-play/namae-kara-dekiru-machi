#!/usr/bin/env python3
"""Test page for the season birds: index.html (cards + iframe) and v0/v1/v2.html, each the current main (v1, v2 with fix_seasonbirds.py --variant N)
showing an inland town for one birth month, either following one bird (近く) or the whole town (まち). Never writes main."""
import os,subprocess,sys
HERE=os.path.dirname(os.path.abspath(__file__));MAIN=os.path.realpath('/home/user/name-town/index.html');FIX=os.path.join(HERE,'..','fix_seasonbirds.py')
def rep(s,a,b):
  c=s.count(a)
  if c!=1:sys.exit(f'anchor count {c}: {a[:60]}')
  return s.replace(a,b)
CAM="""R3.tpFit=()=>fit(true);R3.tpCam=()=>{if(!R3.tpNear||!world)return;const b=world.children.find(o=>o.userData.bird);if(!b)return;
    if(!b.userData.tpD){b.updateWorldMatrix(true,true);const s=new THREE.Box3().setFromObject(b).getSize(new THREE.Vector3());b.userData.tpD=Math.max(s.x,s.z)*3.2}
    const d=b.userData.tpD,P=b.getWorldPosition(new THREE.Vector3()),f=new THREE.Vector3(1,0,0).applyQuaternion(b.quaternion),sd=new THREE.Vector3(0,0,1).applyQuaternion(b.quaternion);
    camera.position.copy(P).addScaledVector(f,-d*.7).addScaledVector(sd,d*.7);camera.position.y+=d*.3;camera.lookAt(P);camera.near=.03;camera.far=N*8;camera.updateProjectionMatrix()};"""
DRV="""{const tp=document.createElement('div');tp.id='tp';document.body.append(tp);tp.append($('stage'));$('opw')?.remove();$('fig').classList.remove('pre');clearInterval(introT);clearTimeout(introH);
  const css=document.createElement('style');css.textContent='body>*:not(#tp){display:none!important}html,body{margin:0;height:100%;overflow:hidden}#tp{position:fixed;inset:0;background:#cdeeff}#tp #stage{position:absolute;inset:0;pointer-events:auto}#tp canvas{position:absolute;inset:0;width:100%;height:100%;display:block;cursor:grab}';document.head.append(css);
  let cur=0;const land=()=>{if(R3.busy)requestAnimationFrame(land);else{R3.tpFit();R3.reveal()}},
    go=()=>{const [m,v]=location.hash.slice(1).split('-'),mo=[1,3,5,10,12].includes(+m)?+m:1;R3.tpNear=v!=='town';
      if(mo!==cur){cur=mo;const T=makeTown('one','翔',`2000-${String(mo).padStart(2,'0')}-01`);T.ter='丘の上';T.time='昼';T.lay=layout(T);town=T;apply(T);
        R3.reobserve();R3.still=false;R3.spin(false);R3.resetView();R3.build(T);land()}};
  addEventListener('hashchange',go);const st=()=>{if(!R3.ready){R3.onready=st;return}R3.onready=null;go()};st()}"""
def page(src,title):
  s=open(src,encoding='utf-8').read()
  s=rep(s,"<title>名前からできるまち</title>",f"<title>空をわたる鳥：{title}</title>")
  s=rep(s,"  R3.spin=v=>{controls.autoRotate=v};","  R3.spin=v=>{controls.autoRotate=v};"+CAM)
  s=rep(s,"if(!$('opw')?.isConnected||!world.userData.seen&&!opMoves()){","R3.tpCam&&R3.tpCam();if(!$('opw')?.isConnected||!world.userData.seen&&!opMoves()){")
  s=rep(s,"renderSaved();setMode('one');","renderSaved();setMode('one');"+DRV)
  return s
for k,v,t in ((0,None,'現在'),(1,1,'案1 スズメ'),(2,2,'案2 コハクチョウ')):
  src=MAIN
  if v:
    src=os.path.join(HERE,f'_fix{v}.html');subprocess.run([sys.executable,FIX,'--variant',str(v),'-o',src],check=True,stdout=subprocess.DEVNULL)
  out=os.path.join(HERE,f'v{k}.html')
  if os.path.realpath(out)==MAIN:sys.exit('refusing to write main')
  open(out,'w',encoding='utf-8').write(page(src,t))
  if v:os.remove(src)
print('built',HERE)
