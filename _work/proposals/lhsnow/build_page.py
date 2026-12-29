# builds the private test page lhsnow.html from the frozen copy of the app (index_orig.html, md5 33ce02a8...) + the fix (fix_lhsnow.py's
# replacement, made switchable by window.__LHV) + page hooks + panel. The app itself is never touched.
#   #v0 = the app unchanged, #v1 = the fix
import hashlib, json, sys
D = '/home/user/proposals/lhsnow/'
sys.path.insert(0, D)
import fix_lhsnow as F
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
t = ORIG
def rep(a, b, cnt=1):
    global t
    assert t.count(a) == cnt, (a[:90], t.count(a)); t = t.replace(a, b)
# the fix, switchable on this page (window.__LHV 0: as the app is; 1: the fix)
(a, b), = F.REPS
rep(a, b.replace("if(!SNP.has(m)&&!snowOK(m))", "if(!(window.__LHV&&SNP.has(m))&&!snowOK(m))"))
# page hooks (as on the other comparison pages): camera presets, a debug handle, the landmark's spot for the camera
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__lgLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [lhsnow] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N});window.__R3=R3;""")
rep("function landmark(k,x,y,z,fo={r:0,d:0},S=2){const face=fo.r;",
    "function landmark(k,x,y,z,fo={r:0,d:0},S=2){const face=fo.r;(window.__lgFoc=window.__lgFoc||[]).push({k,x,y,z,face,S});")
CFG = {
  'title': '冬の灯台：てっぺんの屋根に雪を積もらせない',
  'def': 1,
  # [variant, name, description, reference]
  'cards': [[0, '現在', '2つめ以降に作った町では、灯台のてっぺんの赤い屋根に雪が積もって白っぽいピンクになる', ''],
            [1, '屋根は雪なし', 'てっぺんの屋根は赤いまま、ガラスもそのまま。屋根の下のバルコニーの床は内側が屋根に守られて黒く、外側と柵の上には雪', '冬の能取岬灯台・納沙布岬灯台（灯室の屋根は暖かく急なので雪が残らない）']],
  # [name, birthday, label]
  'towns': [['海小', '1989-02-15', '海小'], ['明光', '1991-01-13', '明光']],
  'cams': [['top', 'てっぺん（上から）'], ['side', '横から'], ['all', '全体']],
  # cameras in the landmark's frame: t = target (x right, y up, z toward the street), az from the street side, el, d
  'camDef': {'top': {'t': [0, 2.58, 0], 'az': .65, 'el': .87, 'd': 1.3}, 'side': {'t': [0, 2.4, 0], 'az': 1.0, 'el': .24, 'd': 2.7}},
}
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__LHCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares the white lighthouse in winter: as it is (the lantern's red roof turns snow-white in every town made after the first) and fixed (the roof stays bare, the gallery below keeps natural snow).\">")
open(D + 'lhsnow.html', 'w', encoding='utf-8').write(t)
print('ok', len(t))
