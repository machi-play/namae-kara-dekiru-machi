# builds index.html = app copy + night-sky variants (variants.js) + test panel (panel.js). The app itself is not touched.
src=open('/home/user/name-town/index.html',encoding='utf-8').read()
D='/home/user/proposals/starsky/'
V=open(D+'variants.js',encoding='utf-8').read()
P=open(D+'panel.js',encoding='utf-8').read()
def rep(a,b,cnt=1):
    global src
    assert src.count(a)==cnt,(a[:70],src.count(a))
    src=src.replace(a,b)
# the variant code: a plain script defining window.__starsky(THREE,v,q,T) (returns null for v=0 or a night without 満天の星)
rep('</head>','<script>\n'+V+'\n</script>\n</head>')
# the CSS backdrop of the view and the screen-fixed backdrop gradient
rep("const sky=SKY[T.time];$('fig').style.background=`linear-gradient(${sky[0]},${sky[1]})`;",
    "const sky=SKY[T.time];$('fig').style.background=`linear-gradient(${sky[0]},${sky[1]})`;const SX=night&&T.fx.has('stars')&&window.__starsky?window.__starsky(THREE,window.__SV|0,rng(T.seed^0x5eed),T):null;/* [starsky] */if(SX)$('fig').style.background=SX.css;")
rep("if(night){gr.addColorStop(0,'#0f1f55');gr.addColorStop(.55,'#2a4790');gr.addColorStop(1,'#5876bd')}else{gr.addColorStop(0,sky[0]);gr.addColorStop(1,sky[1])}\n      g.fillStyle=gr;g.fillRect(0,0,W,H);",
    "if(SX)SX.bg(g,gr,W,H);else{if(night){gr.addColorStop(0,'#0f1f55');gr.addColorStop(.55,'#2a4790');gr.addColorStop(1,'#5876bd')}else{gr.addColorStop(0,sky[0]);gr.addColorStop(1,sky[1])}\n      g.fillStyle=gr;g.fillRect(0,0,W,H)}")
# the old painted Milky Way and star lists are skipped for a variant
rep("c2=document.createElement('canvas');c2.width=W;c2.height=H;const g=c2","c2=document.createElement('canvas');c2.width=SX?4:W;c2.height=SX?4:H;const g=c2")
rep("if(many){g.fillStyle='#000';g.fillRect(0,0,W,H);g.save();","if(many&&!SX){g.fillStyle='#000';g.fillRect(0,0,W,H);g.save();")
rep("for(let k=0;k<(many?4400:2200);k++)","for(let k=0;k<(SX?0:many?4400:2200);k++)")
rep("if(many)for(let k=0;k<2600;k++)","if(many&&!SX)for(let k=0;k<2600;k++)")
rep("const pts=new THREE.Group();[0,1].forEach(b=>{","const pts=SX?SX.points(dot):new THREE.Group();(SX?[]:[0,1]).forEach(b=>{")
rep("const tx2=new THREE.CanvasTexture(c2);tx2.colorSpace=THREE.SRGBColorSpace;tx2.anisotropy=4;",
    "const tx2=SX?SX.mwTex():new THREE.CanvasTexture(c2);tx2.colorSpace=THREE.SRGBColorSpace;tx2.anisotropy=SX?1:4;")
# the Milky Way texture is a strip along the galactic circle: the dome's shader looks it up by galactic longitude / latitude (no seam, no squashed poles)
rep("sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\\nvarying vec3 vSP;uniform vec3 uN;uniform float uH;')",
    "if(SX)SX.shader(sh);sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\\nvarying vec3 vSP;uniform vec3 uN;uniform float uH;')")
rep("dm.userData.ndc=T.cv.has('dipper')?[-.35,.5]:T.cv.has('comet')?[-.45,.62]:[0,.55]}}",
    "dm.userData.ndc=T.cv.has('dipper')?[-.35,.5]:T.cv.has('comet')?[-.45,.62]:[0,.55];if(SX)SX.decorate(dm,anim,camera)}}")
# test hooks: the lowest view of the app, poses for the shots
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [starsky] 「空を見上げる」: the app's own lowest view (the eye at the island's edge, lifted toward the sky); a second press goes back to the overview */
  R3.lowView=()=>{zoomTo=null;rotLeft=0;const o=camera.position.clone().sub(controls.target),sp=new THREE.Spherical().setFromVector3(o);sp.phi=controls.maxPolarAngle;sp.radius=controls.minDistance+(controls.maxDistance-controls.minDistance)*.55;camera.position.copy(controls.target).add(o.setFromSpherical(sp));controls.update();syncUI()};
  R3.pose=()=>({p:camera.position.clone(),t:controls.target.clone()});R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI()};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,skyDome,scene});window.__R3=R3;""")
rep("dy=ty-controls.target.y;controls.target.y+=dy;camera.position.y+=dy}","dy=window.__freeT?0:ty-controls.target.y;controls.target.y+=dy;camera.position.y+=dy}/* [starsky] __freeT: test shots only */")
rep("{const lo=THREE.MathUtils.smoothstep(controls.getPolarAngle(),THREE.MathUtils.degToRad(66),controls.maxPolarAngle);if(lo>0)camera.rotateX(lo*.15)}","{const lo=THREE.MathUtils.smoothstep(controls.getPolarAngle(),THREE.MathUtils.degToRad(66),controls.maxPolarAngle);if(lo>0&&!window.__freeT)camera.rotateX(lo*.15)}")
rep("renderSaved();setMode('one');\n}\n</script>","renderSaved();setMode('one');\n"+P+"\n}\n</script>")
open(D+'index.html','w',encoding='utf-8').write(src)
print('ok',len(src))
