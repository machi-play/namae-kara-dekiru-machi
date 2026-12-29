# builds the private test page lhdots.html from a frozen copy of the app (index_orig.html) + the proposal (fix_lhdots.py, every variant in one file,
# chosen by window.__LHV, read every frame) + page hooks + panel. The app itself is never touched.
#   #v0 = the app unchanged, #v1 光に溶ける, #v2 うすれる
import hashlib, json, sys
D = '/home/user/proposals/lhdots/'
sys.path.insert(0, D)
import fix_lhdots as F
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
t = ORIG
def rep(a, b, cnt=1):
    global t
    assert t.count(a) == cnt, (a[:90], t.count(a)); t = t.replace(a, b)
for a, b in F.edits(None, page=True):
    rep(a, b)
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [lhdots] camera presets and a debug handle for the comparison page */
  window.__LHD=()=>world?{world,THREE,camera,controls,scene,fitAll:()=>{zoomTo=null;rotLeft=0;fit(true);syncUI()},setPose:o=>{zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI()}}:null;""")
CFG = {
  'title': '灯台の光のまわりの点（星）',
  'def': 1,
  'cards': [[0, '現在', '灯台のまわりの大きな光の輪の中に夜空の星がそのまま透けて、ピンクの上で青緑の点に見える', ''],
            [1, '光に溶ける', '光の輪の明るいところでは星が消え、輪のふちに向かって少しずつ戻る', '灯台の夜景写真（長時間露光でも灯火の光芒の中には星が写らない）'],
            [2, 'うすれる', '光の明るさに応じて星が暗くなる。輪の中心は空、外寄りでは明るい星だけがかすかに残る', '街灯のそばで見上げた夜空（まぶしさで暗い星から見えなくなる）']],
  # [n1, month1, n2, month2, label]
  'towns': [['灯子', '3', '海斗', '5', '春の夜（海子港）'], ['灯子', '3', '星斗', '5', '満天の星（星子町）']],
  'cams': [['a', '灯室1'], ['b', '灯室2'], ['c', '灯室3'], ['d', '灯室4'], ['all', '全体']],
}
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__LHCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares how the night sky's stars look behind the lighthouse lamp's big halo: today they show through it as small teal dots; the proposals let the halo wash them out. Also called 灯台の光のまわりの点.\">")
open(D + 'lhdots.html', 'w', encoding='utf-8').write(t)
print('ok', len(t))
