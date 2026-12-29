#!/usr/bin/env python3
# builds the private test page sidewalk.html from a frozen copy of the app (work/main_snap.html, copied from /home/user/name-town/index.html)
# + the proposal (fix_sidewalk.py, with the rule read from window.__SWV) + page hooks + panel. The app itself is never touched.
#   #v0 = the app unchanged, #v1..#v5 = the five rules
import hashlib, json, sys
D = '/home/user/proposals/sidewalk/'
sys.path.insert(0, D)
import fix_sidewalk as F
ORIG = open(D + 'work/main_snap.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
t = ORIG
def rep(a, b, cnt=1):
    global t
    assert t.count(a) == cnt, (a[:90], t.count(a)); t = t.replace(a, b)
for a, b in F.edits(1, True):
    rep(a, b)
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__swLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [sidewalk] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__swLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__swLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N});window.__R3=R3;""")
CFG = json.load(open(D + 'src/cfg.json', encoding='utf-8'))
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__SWCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares ways to lay out the edges of its streets (sidewalks, 歩道): raised pavements on both sides as now, a white edge line with a green school-route strip, a pavement on one side only, by street class with street trees, only where something fronts the street, or with dropped kerbs, tactile tiles and guard fences.\">")
open(D + 'sidewalk.html', 'w', encoding='utf-8').write(t)
print('ok', len(t))
