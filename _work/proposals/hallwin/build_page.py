# builds the private test page hallwin.html from a frozen copy of the app (index_orig.html) + the proposal (fix_hallwin.py, every variant in one file,
# chosen by window.__HWV) + page hooks + panel. The app itself is never touched.
#   #v0 = the app unchanged, #v1 連窓＋風除室, #v2 ポツ窓＋引き違い, #v3 連窓＋庇＋風除室; #v4-#v6 = #v1-#v3 with fewer windows (窓少なめ, fix_hallwin.py --fewer)
import hashlib, json, sys
D = '/home/user/proposals/hallwin/'
sys.path.insert(0, D)
import fix_hallwin as F
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
t = ORIG
def rep(a, b, cnt=1):
    global t
    assert t.count(a) == cnt, (a[:90], t.count(a)); t = t.replace(a, b)
for a, b in F.edits(None, page=True):
    rep(a, b)
# page hook: a refit of the view (after a rebuild, or on a resize) keeps a preset camera the page has set, until the viewer moves the view
rep("    else{const off=camera.position.clone().sub(controls.target).setLength(Math.min(need*1.08,Math.max(mn,cur*need/prev)));camera.position.copy(controls.target).add(off)}",
    "    else{const off=camera.position.clone().sub(controls.target).setLength(Math.min(need*1.08,Math.max(mn,cur*need/prev)));camera.position.copy(controls.target).add(off)}\n    if(window.__lgLock&&R3.__lp){controls.minDistance=Math.min(controls.minDistance,R3.__lp.p.distanceTo(R3.__lp.t)*.9);camera.position.copy(R3.__lp.p);controls.target.copy(R3.__lp.t);controls.update()}")
# page hooks: camera presets, a debug handle, the landmark's spot and facing for the camera
rep("    if(!RV){const lift=floorAt(", "    if(!RV&&!window.__lgNoLift){const lift=floorAt(")  # review shots only: a close view as on the first load (296.png), the eye not lifted
rep("    {const dy=eyeY(camera.position.distanceTo(controls.target),", "    if(!window.__lgLock){const dy=eyeY(camera.position.distanceTo(controls.target),")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [hallwin] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;R3.__lp={p:o.p.clone(),t:o.t.clone()};zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N,floorAt,draw:t=>draw(t)});window.__R3=R3;""")
rep("curRef=o.ref;landmark(o.ref.lm,WX(o.ref.gi-1)+S/2,topY(c)-(LFL[o.ref.lm]||0),WX(o.ref.gj-1)+S/2,(LGV&&lgSea(o.ref)||faceOf(o.ref.gi,o.ref.gj,false,S)),S);",
    "curRef=o.ref;const FO=(LGV&&lgSea(o.ref)||faceOf(o.ref.gi,o.ref.gj,false,S));(window.__lgFoc=window.__lgFoc||[]).push({k:o.ref.lm,x:WX(o.ref.gi-1)+S/2,y:topY(c)-(LFL[o.ref.lm]||0),z:WX(o.ref.gj-1)+S/2,face:FO.r,S});landmark(o.ref.lm,WX(o.ref.gi-1)+S/2,topY(c)-(LFL[o.ref.lm]||0),WX(o.ref.gj-1)+S/2,FO,S);")
CFG = json.load(open(D + 'src/cfg.json', encoding='utf-8'))
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__CRCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares versions of the city hall's windows and entrance doors: aluminium-sash band windows with a glazed windbreak porch, separate framed windows with sliding sashes, or band windows under thin sun-shading eaves, each also with fewer windows and wider walls between them. Also called 市役所の窓とドア.\">")
open(D + 'hallwin.html', 'w', encoding='utf-8').write(t)
print('ok', len(t))
