#!/usr/bin/env python3
# builds fireworks2.html: the app (index.html, read only) + main_fix_fw3d.py "pkg" (launch barge, item 60) + fix_fireworks2.py in page mode (#F0..#F6 burst, #G0..#G4 rise)
# + the comparison panel (from the 花火まわり page). The app itself is never written.
import hashlib,json,sys,os
D='/home/user/proposals/fireworks2/';S=D+'src/'
SRC=sys.argv[1] if len(sys.argv)>1 else '/home/user/name-town/index.html'
t=open(SRC,encoding='utf-8').read();print('source',SRC,hashlib.md5(t.encode()).hexdigest())
MF={};exec(open('/home/user/proposals/newparts/main_fix_fw3d.py',encoding='utf-8').read(),MF)
FX={};exec(open(D+'fix_fireworks2.py',encoding='utf-8').read().replace("if __name__ == '__main__':","if False:"),FX)
if 'FWspect()' not in t:t,bad=FX['apply'](t,[(n,a,b) for n,a,b in MF['PKG']],verbose=False);assert not bad,bad  # the app now carries the barge launch itself; "pkg" is only needed on an older copy
t,bad=FX['apply'](t,FX['reps'](0,0,page=True),verbose=False);assert not bad,bad
def rep(a,b):
  global t
  assert t.count(a)==1,(a[:80],t.count(a));t=t.replace(a,b)
cfg=json.load(open(S+'cfg.json',encoding='utf-8'))
rep("  R3.buildGen=function*(T){WT.yc=0;","  R3.buildGen=function*(T){WT.yc=0;window.__npFoc={};window.__fw2=null;")
rep("if(!reduce.matches)(R3.still?anim.filter(f=>f.live):anim).forEach(f=>f(t));","if(!reduce.matches&&!window.__simHold)(R3.still?anim.filter(f=>f.live):anim).forEach(f=>f(t));")
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,","    if(!window.__npLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [fireworks2 page] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__npLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__npLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N,hemi,composer});window.__R3=R3;""")
rep("renderSaved();setMode('one');\n}\n</script>","renderSaved();setMode('one');\nwindow.__NPCFG="+json.dumps(cfg,ensure_ascii=False)+";\n"+open(S+'panel2.js',encoding='utf-8').read()+"\n}\n</script>")
rep("<title>名前からできるまち</title>","<title>"+cfg['title']+"</title>\n<meta name=\"claude:search\" content=\""+cfg['search']+"\">")
rep("if(lo>0)camera.rotateX(lo*.15)}","if(lo>0&&!window.__npNoLift)camera.rotateX(lo*.15)}")
assert 'KANJIDIC2' in t and 'cdn.jsdelivr.net/npm/three@0.160.0' in t
open(D+'fireworks2.html','w',encoding='utf-8').write(t);print('fireworks2.html',len(t))
