# builds the private test page treepit.html from the merged chain (s5_src.html = rainbow v6 -> opadapt v5 -> opgable v4 -> groundlook v5 -> benchsnow v1,
# md5 83033325...) + fix_treepit.py (made switchable by window.__BSV) + page hooks + panel.   #v0 = the chain as it is, #v1 = the fix
import hashlib, json, sys
D = '/home/user/proposals/benchsnow/treepit/'
sys.path.insert(0, D + '..')
import fix_treepit as F
ORIG = open(D + 's5_src.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
t = ORIG
def rep(a, b, cnt=1):
    global t
    assert t.count(a) == cnt, (a[:90], t.count(a)); t = t.replace(a, b)
(a, b), = F.REPS
rep(a, b.replace("winter?lawn:'#4f7f3c'", "winter&&window.__BSV?lawn:'#4f7f3c'").replace("if(winter)gc.userData.nosnow=1}", "if(winter&&window.__BSV)gc.userData.nosnow=1}"))
rep("b.userData.nosnow=1;p.add(b);return b}", "b.userData.nosnow=1;b.userData.bench=1;p.add(b);return b}")
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__lgLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [treepit] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N});window.__R3=R3;""")
CFG = {
  'title': '図書館の丸ベンチ：木の根元をきれいに',
  'def': 1,
  'cards': [[0, '現在', '冬、丸ベンチの内側（木の根元）が緑と白のギザギザのまだらになる', ''],
            [1, '根元は一様な雪', '冬は根元が一面の雪（芝生と同じ雪の白）で、ギザギザが出ない。春・夏・秋は今までどおり落ち着いた緑の下草', '雪の日の図書館前の植樹桝（根元まで一様に雪をかぶる）']],
  # [name, birthday, label, landmark, cv, bench index]
  'towns': [['明子', '2001-02-20', '明子', 'library', '', 0], ['雪菜', '1990-01-15', '雪菜', 'library', '', 0]],
  'cams': [['bench', '丸ベンチ（近く）'], ['all', '全体']],
}
P = open(D + 'src_panel.js', encoding='utf-8').read().replace("cam:'top'", "cam:'bench'")
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__LHCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares the ground inside a library's ring bench round a shade tree: in winter as it is (a jagged green-and-white mottle) and fixed (one even cover of snow); in spring the calm green ground cover stays.\">")
open(D + 'treepit.html', 'w', encoding='utf-8').write(t)
print('ok', len(t))
