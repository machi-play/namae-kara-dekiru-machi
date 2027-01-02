# builds the private test page plots.html from a copy of the app (index_orig.html by default, or --src) + fix_plots.py (cards 0 / 5 / 6 / 7 = stairs in one
# file, chosen by window.__PLV) + page hooks + panel. The app itself is never touched.
import argparse, hashlib, json, os, sys
D = os.path.dirname(os.path.abspath(__file__)) + '/'
sys.path.insert(0, D)
import fix_plots as F
ap = argparse.ArgumentParser(); ap.add_argument('--src', default=D + 'index_orig.html'); ap.add_argument('-o', default=D + 'plots.html'); ap.add_argument('--towns'); a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
print('source md5', hashlib.md5(t.encode('utf-8')).hexdigest())
def rep(x, y):
    global t
    assert t.count(x) == 1, (x[:90], t.count(x)); t = t.replace(x, y)
t = F.apply_new(t, F.page_new())
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__lgLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [plots] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N});window.__R3=R3;""")
CFG = {
  'title': '花は3×3の花畑だけ（区画の花）',
  'def': 5,
  'cards': F.PCARDS,
  'towns': [['椿', '1990-06-10', '椿町（冬）'], ['菜', '1990-04-10', '菜町（春）'], ['菫', '1990-04-10', '菫町（春）'], ['藤', '1990-05-10', '藤町（春）', 3.92]],
  'cams': [['usual', 'いつもの距離'], ['close', 'アップ'], ['far', '全体']],
  'camDef': {'close': {'az': .78, 'el': .9, 'd': 3.2}, 'usual': {'az': .78, 'el': .75, 'd': 8.5}},
}
if a.towns: CFG['towns'] = json.loads(a.towns)
P = open(D + 'src/panel.js', encoding='utf-8').read().replace("cam:'close'", "cam:'usual'")
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__PLCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares the flower plots: plants scattered over the lawn now, plain lawn with flowers only in the 3×3 field, a second field, and no plant on any flight of steps. Also called 区画の花壇.\">")
open(a.o, 'w', encoding='utf-8').write(t)
print('ok', a.o, len(t))
