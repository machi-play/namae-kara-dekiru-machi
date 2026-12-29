# builds the private test page snowedge.html from the frozen copy of the app (index_orig.html, md5 e91d0135...) + the fix
# (fix_snowedge.py's variants, chosen on this page by a #define SEV the snow shader is compiled with, from window.__SEV)
# + page hooks + panel. The app itself is never touched.   #v0 = the app unchanged, #v1 / #v2 = the variants
import hashlib, json, sys
D = '/home/user/proposals/snowedge/'
sys.path.insert(0, D)
import fix_snowedge as F
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
t = ORIG
def rep(a, b, cnt=1):
    global t
    assert t.count(a) == cnt, (a[:90], t.count(a)); t = t.replace(a, b)
(o1, n1), = F.VARIANTS[1][:1]
(o2, n2), = F.VARIANTS[2][:1]
assert o1 == o2 == F.OLD and F.VARIANTS[1][1:] == F.VARIANTS[2][1:]
rep(F.OLD_DECL, F.NEW_DECL)
rep(F.OLD_RT, F.OLD_RT + 'if(window.__SEV){' + F.NEW_RT[len(F.OLD_RT):] + '}')
rep(F.OLD, '\n#if SEV==1\n' + n1 + '\n#elif SEV==2\n' + n2 + '\n#else\n' + F.OLD + '\n#endif\n')
rep("'#include <common>\\n'+SNOWV+'uniform sampler2D uSnT;", "'#include <common>\\n#define SEV '+(window.__SEV|0)+'\\n'+SNOWV+'uniform sampler2D uSnT;")
rep("m.customProgramCacheKey=()=>'snow';m.needsUpdate=true};", "m.customProgramCacheKey=()=>'snow'+(window.__SEV|0);m.needsUpdate=true};")
rep("const patchSnow=m=>{if(SNP.has(m))return;SNP.add(m);", "const patchSnow=m=>{if(SNP.has(m))return;SNP.add(m);(window.__SNM=window.__SNM||[]).push(m);")
# page hooks (as on the other comparison pages): camera presets, a debug handle, the landmark's spot for the camera
rep("    {const dy=eyeY(camera.position.distanceTo(controls.target),", "    if(!window.__lgLock){const dy=eyeY(camera.position.distanceTo(controls.target),")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [snowedge] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N,snowRT});window.__R3=R3;""")
rep("function landmark(k,x,y,z,fo={r:0,d:0},S=2){const face=fo.r;",
    "function landmark(k,x,y,z,fo={r:0,d:0},S=2){const face=fo.r;(window.__lgFoc=window.__lgFoc||[]).push({k,x,y,z,face,S});")
CFG = json.load(open(D + 'src/cfg.json', encoding='utf-8'))
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__LHCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares how winter snow ends under roofs, eaves, an open steel lattice and a bare tree (lighthouse gallery, observation tower, library tree, temple): as it is (blocky pixel-staircase edges and patches) and two smoothed versions.\">")
open(D + 'snowedge.html', 'w', encoding='utf-8').write(t)
print('ok', len(t))
