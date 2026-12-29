# builds index.html = app copy + orchard variants (variants.js) + test panel (panel.js). The app itself is not touched.
# the app is read from a frozen copy (app_snapshot.html, copied from /home/user/name-town/index.html), so a rebuild does not pick up the app's work in progress
src=open('/home/user/proposals/orchard-apple/app_snapshot.html',encoding='utf-8').read()
D='/home/user/proposals/orchard-apple/'
V=open(D+'variants.js',encoding='utf-8').read()
P=open(D+'panel.js',encoding='utf-8').read()
def rep(a,b,cnt=1):
    global src
    assert src.count(a)==cnt,(a[:70],src.count(a))
    src=src.replace(a,b)
rep("  R3.build=T=>{","  R3.build=T=>{window.__orcCells=[];window.__orcRec=[];window.__orcOn=0;window.__orcIM=null;/* [orchard] filled again only if this build has an orchard */")
# test-only recorder: while an orchard cell is being built, every piece of geometry handed to put() is remembered (for the ground / bounds / z-fighting / vertex checks)
rep("const put=(g,c,o={},cast=true,recv=true)=>{","const put=(g,c,o={},cast=true,recv=true)=>{if(window.__orcOn)window.__orcRec.push({g:g.clone(),c,base:window.__orcBase,cell:window.__orcCell});")
a="else if(o.k==='orc'){/* 果樹園: four low, round fruit trees in a square; blossom in spring, fruit in summer and autumn, bare in winter */const q=rng(o.sd);"
rep(a,"else if(o.k==='orc'&&(window.__OV|0)>0){window.__orcCell=[x0,z0,ty,c.i,c.j];window.__orcCells.push(window.__orcCell);window.__orcOn=1;window.__orcBase=null;\n"+V+"\n        window.__orcOn=0}\n      "+a.replace("const q=rng(o.sd);","const q=rng(o.sd);window.__orcCell=[x0,z0,ty,c.i,c.j];window.__orcCells.push(window.__orcCell);window.__orcOn=1;window.__orcBase=null;"))
rep("for(let k=0;k<6;k++)cone(.025,.06,4,x0-.4+q()*.8,ty,z0-.4+q()*.8,'#6aa04a')}","for(let k=0;k<6;k++)cone(.025,.06,4,x0-.4+q()*.8,ty,z0-.4+q()*.8,'#6aa04a');window.__orcOn=0}")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [orchard] 「果樹園へ寄る」: a close, slightly raised view over the middle of the orchard */
  R3.focusOrc=(o={})=>{const L=window.__orcCells;if(!L||!L.length||!world)return false;world.updateMatrixWorld(true);let x=0,y=0,z=0;L.forEach(c=>{x+=c[0];y+=c[2];z+=c[1]});x/=L.length;y/=L.length;z/=L.length;
    const p=world.localToWorld(new THREE.Vector3(x,y+(o.h??.18),z)),sc=world.getWorldScale(new THREE.Vector3()).x;controls.autoRotate=false;zoomTo=null;rotLeft=0;
    /* from the island's edge side of the orchard, looking in towards the town, so no house stands between */const d=(o.d||5.2)*sc,az=Math.atan2(x,z)+(o.az??.45)+world.rotation.y,el=o.el??.62;controls.minDistance=Math.min(controls.minDistance,d*.98);
    controls.target.copy(p);camera.position.set(p.x+Math.sin(az)*Math.cos(el)*d,p.y+Math.sin(el)*d,p.z+Math.cos(az)*Math.cos(el)*d);controls.update();syncUI();return true};
  R3.pose=()=>({p:camera.position.clone(),t:controls.target.clone()});R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI()};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene});window.__R3=R3;""")
rep("renderSaved();setMode('one');\n}\n</script>","renderSaved();setMode('one');\n"+P+"\n}\n</script>")
open(D+'index.html','w',encoding='utf-8').write(src)
print('ok',len(src))
