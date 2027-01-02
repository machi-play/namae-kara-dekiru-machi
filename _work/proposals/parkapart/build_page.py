# builds the private test page parkapart.html from a frozen copy of the app (index_orig.html) + the proposal (fix_parkapart.py variant 1, switched on
# by window.__PAV on this page only) + page hooks + panel. The app itself is never touched.
#   #v0 = the app unchanged, #v1 = no 児童公園 on the 公園's lawn
import hashlib, json, sys
D = '/home/user/proposals/parkapart/'
sys.path.insert(0, D)
import fix_parkapart as F
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
t = ORIG
def rep(a, b, cnt=1):
    global t
    assert t.count(a) == cnt, (a[:90], t.count(a)); t = t.replace(a, b)
for a, b in F.edits(1):
    rep(a, b)
# on this page the rule is switched by the card (#v0 leaves the lawn empty, so every town lays out as the app does now)
rep("const PL=pkLawn(),", "const PL=window.__PAV?pkLawn():new Set(),", 2)
# page hooks: camera presets and a debug handle
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__lgLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [parkapart] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N,draw:t=>draw(t)});window.__R3=R3;""")
CFG = json.load(open(D + 'src/cfg.json', encoding='utf-8'))
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__PACFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares where the small children's playground (児童公園) may stand: today it can stand on the same open lawn as the big park landmark (公園); with the new rule it goes on another lawn or is left out.\">")
open(D + 'parkapart.html', 'w', encoding='utf-8').write(t)
print('ok', len(t))
