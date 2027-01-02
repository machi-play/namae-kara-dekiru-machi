# builds the private test page pinch.html from a frozen copy of the app (index_orig.html) + the proposal (fix_pinch.py, every variant in one file,
# chosen while it runs by window.__PNV) + a debug handle + panel. The app itself is never touched.
#   #v0 = the app unchanged, #v1 Chromeのページ拡大と同じ, #v2 速め（約1.7倍）
import hashlib, json, sys
D = '/home/user/proposals/pinch/'
sys.path.insert(0, D)
import fix_pinch as F
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
t = ORIG
def rep(a, b, cnt=1):
    global t
    assert t.count(a) == cnt, (a[:90], t.count(a)); t = t.replace(a, b)
for a, b in F.edits(None, page=True):
    rep(a, b)
# a debug handle for the checks (as on the other comparison pages)
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
    "  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};\n  /* [pinch] a debug handle for the comparison page */R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,N,zoomTo:()=>zoomTo});window.__R3=R3;")
CFG = {
  'title': 'トラックパッドのピンチで拡大・縮小',
  'def': 1,
  # [variant, name, description, reference]
  'cards': [[0, '現在', 'ピンチ（ctrl+ホイール）は OrbitControls まかせ。指を大きく広げても数％しか寄らない', ''],
            [1, 'Chromeのページ拡大と同じ', '指の動きと1:1。1回のイベントごとに exp(-deltaY/100) 倍、すぐに反映。指の下の場所はそのまま', 'Chromeのページ拡大（ピンチ）・Googleマップ'],
            [2, '速め（約1.7倍）', 'exp(-deltaY/60) 倍。ホイールと同じなめらかな追従で、指より少し先まで寄る（比較用）', 'Appleマップ']],
  'town': ['太営', '1989-05-20'],
}
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__PNCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares how a laptop trackpad pinch zooms the 3D view: as now (barely), one-to-one like Chrome's page zoom, or faster like Apple Maps. Also called ピンチで拡大.\">")
open(D + 'pinch.html', 'w', encoding='utf-8').write(t)
print('ok', len(t))
