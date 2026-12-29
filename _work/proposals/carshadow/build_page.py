# builds the private test page carshadow.html from a frozen copy of the app (index_orig.html) + the proposal (fix_carshadow.py, every variant in one file,
# chosen by window.__CSV when the town is built) + page hooks (chase camera, debug handle) + panel. The app itself is never touched.
#   #v0 = the app unchanged, #v1 やわらかい接地影, #v2 まるい接地影
import hashlib, json, sys
D = '/home/user/proposals/carshadow/'
sys.path.insert(0, D)
import fix_carshadow as F
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
t = ORIG
def rep(a, b, cnt=1):
    global t
    assert t.count(a) == cnt, (a[:90], t.count(a)); t = t.replace(a, b)
for a, b in F.edits(None, page=True):
    rep(a, b)
# page hooks: the chase camera runs right after the cars move; a lock on the app's own look-at-the-town lift while chasing; a debug handle
rep("(R3.still?anim.filter(f=>f.live):anim).forEach(f=>f(t));fade.forEach(f=>f());", "(R3.still?anim.filter(f=>f.live):anim).forEach(f=>f(t));fade.forEach(f=>f());if(window.__csFollow)window.__csFollow();")
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,Math.max(0,(d-edgeD)", "    if(!window.__lgLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,Math.max(0,(d-edgeD)")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [carshadow] page only: whole-island view and a debug handle */
  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene});window.__R3=R3;""")
rep("      CARS.forEach(c=>{c.p=pose(c)});\n", "      CARS.forEach(c=>{c.p=pose(c)});window.__csCars=CARS;\n")
CFG = {
  'title': '車の下の影のちらつき（走る車の影）',
  'def': 1,
  # [variant, name, description, reference]
  'cards': [[0, '現在', '影の地図の目（1.4 cm）に対して車の足もとの影が細く、走ると毎コマ形が変わってちらつく', ''],
            [1, 'やわらかい接地影', '走る車だけ、車体と屋根を日の向きに落とした自前のやわらかい影に替える。建物の影の中では出ない。日が低い朝・夕方・冬は今のまま', 'レースゲームの車の影（車体を日の向きに投影した影）'],
            [2, 'まるい接地影', '車の真下にぼかした角の丸い影。日の向きは見ない。朝・夕方・冬は今のまま', 'ゲームの「ブロブシャドウ」（足もとの丸い影）']],
  'towns': [],
  'strips': {},
}
CFG['towns'] = json.load(open(D + 'work/page_towns.json', encoding='utf-8'))
CFG['strips'] = json.load(open(D + 'work/page_strips.json', encoding='utf-8'))
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__CSCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares ways to stop the shadow under driving cars from flickering: a soft shadow of the car's own, projected along the sunlight or as a round blob. Also called 車の影のちらつき.\">")
open(D + 'carshadow.html', 'w', encoding='utf-8').write(t)
print('ok', len(t))
