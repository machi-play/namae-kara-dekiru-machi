# builds the private test page (page/): index.html (cards #v0 #v1, scenes, replay) + one full copy of the app per card,
# made by fix_benchdrop.py from the frozen copy index_orig.html (v0 = unchanged), plus the same page-only hook in each. The app itself is never touched.
import hashlib, json, sys
D = '/home/user/proposals/benchdrop/'
sys.path.insert(0, D)
import fix_benchdrop as F
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
HOOK = open(D + 'src/hook.js', encoding='utf-8').read()


def hook(t):
    def rep(a, b):
        nonlocal t
        assert t.count(a) == 1, a[:80]
        t = t.replace(a, b)
    rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__bdLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
    rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
        "  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};\n"
        "  /* [benchdrop] the view for the comparison page: F = look at x,y,z from bearing az, elevation el, distance d (null: the whole town) */\n"
        "  R3.bdPose=F=>{zoomTo=null;rotLeft=0;controls.autoRotate=false;if(!F){window.__bdLock=false;fit(true);syncUI();return}const [x,y,z,az,el,d]=F;world.updateMatrixWorld(true);\n"
        "    const t=new THREE.Vector3(x,y,z),p=t.clone().add(new THREE.Vector3(Math.sin(az)*Math.cos(el),Math.sin(el),Math.cos(az)*Math.cos(el)).multiplyScalar(d));controls.minDistance=Math.min(controls.minDistance,d*.9);\n"
        "    camera.position.copy(world.localToWorld(p));controls.target.copy(world.localToWorld(t));controls.update();syncUI();window.__bdLock=true;\n"
        "    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__bdLock=false},{passive:true}))}};window.__R3=R3;")
    rep("R3.rvStop=()=>{", "/* [benchdrop] the reveal again on the town as it is */R3.bdReplay=()=>{R3.rvStop();const g=lift();let x;while(!(x=g.next()).done);move(x.value,0);PRE=x.value;R3.reveal(()=>{})};\n  R3.rvStop=()=>{")
    rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\n" + HOOK + "\n}\n</script>")
    rep("<title>名前からできるまち</title>", "<title>名前からできるまち（比較用）</title>")
    return t


if __name__ == '__main__':
    open(D + 'page/v0.html', 'w', encoding='utf-8').write(hook(ORIG))
    open(D + 'page/v1.html', 'w', encoding='utf-8').write(hook(F.apply(ORIG)))
    CFG = json.load(open(D + 'src/scenes.json', encoding='utf-8'))
    PAGE = open(D + 'src/page.html', encoding='utf-8').read()
    open(D + 'page/index.html', 'w', encoding='utf-8').write(PAGE.replace('__CFG__', json.dumps(CFG, ensure_ascii=False)))
    print('ok')
