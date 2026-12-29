# builds the private test page (page/): index.html (cards #v0..#v5, scenes, cameras) + one full copy of the app per card, made by fix_stairwidth.py
# from the frozen copy index_orig.html (v0 = unchanged), plus the same page-only hook in each (camera presets, the scene from the frame's hash). The app itself is never touched.
import hashlib, json, sys
D = '/home/user/proposals/stairwidth/'
sys.path.insert(0, D)
import fix_stairwidth as F
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
HOOK = open(D + 'src/hook.js', encoding='utf-8').read()


def hook(t):
    def rep(a, b):
        nonlocal t
        assert t.count(a) == 1, a[:80]
        t = t.replace(a, b)
    rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__lgLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
    rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
        "  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};\n"
        "  /* [stairwidth] camera presets for the comparison page */\n"
        "  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};\n"
        "  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();\n"
        "    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};\n"
        "  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N});window.__R3=R3;")
    rep("faceOf(o.ref.gi,o.ref.gj,false,S)),S);lgDraw(o.ref);",
        "faceOf(o.ref.gi,o.ref.gj,false,S)),S);lgDraw(o.ref);(window.__lgFoc=window.__lgFoc||[]).push({k:o.ref.lm,x:WX(o.ref.gi-1)+S/2,y:topY(c),z:WX(o.ref.gj-1)+S/2,face:faceOf(o.ref.gi,o.ref.gj,false,S).r,S});")
    rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__town=()=>town;\n" + HOOK + "\n}\n</script>")
    rep("<title>名前からできるまち</title>", "<title>名前からできるまち（比較用）</title>")
    return t


for v in (0, 1, 2, 3, 4, 5):
    t = ORIG if v == 0 else F.apply(ORIG, v)
    open(D + 'page/v%d.html' % v, 'w', encoding='utf-8').write(hook(t))

CFG = json.load(open(D + 'src/cfg.json', encoding='utf-8'))
PAGE = open(D + 'src/index_tpl.html', encoding='utf-8').read()
open(D + 'page/index.html', 'w', encoding='utf-8').write(PAGE.replace('__CFG__', json.dumps(CFG, ensure_ascii=False)))
print('ok')
