# builds the private test page library2.html from a frozen copy of the app (index_orig.html):
#   the library branch becomes a switch on window.__LV (#v0 = the app's branch unchanged, #vN = fix_library.py --variant N),
#   plus page hooks (debug handle, camera presets, the library's group) and the comparison panel. The app itself is never touched.
import hashlib, json, sys
D = '/home/user/proposals/library2/'
sys.path.insert(0, D)
import fix_library as F
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
t = ORIG
def rep(a, b, cnt=1):
    global t
    assert t.count(a) == cnt, (a[:90], t.count(a)); t = t.replace(a, b)
# 1. the library: every variant's branch, chosen at build time by window.__LV (helpers of all variants are added once; they draw no random numbers)
br0 = F.branch(ORIG, 0)
sw = ''
for n in sorted(F.VARIANTS):
    if n == 0: continue
    b = F.branch(ORIG, n)
    assert b.startswith("      else if(k==='library'){")
    sw += b.replace("      else if(k==='library'){", "      else if(k==='library'&&(window.__LV|0)===%d){" % n, 1)
rep(br0, sw + br0)
for a, b in F.helpers_all():
    rep(a, b)
# 2. page hooks
rep("const R3={ready:false,pending:null,build:null,busy:null};", "const R3={ready:false,pending:null,build:null,busy:null};window.__R3=R3;")
rep("const KEY='name-town-saved';", "window.__mk={makeTown:(...a)=>makeTown(...a),layout,LM,LMX};const KEY='name-town-saved';")
rep("function landmark2(k,x,y,z,face,S=2){const g=new THREE.Group();g.userData.S=S;g.position.set(x,y,z);g.rotation.y=face;world.add(g);",
    "function landmark2(k,x,y,z,face,S=2){const g=new THREE.Group();g.userData.S=S;g.position.set(x,y,z);g.rotation.y=face;world.add(g);if(k==='library'){g.userData.lib=1;window.__libG=g}")
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__lgLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [library2] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N,composer});window.__R3=R3;""")
CFG = {
  'title': '図書館の前庭：花壇を見直して、少しすっきり',
  'cards': F.CARDS,
  'cams': [['front', '正面'], ['near', '前庭'], ['side', 'ななめ'], ['all', '全体']],
  'camDef': F.CAMS,
  'towns': [['想', '2000-05-01', '想'], ['海栞', '1991-08-18', '海栞'], ['山憶', '1993-04-14', '山憶']],
}
P = open(D + 'panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__L2CFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"robots\" content=\"noindex\">")
open(D + 'library2.html', 'w', encoding='utf-8').write(t)
print('ok', len(t))
