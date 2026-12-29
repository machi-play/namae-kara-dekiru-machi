# builds index.html = frozen app copy (index.orig.html) + paddy variants (variants.js) + test panel (panel.js).
# The app itself (/home/user/name-town/index.html) is never touched.
import hashlib
D='/home/user/proposals/paddy/'
src=open(D+'index.orig.html',encoding='utf-8').read()
print('source md5',hashlib.md5(src.encode('utf-8')).hexdigest())
V=open(D+'variants.js',encoding='utf-8').read()
P=open(D+'panel.js',encoding='utf-8').read()
def rep(a,b,cnt=1):
    global src
    assert src.count(a)==cnt,(a[:80],src.count(a))
    src=src.replace(a,b)
# per build: reset the paddy lists (cells, instanced rice, special meshes, test recorder)
rep("  R3.build=T=>{WT.yc=0;\n","  R3.build=T=>{WT.yc=0;window.__pdCells=[];window.__pdI=new Map();window.__pdM=[];window.__pdRec=[];window.__pdCell=null;window.__pdBase=null;window.__pdTer=null;/* [paddy] */\n")
# test-only recorder (?rec=1): every piece of geometry handed to put() is remembered with the cell being drawn
rep("const put=(g,c,o={},cast=true,recv=true)=>{","const put=(g,c,o={},cast=true,recv=true)=>{if(window.__REC&&window.__pdRec)window.__pdRec.push({g:g.clone(),c,o:JSON.stringify(o),cell:window.__pdCell,base:window.__pdBase,pd:!!window.__pdOn});")
rep("    L.all.forEach(c=>{const x0=WX(c.i)+.5,z0=WX(c.j)+.5,ty=topY(c),hv=((c.i*73856093^c.j*19349663)>>>0)%3;",
    "    L.all.forEach(c=>{const x0=WX(c.i)+.5,z0=WX(c.j)+.5,ty=topY(c),hv=((c.i*73856093^c.j*19349663)>>>0)%3;window.__pdCell=c;window.__pdOn=0;")
# the field cap: with a new design the plate under the paddy is plain ground (its sides show at a step); the paddy itself is drawn on top
rep("      if(c.t==='field')return T.season==='秋'?'#e2bd52'","      if(c.t==='field'&&!((window.__PV|0)>0))return T.season==='秋'?'#e2bd52'")
a="      if(c.t==='field'){if(T.season==='春'){/* flooded paddy: rows of young seedlings standing in the water */"
rep(a,"      if(c.t==='field'){window.__pdCells.push([x0,z0,ty,c.i,c.j]);window.__pdOn=1}\n      if(c.t==='field'&&(window.__PV|0)>0){\n"+V+"\n      }else\n"+a)
rep("      if(c.t==='plaza'&&!c.fore)box(.8,.015,.8,x0,ty,z0,'#efe9dc',{},0,false);","      window.__pdOn=0;\n      if(c.t==='plaza'&&!c.fore)box(.8,.015,.8,x0,ty,z0,'#efe9dc',{},0,false);")
# after the merged meshes: the instanced rice and the paddy's own meshes (mirror water)
rep("    flush(world);flushI(world);","    flush(world);flushI(world);window.__pdFlush&&window.__pdFlush(world,THREE,{night,lit,winter,season:T.season,BGU});")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [paddy] camera presets for the comparison page: 全体 = the app's own fit; 近く / 低い目線 = over the biggest group of paddies */
  R3.fitAll=()=>{zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.focusPd=(o={})=>{const L=window.__pdCells;if(!L||!L.length||!world)return false;world.updateMatrixWorld(true);
    let best=L[0],bs=-1;L.forEach(c=>{const n=L.filter(d=>Math.max(Math.abs(d[3]-c[3]),Math.abs(d[4]-c[4]))<=1).length+(o.pref?o.pref(c):0);if(n>bs){bs=n;best=c}});
    const G=L.filter(d=>Math.max(Math.abs(d[3]-best[3]),Math.abs(d[4]-best[4]))<=1);let x=0,y=0,z=0;G.forEach(c=>{x+=c[0];y+=c[2];z+=c[1]});x/=G.length;y/=G.length;z/=G.length;
    const p=world.localToWorld(new THREE.Vector3(x,y+(o.h??.1),z)),sc=world.getWorldScale(new THREE.Vector3()).x;controls.autoRotate=false;zoomTo=null;rotLeft=0;
    const d=(o.d||5)*sc,az0=Math.atan2(x,z)+(o.az??.35)+world.rotation.y,el=o.el??.62;controls.minDistance=Math.min(controls.minDistance,d*.98);
    /* the first direction (turning from the island's edge side) from which nothing stands between the camera and the paddies */
    const rc=new THREE.Raycaster(),ms=[];world.traverse(m=>{if(m.isMesh&&!m.isInstancedMesh&&!m.userData.pd)ms.push(m)});let az=az0,cp=null;
    for(let k=0;k<12;k++){const a=az0+(k%2?1:-1)*Math.ceil(k/2)*Math.PI/6,c=new THREE.Vector3(p.x+Math.sin(a)*Math.cos(el)*d,p.y+Math.sin(el)*d,p.z+Math.cos(a)*Math.cos(el)*d),dir=c.clone().sub(p);const L=dir.length();
      rc.set(p.clone().addScaledVector(dir.normalize(),.15*sc),dir);rc.far=L;if(!rc.intersectObjects(ms,false).length){az=a;cp=c;break}}
    controls.target.copy(p);camera.position.set(p.x+Math.sin(az)*Math.cos(el)*d,p.y+Math.sin(el)*d,p.z+Math.cos(az)*Math.cos(el)*d);controls.update();syncUI();return true};
  R3.pose=()=>({p:camera.position.clone(),t:controls.target.clone()});R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI()};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene});window.__R3=R3;""")
# page-only: while a 近く / 低い目線 preset holds, the app's per-frame "look at the town" target height is not applied (it would pull the view down into a hill); a wheel zoom, double click or 全体 releases it
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,","    if(!window.__pdLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
rep("controls.target.copy(p);camera.position.set(p.x+Math.sin(az)*Math.cos(el)*d,p.y+Math.sin(el)*d,p.z+Math.cos(az)*Math.cos(el)*d);controls.update();syncUI();return true};",
    "window.__pdLock=true;if(!R3.__lk){R3.__lk=1;['wheel','dblclick'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__pdLock=false},{passive:true}))}controls.target.copy(p);camera.position.set(p.x+Math.sin(az)*Math.cos(el)*d,p.y+Math.sin(el)*d,p.z+Math.cos(az)*Math.cos(el)*d);controls.update();syncUI();return true};")
rep("R3.fitAll=()=>{","R3.fitAll=()=>{window.__pdLock=false;")
rep("renderSaved();setMode('one');\n}\n</script>","renderSaved();setMode('one');\n"+P+"\n}\n</script>")
rep("<title>名前からできるまち</title>","<title>田んぼ 比較</title>\n<meta name=\"claude:search\" content=\"A private comparison page for the rice paddies of a small 3D town toy. Pick one of six paddy designs, a season, day or night and a camera, and see the paddies drawn in the live town. Also called a rice field design study or 田んぼ 比較.\">")
open(D+'index.html','w',encoding='utf-8').write(src)
print('ok',len(src))
