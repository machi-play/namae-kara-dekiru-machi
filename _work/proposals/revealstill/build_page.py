# builds the private test page (page/): index.html (cards #v0..#v3, scenes, reveal controls) + one full copy of the app per card, each made by
# fix_revealstill.py from the frozen copy index_orig.html (v0 = unchanged), plus the same page-only hook in each (scene from the frame's hash,
# camera presets, the reveal replayed / slowed / stopped by message). The app itself is never touched.
import hashlib, json, sys
D = '/home/user/proposals/revealstill/'
sys.path.insert(0, D)
import fix_revealstill as F
ORIG = open(D + 'index_33ce.html', encoding='utf-8').read()  # main 33ce02a8 (12/11); the first pages were made on index_orig.html (08ca)
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
HOOK = open(D + 'src/hook.js', encoding='utf-8').read()


def hook(t):
    def rep(a, b):
        nonlocal t
        assert t.count(a) == 1, a[:80]
        t = t.replace(a, b)
    rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__rsLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
    rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
        "  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};\n"
        "  /* [revealstill] camera presets for the comparison page */\n"
        "  R3.fitAll=()=>{window.__rsLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};\n"
        "  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();\n"
        "    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__rsLock=false},{passive:true}))}};\n"
        "  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N,RV:()=>RV});window.__R3=R3;")
    rep("R3.rvStop=()=>{", "/* [revealstill] the reveal again on the town as it is: h = stopped at h seconds, s = speed */R3.replay=(h,s)=>{window.__rvHold=h;window.__rvSpd=s;R3.rvStop();const g=lift();let x;while(!(x=g.next()).done);move(x.value,0);PRE=x.value;R3.reveal(()=>{})};\n  R3.rvStop=()=>{")
    rep("if(RV.first)RV.first=false;else{RV.sd+=(Math.min(raw,1/20)-RV.sd)*.35;RV.t+=RV.sd}",
        "if(window.__rvHold!=null){if(!RV.h){RV.h=1;RV.t=window.__rvHold;move(RV.M,RV.t)}return}if(RV.first)RV.first=false;else{RV.sd+=(Math.min(raw,1/20)-RV.sd)*.35;RV.t+=RV.sd*(window.__rvSpd||1)}")
    rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\n" + HOOK + "\n}\n</script>")
    rep("<title>名前からできるまち</title>", "<title>名前からできるまち（比較用）</title>")
    return t


if __name__ == '__main__':
    for v in (0, 1, 2, 3, 4):
        t = ORIG if v == 0 else F.apply(ORIG, v)
        open(D + 'page/v%d.html' % v, 'w', encoding='utf-8').write(hook(t))
    # the live card: variant 4 with every optional part built in, switched while the page runs
    open(D + 'page/v4o.html', 'w', encoding='utf-8').write(hook(F.apply(ORIG, 4, live=True)))
    CFG = json.load(open(D + 'src/scenes.json', encoding='utf-8'))
    PAGE = open(D + 'src/page.html', encoding='utf-8').read()
    open(D + 'page/index.html', 'w', encoding='utf-8').write(PAGE.replace('__CFG__', json.dumps(CFG, ensure_ascii=False)))
    print('ok')
