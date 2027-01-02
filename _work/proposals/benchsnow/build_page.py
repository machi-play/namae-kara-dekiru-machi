# builds the private test page benchsnow.html from the frozen copy of the app (index_orig.html, md5 31d1ab36...) + the fix (fix_benchsnow.py's
# replacements; whether benchG marks its group nosnow is switchable by window.__BSV) + page hooks + panel. The app itself is never touched.
#   #v0 = the app's snow as it is (benches take snow), #v1 = the fix
import hashlib, json, sys
D = '/home/user/proposals/benchsnow/'
sys.path.insert(0, D)
import fix_benchsnow as F
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
t = ORIG
def rep(a, b, cnt=1):
    global t
    assert t.count(a) == cnt, (a[:90], t.count(a)); t = t.replace(a, b)
for a, b in F.REPS:
    rep(a, b)
# on this page: v0 leaves the benches' groups unmarked (snow as in the app), v1 marks them; userData.bench lets the camera find them
rep("b.userData.nosnow=1;p.add(b);return b}", "if(window.__BSV)b.userData.nosnow=1;b.userData.bench=1;p.add(b);return b}")
# page hooks (as on the other comparison pages): camera presets and a debug handle
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__lgLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [benchsnow] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N});window.__R3=R3;""")
CFG = {
  'title': '冬のベンチ：雪を積もらせない',
  'def': 1,
  # [variant, name, description, reference]
  'cards': [[0, '現在', 'ベンチの座面・背もたれの上・脚の上に雪が積もって白くなる', ''],
            [1, 'ベンチは雪なし', 'どのベンチも座面・背・脚とも木や金属の色のまま。まわりの地面・舗装・植え込み・柵・屋根の雪はそのまま、座っている人も変わらない', '雪の日の公園・駅のベンチ（座る人のために払われ、拭かれている）']],
  # [name, birthday, label, landmark, cv, bench index]
  'towns': [['雪菜', '1990-01-15', '公園', 'park', '', 0], ['冬樹', '1985-12-03', '噴水広場', 'fountain', '', 0],
            ['雪菜', '1990-01-15', 'ハートの広場', 'heart', '', 1], ['明子', '2001-02-20', '図書館', 'library', '', 0],
            ['湖子', '1992-01-08', '湖畔', 'park', 'lake', 0], ['雪菜', '1990-01-15', '動物園', 'zoo', '', 2],
            ['雪菜', '1990-01-15', '見晴らし公園', 'lookout', '', 0], ['冬樹', '1985-12-03', '駅', 'station', '', 0]],
  'cams': [['bench', 'ベンチ（近く）'], ['all', '全体']],
}
CFG_DEFCAM = 'bench'
P = open(D + 'src/panel.js', encoding='utf-8').read().replace("cam:'top'", "cam:'" + CFG_DEFCAM + "'")
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__LHCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares park, plaza, station and lakeside benches in winter: as they are (snow settles on the seats) and fixed (benches stay bare, everything around them keeps its snow).\">")
open(D + 'benchsnow.html', 'w', encoding='utf-8').write(t)
print('ok', len(t))
