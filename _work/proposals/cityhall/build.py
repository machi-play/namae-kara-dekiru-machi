# builds index.html = app copy + hall variants (variants.js) + test panel (panel.js)
import re,io
src=open('/home/user/name-town/index.html',encoding='utf-8').read()
V=open('/home/user/proposals/cityhall/variants.js',encoding='utf-8').read()
P=open('/home/user/proposals/cityhall/panel.js',encoding='utf-8').read()
def rep(a,b,cnt=1):
    global src
    assert src.count(a)==cnt,(a[:60],src.count(a))
    src=src.replace(a,b)
# fonts for the signage (subset to the few characters used)
rep('<link href="https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;700;900&display=swap" rel="stylesheet">',
    '<link href="https://fonts.googleapis.com/css2?family=Zen+Maru+Gothic:wght@500;700;900&display=swap" rel="stylesheet">\n<link href="https://fonts.googleapis.com/css2?family=Noto+Serif+JP:wght@600&family=Noto+Sans+JP:wght@500;600&text=%E5%B8%82%E5%BD%B9%E6%89%80&display=block" rel="stylesheet"><!-- [cityhall] sign lettering -->')
rep("  R3.build=T=>{\n","  R3.build=T=>{window.__hallAt=null;/* [cityhall] set again only if this build has a city hall */\n")
rep("if(k==='hall'){/* city hall","if(k==='hall'&&(window.__HV|0)>0){window.__hallAt={x,y,z,r:face};\n"+V+"\n        }\n        else if(k==='hall'){window.__hallAt={x,y,z,r:face};/* city hall")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [cityhall] 「市役所へ寄る」: a close view of the hall from the front-left, as in the reference */
  R3.focusHall=(o={})=>{const w=window.__hallAt;if(!w||!world)return false;world.updateMatrixWorld(true);const hh=w.h||.8,ox=o.dx||0,oz=o.dz||0,p=world.localToWorld(new THREE.Vector3(w.x+ox*Math.cos(w.r)+oz*Math.sin(w.r),w.y+.12+hh*.25,w.z-ox*Math.sin(w.r)+oz*Math.cos(w.r)));controls.autoRotate=false;zoomTo=null;rotLeft=0;
    const d=o.d||controls.minDistance*.62*Math.pow(Math.max(1,hh/.85),.7),az=w.r+(o.az??-.42),el=o.el??(hh>1?.6:.5);controls.minDistance=Math.min(controls.minDistance,d*.98);/* the close-up may come nearer than the app's own zoom limit */
    controls.target.copy(p);camera.position.set(p.x+Math.sin(az)*Math.cos(el)*d,p.y+Math.sin(el)*d,p.z+Math.cos(az)*Math.cos(el)*d);
    /* with the picker open (top right), the hall sits a little left of centre */const pk=document.getElementById('hvp');if(pk&&pk.open&&pk.parentNode===document.getElementById('fig')&&!o.centre){const r=new THREE.Vector3().setFromMatrixColumn(camera.matrixWorld,0);camera.lookAt(p);camera.updateMatrixWorld();r.setFromMatrixColumn(camera.matrixWorld,0).multiplyScalar(d*.13);camera.position.add(r);controls.target.add(r)}
    controls.update();syncUI();return true};
  R3.pose=()=>({p:camera.position.clone(),t:controls.target.clone()});R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI()};
  R3.dbg=()=>({world,THREE,camera,controls,COL});window.__R3=R3;""")
# the hall's car: its roof box had front/back faces flush with the cabin glass (a thin coplanar strip) - made a hair deeper
rep("M(new THREE.BoxGeometry(.1,.008,.1),col).position.set(0,.097,-.01)","M(new THREE.BoxGeometry(.1,.008,.104),col).position.set(0,.097,-.01)/* [cityhall] .104: no face flush with the glass */")
# panel goes inside the UI block, before its closing brace
rep("renderSaved();setMode('one');\n}\n</script>","renderSaved();setMode('one');\n"+P+"\n}\n</script>")
open('/home/user/proposals/cityhall/index.html','w',encoding='utf-8').write(src)
print('ok',len(src))
