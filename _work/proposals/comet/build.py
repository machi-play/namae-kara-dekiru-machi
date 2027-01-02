# builds index.html = app copy + comet variants (variants.js) + test panel (panel.js). The app itself is not touched.
src=open('/home/user/name-town/index.html',encoding='utf-8').read()
D='/home/user/proposals/comet/'
V=open(D+'variants.js',encoding='utf-8').read()
P=open(D+'panel.js',encoding='utf-8').read()
def rep(a,b,cnt=1):
    global src
    assert src.count(a)==cnt,(a[:70],src.count(a))
    src=src.replace(a,b)
# ?v=1..5 replaces the comet; ?v=0 keeps the app's comet unchanged
rep("        if(T.cv.has('comet')){const cc=document.createElement('canvas');",
    "        if(T.cv.has('comet')&&(window.__CV|0)>0){window.__cometDir=null;\n"+V+"\n        }\n        else if(T.cv.has('comet')){const cc=document.createElement('canvas');")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [comet] 「彗星を見る」: turn and lower the eye toward the comet (its head direction on the world-fixed dome) */
  R3.cometDir=()=>{if(!skyDome)return null;const h=(window.__cometDir||skyDome.userData.ref).clone().applyQuaternion(skyDome.quaternion);return h};
  R3.lookComet=(o={})=>{const h=R3.cometDir();if(!h)return false;controls.autoRotate=false;zoomTo=null;rotLeft=0;
    const T0=controls.target.clone(),o0=camera.position.clone().sub(T0),s0=new THREE.Spherical().setFromVector3(o0),th=Math.atan2(-h.x,-h.z);let dth=th-s0.theta;dth=Math.atan2(Math.sin(dth),Math.cos(dth));
    const ph1=o.phi??controls.maxPolarAngle,r1=o.r??THREE.MathUtils.clamp(s0.radius,controls.minDistance,controls.maxDistance),dur=reduce.matches||o.now?0:1400,t0=performance.now();
    const step=()=>{const k=dur?Math.min(1,(performance.now()-t0)/dur):1,e=k<.5?2*k*k:1-Math.pow(-2*k+2,2)/2;const s=new THREE.Spherical(THREE.MathUtils.lerp(s0.radius,r1,e),THREE.MathUtils.lerp(s0.phi,ph1,e),s0.theta+dth*e);
      camera.position.copy(controls.target).add(new THREE.Vector3().setFromSpherical(s));controls.update();if(k<1)requestAnimationFrame(step)};step();return true};
  R3.pose=()=>({p:camera.position.clone(),t:controls.target.clone()});R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI()};
  R3.dbg=()=>({THREE,camera,controls,skyDome,scene});window.__R3=R3;""")
rep("renderSaved();setMode('one');\n}\n</script>","renderSaved();setMode('one');\n"+P+"\n}\n</script>")
open(D+'index.html','w',encoding='utf-8').write(src)
print('ok',len(src))
