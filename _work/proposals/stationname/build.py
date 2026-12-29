# builds the test page from a frozen copy of the app (index_orig.html). The app itself is never touched.
#   stationname.html  駅名の表示  #v0 = the app unchanged, #v1..#v4 = the proposals
import hashlib,json
D='/home/user/proposals/stationname/';S=D+'src/'
ORIG=open(D+'index_orig.html',encoding='utf-8').read()
print('source md5',hashlib.md5(ORIG.encode('utf-8')).hexdigest())
R=lambda f:open(S+f,encoding='utf-8').read()
class P:
  def __init__(s):s.t=ORIG
  def rep(s,a,b,cnt=1):
    assert s.t.count(a)==cnt,(a[:90],s.t.count(a));s.t=s.t.replace(a,b)
cfg=json.load(open(S+'cfg.json',encoding='utf-8'));p=P()
# page hooks (as on the other comparison pages): frozen animation for checks, camera presets, a debug handle
p.rep("if(!reduce.matches)(R3.still?anim.filter(f=>f.live):anim).forEach(f=>f(t));","if(!reduce.matches&&!window.__simHold)(R3.still?anim.filter(f=>f.live):anim).forEach(f=>f(t));")
p.rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,","    if(!window.__npLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
p.rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [stationname] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__npLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__npLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N});window.__R3=R3;""")
# the station: the proposals' helpers at the top of its branch
p.rep("      else if(k==='station'){","      else if(k==='station'){let SNS=null;"+R('sn.js'))
OLDP="[-1,1].forEach(s=>CY(.006,.006,.24,6,stl,-.12+s*.13,.14,PZ-.02));B(.3,.1,.012,'#ffffff',-.12,.29,PZ-.02);[0,Math.PI].forEach(r=>sign(nm,'#ffffff','#1d1d22',.28,.06,-.12,.33,PZ-.02+Math.cos(r)*.011,r));B(.304,.018,.016,stc,-.12,.29,PZ-.02);"
p.rep(OLDP,"if(!SNV){"+OLDP+"snProbe('platform',-.12,.33,PZ-.02,.06*.6*.88,1)}else{SNS=SNsetup(nm,stc);window.__snS=SNS;"
  "if(SNV===1)snJR(SNS,-.14,.24,PZ-.02,.34,.145,false);"
  "else if(SNV===2){snHang(SNS,-.14,.385,PZ-.01,.3,.085,.44);[-.56,-.28,0,.28].forEach(px=>snPillar(SNS,px,PZ+.06,.2))}"
  "else if(SNV===3)snJNR(SNS,-.14,.24,PZ-.02,.34,.145);else snJR(SNS,-.14,.23,PZ-.02,.38,.165,true)}"
  "{g.updateMatrix();window.__snFoc.platform={p:new THREE.Vector3(-.14,.31,PZ-.02).applyMatrix4(g.matrix),face}}")
OLDF="sign((T.A.first&&T.A.first!=='駅'?T.A.first:'中央')+'駅','#ffffff','#1d1d22',.36,.07,0,.305,SZ+D/2+.014);B(.38,.008,.006,stc,0,.26,SZ+D/2+.006,{},false);"
p.rep(OLDF,"if(SNV!==3){"+OLDF+"snProbe('facade',0,.305,SZ+D/2+.014,.07*.6*.88,1)}else snWood(SNS,SZ+D/2+.13,.27);if(SNV===4)snRoof(SNS,SZ,.4+.24*.45);"
  "{g.updateMatrix();window.__snFoc.facade={p:new THREE.Vector3(0,.3,SZ+D/2+.08).applyMatrix4(g.matrix),face};window.__snFoc.station={p:new THREE.Vector3(0,.2,.1).applyMatrix4(g.matrix),face}}")
p.rep("renderSaved();setMode('one');\n}\n</script>","renderSaved();setMode('one');\nwindow.__SNCFG="+json.dumps(cfg,ensure_ascii=False)+";\n"+R('panel.js')+"\n}\n</script>")
p.rep("<title>名前からできるまち</title>","<title>"+cfg['title']+"</title>\n<meta name=\"claude:search\" content=\""+cfg['search']+"\">")
open(D+'stationname.html','w',encoding='utf-8').write(p.t);print('ok',len(p.t))
