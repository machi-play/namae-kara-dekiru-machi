# builds index.html = frozen app copy (index.orig.html) + patrol car variants (models.js) + test panel (panel.js).
# The app itself (/home/user/name-town/index.html) is never touched.
import hashlib
D='/home/user/proposals/police/'
src=open(D+'index.orig.html',encoding='utf-8').read()
print('source md5',hashlib.md5(src.encode('utf-8')).hexdigest())
M=open(D+'models.js',encoding='utf-8').read()
P=open(D+'panel.js',encoding='utf-8').read()
def rep(a,b,cnt=1):
    global src
    assert src.count(a)==cnt,(a[:80],src.count(a))
    src=src.replace(a,b)
POL="    car('car_police','#f4f4f4',[[bx(.43,.07,.4,0,.1,-.02),'#22252b'],[bx(.08,.04,.06,-.05,.34,-.04),'#2b6fff',{emissive:'#2b6fff',emissiveIntensity:.6}],[bx(.08,.04,.06,.05,.34,-.04),'#e0342c',{emissive:'#e0342c',emissiveIntensity:.6}]],'#22252b');\n"
rep(POL,POL+M)
# each build forgets the last patrol car; the first car on the road is always the patrol car (remembered for the camera); traffic can be paused
rep("  R3.buildGen=function*(T){WT.yc=0;","  R3.buildGen=function*(T){WT.yc=0;window.__pcCarObj=null;/* [police] */")
rep("const km=ks[k%ks.length],car=cloneM(km);","const km=k===0?'car_police':ks[k%ks.length],car=cloneM(km);if(k===0)window.__pcCarObj=car;")
rep("c.s+=.00034*dt;","c.s+=window.__pcStop?0:.00034*dt;")
# the patrol car starts in the middle of the straight road cell nearest the island's centre (same place in every variant, day or night)
rep("for(let k=0;k<nCar&&roads.length;k++){const c=roads[(k*7919+3)%roads.length]","for(let k=0;k<nCar&&roads.length;k++){const c=k===0?(roads.filter(c=>c.t==='road'&&deg(c)===2&&((link(c,0)&&link(c,1))||(link(c,2)&&link(c,3)))).sort((a,b)=>Math.hypot(a.i-N/2+.5,a.j-N/2+.5)-Math.hypot(b.i-N/2+.5,b.j-N/2+.5))[0]||roads[3%roads.length]):roads[(k*7919+3)%roads.length]")
rep("const cs={car,mats,seg:segOf(c,din,choose(c,din)),s:0};cs.s=((k*.37)%1)*cs.seg.len;","const cs={car,mats,seg:segOf(c,din,choose(c,din)),s:0};cs.s=(k===0?.5:(k*.37)%1)*cs.seg.len;")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [police] camera presets for the comparison page */
  R3.fitAll=()=>{window.__pcLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.pose=()=>({p:camera.position.clone(),t:controls.target.clone()});R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__pcLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene});window.__R3=R3;""")
# while a 通り / 近く preset holds, the app's per-frame "look at the town" target height is not applied; a wheel zoom, double click or 全体 releases it
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,","    if(!window.__pcLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
rep("renderSaved();setMode('one');\n}\n</script>","renderSaved();setMode('one');\n"+P+"\n}\n</script>")
rep("<title>名前からできるまち</title>","<title>パトカー比較</title>\n<meta name=\"claude:search\" content=\"A private comparison page for the patrol car of a small 3D town toy. Pick one of four police car designs, day or night and a camera, and see the car drive in the live town. Compares the current car with Japanese black-and-white patrol cars, also called パトカー 比較.\">")
open(D+'index.html','w',encoding='utf-8').write(src)
print('ok',len(src))
