# builds index.html = frozen app copy (index.orig.html) + field-weight variants + test panel (panel.js) + measured data (data.json, if present).
# The app itself (/home/user/name-town/index.html) is never touched.
import hashlib, json, os
D = '/home/user/proposals/fieldweight/'
src = open(D + 'index.orig.html', encoding='utf-8').read()
print('source md5', hashlib.md5(src.encode('utf-8')).hexdigest())
P = open(D + 'panel.js', encoding='utf-8').read()
data = open(D + 'data.json', encoding='utf-8').read() if os.path.exists(D + 'data.json') else 'null'
P = P.replace('/*FWDATA*/null', data)


def rep(a, b, cnt=1):
    global src
    assert src.count(a) == cnt, (a[:80], src.count(a))
    src = src.replace(a, b)


# 1. density: the summer / autumn field grid takes 480 x __FWD blossoms a full cell (same jittered grid, so no holes or rows), heads x __FWH
rep("const A=fieldBloom(P[0],np,1),B=fieldBloom(P[1]||P[0],np,1),sp=1/Math.sqrt(480);",
    "const A=fieldBloom(P[0],np,1),B=fieldBloom(P[1]||P[0],np,1),sp=1/Math.sqrt(480*(window.__FWD||1));/* [fieldweight] */")
rep("s=.8+q()*.4,\n            qt=new THREE.Quaternion()", "s=(.8+q()*.4)*(window.__FWH||1),\n            qt=new THREE.Quaternion()")
# 2. the shown share (77% near -> 33% far) becomes two shared uniforms, so a variant can show a larger share of fewer flowers
rep("DGL=`attribute vec2 aF;varying float vT;`", "DGL=`attribute vec2 aF;varying float vT;uniform float uFwN,uFwF;`")
rep("m.onBeforeCompile=sh=>{sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\\n'+DGL)",
    "m.onBeforeCompile=sh=>{sh.uniforms.uFwN=window.__fwU.n;sh.uniforms.uFwF=window.__fwU.f;sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\\n'+DGL)")
rep("mix(.77,.33,vT)", "mix(uFwN,uFwF,vT)")
# 3. smart variant: dense blossoms sorted by their hash, then each frame only the leading share that can be shown at the nearest distance is drawn
rep("    yield;FLI.forEach(e=>{\n", "    yield;FLI.forEach(e=>{window.__fwSort&&e.fa&&window.__fwSort(e);\n")
rep("im.computeBoundingSphere();world.add(im);return im});",
    "im.computeBoundingSphere();world.add(im);return im});if(e.fa&&window.__fwReg)window.__fwReg(e,ims);")
# 4. per-frame hooks around the one render call (draw-call counting, frame timing, smart count)
rep("(bloom.enabled?composer.render():renderer.render(scene,camera));camera.position.copy(keep);syncUI()}",
    "window.__fwPre&&window.__fwPre(camera,renderer);(bloom.enabled?composer.render():renderer.render(scene,camera));window.__fwPost&&window.__fwPost(renderer);camera.position.copy(keep);syncUI()}")
# 5. camera presets and debug access for this page
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [fieldweight] 全体 = the app's own fit; 花畑アップ = a raised close view over the thick field */
  R3.fitAll=()=>{window.__fwLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.focusAt=(x,y,z,o={})=>{if(!world)return false;world.updateMatrixWorld(true);const p=world.localToWorld(new THREE.Vector3(x,y,z)),sc=world.getWorldScale(new THREE.Vector3()).x;controls.autoRotate=false;zoomTo=null;rotLeft=0;
    const d=(o.d||5)*sc,az0=Math.atan2(x,z)+(o.az??.35)+world.rotation.y,el=o.el??.62;controls.minDistance=Math.min(controls.minDistance,d*.98);
    const rc=new THREE.Raycaster(),ms=[];world.traverse(m=>{if(m.isMesh&&!m.isInstancedMesh)ms.push(m)});let az=az0;
    for(let k=0;k<12;k++){const a=az0+(k%2?1:-1)*Math.ceil(k/2)*Math.PI/6,c=new THREE.Vector3(p.x+Math.sin(a)*Math.cos(el)*d,p.y+Math.sin(el)*d,p.z+Math.cos(a)*Math.cos(el)*d),dir=c.clone().sub(p);const L=dir.length();
      rc.set(p.clone().addScaledVector(dir.normalize(),.15*sc),dir);rc.far=L;if(!rc.intersectObjects(ms,false).length){az=a;break}}
    window.__fwLock=true;controls.target.copy(p);camera.position.set(p.x+Math.sin(az)*Math.cos(el)*d,p.y+Math.sin(el)*d,p.z+Math.cos(az)*Math.cos(el)*d);controls.update();syncUI();return true};
  if(!R3.__lk){R3.__lk=1;['wheel','dblclick'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__fwLock=false},{passive:true}))}
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene});window.__R3=R3;""")
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__fwLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
# 6. the panel
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>花畑の重さ比較</title>\n<meta name=\"claude:search\" content=\"A private test page that compares how heavy the thick summer and autumn flower fields of a small 3D town toy are to draw. Switch between the current field and three lighter versions, see draw calls, triangles and frame time live, and compare a measured summary table, a bar chart and screenshot pairs. Also called a flower field performance comparison or 花畑の重さ比較.\">")
open(D + 'index.html', 'w', encoding='utf-8').write(src)
print('ok', len(src))
