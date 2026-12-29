# builds the private test page winterflowers.html from a copy of the app (index_orig.html by default, or --src) + fix_winterflowers.py (every variant in one file,
# chosen by window.__WFV) + page hooks + panel. The app itself is never touched.
import argparse, hashlib, json, os, sys
D = os.path.dirname(os.path.abspath(__file__)) + '/'
sys.path.insert(0, D)
import fix_winterflowers as F
ap = argparse.ArgumentParser(); ap.add_argument('--src', default=D + 'index_orig.html'); ap.add_argument('-o', default=D + 'winterflowers.html'); ap.add_argument('--towns'); a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
print('source md5', hashlib.md5(t.encode('utf-8')).hexdigest())
def rep(x, y):
    global t
    assert t.count(x) == 1, (x[:90], t.count(x)); t = t.replace(x, y)
for x, y in F.edits(None, page=True):
    rep(x, y)
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__lgLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [winterflowers] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N});window.__R3=R3;""")
CFG = {
  'title': '冬の花畑（一面の花畑・冬）',
  'def': 0,
  'cards': F.CARDS,
  'towns': [['雪ひまわり', '1990-06-10', '雪ひまわり（夏の花＋雪）'], ['梅子', '1990-06-10', '梅子（ウメ）'], ['季', '1990-12-10', '季（12月）'], ['百合', '1990-02-01', '百合（白い花畑・2月）'], ['椿', '1990-06-10', '椿（ツバキ）']],
  'cams': [['close', '花畑アップ'], ['usual', 'いつもの距離'], ['far', '全体']],
  'camDef': {'close': {'az': .78, 'el': .55, 'd': 2.4}, 'usual': {'az': .78, 'el': .75, 'd': 8.5}},
}
if a.towns: CFG['towns'] = json.loads(a.towns)
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__WFCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares what a town's big flower field looks like in winter: winter-blooming daffodils or ornamental cabbage, a field resting under snow with straw mulch, or early rapeseed and pheasant's-eye coming through thin snow. Also called 冬の花畑.\">")
open(a.o, 'w', encoding='utf-8').write(t)
print('ok', a.o, len(t))
