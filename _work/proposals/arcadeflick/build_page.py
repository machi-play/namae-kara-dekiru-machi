# builds the private test page arcadeflick.html from a frozen copy of the app (work/main_copy.html = index_orig.html, md5 in work/orig.md5)
# + this proposal (the banner's one line, switched on the page by window.__AFL) + page hooks + panel. The app itself is never touched.
#   #v0 = the app unchanged, #v1 = fixed (fix_arcadeflick.py --variant 1)
import hashlib, json, subprocess, sys
D = '/home/user/proposals/arcadeflick/'
SRC = D + 'work/main_copy.html'
print('source md5', hashlib.md5(open(SRC, 'rb').read()).hexdigest())
subprocess.run([sys.executable, D + 'fix_arcadeflick.py', '--check', '--src', SRC], check=True)
t = open(SRC, encoding='utf-8').read()
def rep(a, b, cnt=1):
    global t
    assert t.count(a) == cnt, (a[:90], t.count(a)); t = t.replace(a, b)
# the proposal, switchable: the same changes as fix_arcadeflick.py writes, each switched on window.__AFL (#v0 = as before)
sys.path.insert(0, D); import fix_arcadeflick as F
for a, b in F.edits(param=True): rep(a, b)
# page hooks (as on the other comparison pages): camera presets, a debug handle, the arcade's spot for the camera
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__agLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [arcadeflick] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__agLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__agLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N});window.__R3=R3;""")
rep("    function landmark2(k,x,y,z,face,S=2){const g=new THREE.Group();",
    "    function landmark2(k,x,y,z,face,S=2){const g=new THREE.Group();if(k==='arcade')(window.__agFoc=window.__agFoc||[]).push({x,y,z,face});")
CFG = {
  'title': '商店街：門の看板のちらつき',
  'vDef': 1,
  'wins': [[0, '現在', '看板の上下を帯が包み、面が2mm差で重なる（下から見るとちらつく）'],
           [1, '修正', '看板は帯と帯の間だけ、帯は看板の上下に載せる（見た目は同じ、重なる面なし。商店街アーチの看板の作り）']],
  'towns': [['心春', '2017-06-26', '心春'], ['優真', '2016-04-24', '優真'], ['星奈', '2016-04-20', '星奈']],
  'cams': [['under', '門の前（低く）'], ['below', '看板に近づく'], ['back', '奥の門の外'], ['far', '遠くから低く'], ['front', '入口側'], ['all', '全体']],
  'camDef': {'under': {'p': [.05, .4, 1.75], 't': [0, .52, .95]}, 'below': {'p': [0, .42, 1.3], 't': [0, .45, .95]},
             'back': {'p': [0, .4, -1.75], 't': [0, .52, -.95]}, 'far': {'p': [0, .3, 4.2], 't': [0, .43, .95]},
             'front': {'p': [0, .6, 2.3], 't': [0, .42, .6]}, 'all': {'p': [1.7, 1.5, 2.1], 't': [0, .35, 0]}},
}
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__AGCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares the red name banner over the shopping arcade (商店街) gate before and after a fix for flickering where its trims overlapped it. Pick the current or fixed version, a town, a scene and close camera views from below.\">")
open(D + 'arcadeflick.html', 'w', encoding='utf-8').write(t)
print('ok', len(t))
