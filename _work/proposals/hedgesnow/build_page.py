# builds the private test page hedgesnow.html from the frozen copy of the app (index_orig.html, md5 e91d0135...) + the fix
# (fix_hedgesnow.py's variants, chosen on this page by window.__HSV when a winter hedge is built)
# + page hooks + panel. The app itself is never touched.   #v0 = the app unchanged, #v1..#v3 = the variants
import hashlib, json, sys
D = '/home/user/proposals/hedgesnow/'
sys.path.insert(0, D)
import fix_hedgesnow as F
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
t = ORIG
def rep(a, b, cnt=1):
    global t
    assert t.count(a) == cnt, (a[:90], t.count(a)); t = t.replace(a, b)
for a, b in F.page_reps():
    rep(a, b)
rep("const HEDGEW=new Map(),", "const HEDGEW=window.__HEDGEW=new Map(),")
# page hooks (as on the other comparison pages): camera presets, a debug handle, the landmark's spot for the camera
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__lgLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [hedgesnow] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N,});window.__R3=R3;""")
rep("function landmark(k,x,y,z,fo={r:0,d:0},S=2){const face=fo.r;",
    "function landmark(k,x,y,z,fo={r:0,d:0},S=2){const face=fo.r;(window.__lgFoc=window.__lgFoc||[]).push({k,x,y,z,face,S});")
CFG = json.load(open(D + 'src/cfg.json', encoding='utf-8'))
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__LHCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares the snow on the clipped hedges round the city hall in winter: as it is (a grey-blue, mottled cap) and three cleaner looks.\">")
open(D + 'hedgesnow.html', 'w', encoding='utf-8').write(t)
print('ok', len(t))
