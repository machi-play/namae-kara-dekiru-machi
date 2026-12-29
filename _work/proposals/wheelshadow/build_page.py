# builds the private test page wheelshadow.html from a frozen copy of the app (index_orig.html) + the proposal (fix_wheelshadow.py, every variant in one file,
# chosen by window.__WSV when the town is built) + page hooks (camera lock, debug handle) + panel. The app itself is never touched.
#   #v0 = the app unchanged, #v1 細い骨は影なし, #v2 太い部分だけ影
import hashlib, json, sys
D = '/home/user/proposals/wheelshadow/'
sys.path.insert(0, D)
import fix_wheelshadow as F
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
t = ORIG
def rep(a, b, cnt=1):
    global t
    assert t.count(a) == cnt, (a[:90], t.count(a)); t = t.replace(a, b)
for a, b in F.edits(None, page=True):
    rep(a, b)
# page hooks: a lock on the app's own look-at-the-town lift while the camera is put close on the wheel; whole-island view; a debug handle
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,Math.max(0,(d-edgeD)", "    if(!window.__lgLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,Math.max(0,(d-edgeD)")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [wheelshadow] page only: whole-island view and a debug handle */
  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,sun});window.__R3=R3;""")
CFG = {
  'title': '観覧車の影のちらつき',
  'def': 1,
  # [variant, name, description, reference]
  'cards': [[0, '現在', '細い骨の影が地面で切れ切れになり、回るたびにちらちらする', ''],
            [1, '細い骨は影なし', '細い骨だけ影を落とさない。外側の輪・脚・ゴンドラの影はそのまま回る', '本物の大きな観覧車（細いワイヤーの骨は高すぎて、地面にはほとんど影が出ない）'],
            [2, '太い部分だけ影', '細い骨と内側の細い輪も影なし。外側の輪・脚・ゴンドラだけの影', 'ロンドン・アイの影（地面に見えるのは太い外輪とカプセルだけ）']],
  'towns': [['笑子', '2000-05-10', '笑子（春・海辺）'], ['笑子', '2000-01-10', '笑子（冬・川沿い）']],
}
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__WSCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares ways to stop the Ferris wheel's shadow from flickering as it turns: the thin spokes cast no shadow, or only the thick parts cast. Also called 観覧車の影のちらつき.\">")
open(D + 'wheelshadow.html', 'w', encoding='utf-8').write(t)
print('ok', len(t))
