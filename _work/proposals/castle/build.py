# builds index.html = app copy + castle variants (variants.js) + test panel (panel.js)
src=open('/home/user/name-town/index.html',encoding='utf-8').read()
V=open('/home/user/proposals/castle/variants.js',encoding='utf-8').read()
P=open('/home/user/proposals/castle/panel.js',encoding='utf-8').read()
def rep(a,b,cnt=1):
    global src
    assert src.count(a)==cnt,(a[:60],src.count(a))
    src=src.replace(a,b)
rep("  R3.build=T=>{\n","  R3.build=T=>{window.__castleAt=null;/* [castle] set again only if this build has a castle */\n")
rep("      else if(k==='castle'){/* castle:","      else if(k==='castle'&&(window.__CV|0)>0){window.__castleAt={x,y,z,r:face};\n"+V+"\n        }\n      else if(k==='castle'){window.__castleAt={x,y,z,r:face,h:1.6};/* castle:")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [castle] 「お城へ寄る」: a close view of the castle from the front-left, the gate towards the camera */
  R3.focusCastle=(o={})=>{const w=window.__castleAt;if(!w||!world)return false;world.updateMatrixWorld(true);const hh=w.h||1.3,ox=o.dx||0,oz=o.dz||0,p=world.localToWorld(new THREE.Vector3(w.x+ox*Math.cos(w.r)+oz*Math.sin(w.r),w.y+hh*(hh>1.8?.7:.55),w.z-ox*Math.sin(w.r)+oz*Math.cos(w.r)));controls.autoRotate=false;zoomTo=null;rotLeft=0;
    const d=o.d||4.6+Math.max(0,hh-1.6)*.9,az=w.r+(o.az??-.45),el=o.el??.28;controls.minDistance=Math.min(controls.minDistance,d*.98);
    controls.target.copy(p);camera.position.set(p.x+Math.sin(az)*Math.cos(el)*d,p.y+Math.sin(el)*d,p.z+Math.cos(az)*Math.cos(el)*d);
    const pk=document.getElementById('cvp');if(pk&&pk.open&&pk.parentNode===document.getElementById('fig')&&!o.centre){const r=new THREE.Vector3();camera.lookAt(p);camera.updateMatrixWorld();r.setFromMatrixColumn(camera.matrixWorld,0).multiplyScalar(d*.14);camera.position.add(r);controls.target.add(r)}
    controls.update();syncUI();return true};
  R3.pose=()=>({p:camera.position.clone(),t:controls.target.clone()});R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI()};
  R3.dbg=()=>({world,THREE,camera,controls,COL});window.__R3=R3;""")
rep("renderSaved();setMode('one');\n}\n</script>","renderSaved();setMode('one');\n"+P+"\n}\n</script>")
open('/home/user/proposals/castle/index.html','w',encoding='utf-8').write(src)
print('ok',len(src))
