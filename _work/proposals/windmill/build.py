# builds index.html = app copy + windmill variants (variants.js) + test panel (panel.js). The app itself is not touched.
src=open('/home/user/name-town/index.html',encoding='utf-8').read()
D='/home/user/proposals/windmill/'
V=open(D+'variants.js',encoding='utf-8').read()
P=open(D+'panel.js',encoding='utf-8').read()
def rep(a,b,cnt=1):
    global src
    assert src.count(a)==cnt,(a[:70],src.count(a))
    src=src.replace(a,b)
rep("  R3.build=T=>{\n","  R3.build=T=>{window.__millAt=null;window.__millHub=null;window.__millRec=null;/* [windmill] set again only if this build has a windmill */\n")
# test-only recorder: while the windmill is being built, every static piece of geometry handed to put() is remembered (for the clearance / z-fighting check)
rep("const put=(g,c,o={},cast=true,recv=true)=>{","const put=(g,c,o={},cast=true,recv=true)=>{if(window.__millRec)window.__millRec.push({g:g.clone(),c});")
rep("      else if(k==='mill'){cyl(","      else if(k==='mill'&&(window.__MV|0)>0){window.__millAt={x,y,z};window.__millRec=[];\n"+V+"        window.__millStatic=window.__millRec;window.__millRec=null}\n      else if(k==='mill'){window.__millAt={x,y,z};window.__millRec=[];cyl(")
rep("hub.traverse(m=>{m.castShadow=true});world.add(hub);anim.push(t=>{rot.rotation.z=-t*.0008})}\n      else if(k==='wheel')",
    "hub.traverse(m=>{m.castShadow=true});world.add(hub);anim.push(t=>{rot.rotation.z=-t*.0008});window.__millHub={hub,rot};window.__millStatic=window.__millRec;window.__millRec=null}\n      else if(k==='wheel')")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [windmill] 「風車へ寄る」: a close view of the mill from its front-left, the sails and where they are carried towards the camera */
  R3.focusMill=(o={})=>{const w=window.__millAt;if(!w||!world)return false;world.updateMatrixWorld(true);const p=world.localToWorld(new THREE.Vector3(w.x+(o.r??.17)*Math.SQRT1_2,w.y+(o.h??1.25),w.z+(o.r??.17)*Math.SQRT1_2));controls.autoRotate=false;zoomTo=null;rotLeft=0;
    const d=o.d||5.2,az=Math.PI/4+(o.az??.55),el=o.el??.14;controls.minDistance=Math.min(controls.minDistance,d*.98);
    controls.target.copy(p);camera.position.set(p.x+Math.sin(az)*Math.cos(el)*d,p.y+Math.sin(el)*d,p.z+Math.cos(az)*Math.cos(el)*d);
    const pk=document.getElementById('mvp');if(pk&&pk.open&&pk.parentNode===document.getElementById('fig')&&!o.centre){const r=new THREE.Vector3();camera.lookAt(p);camera.updateMatrixWorld();r.setFromMatrixColumn(camera.matrixWorld,0).multiplyScalar(d*.16);camera.position.add(r);controls.target.add(r)}
    controls.update();syncUI();return true};
  R3.pose=()=>({p:camera.position.clone(),t:controls.target.clone()});R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI()};
  R3.dbg=()=>({world,THREE,camera,controls});window.__R3=R3;""")
rep("dy=ty-controls.target.y;controls.target.y+=dy;camera.position.y+=dy}","dy=window.__freeT?0:ty-controls.target.y;controls.target.y+=dy;camera.position.y+=dy}/* [windmill] __freeT: test shots only, keep the chosen eye height */")
rep("renderSaved();setMode('one');\n}\n</script>","renderSaved();setMode('one');\n"+P+"\n}\n</script>")
open(D+'index.html','w',encoding='utf-8').write(src)
print('ok',len(src))
