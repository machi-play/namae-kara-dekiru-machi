# builds the private test page autumnbirds.html from a copy of the app (index_orig.html by default, or --src) + fix_autumnbirds.py (every variant in one file,
# chosen by window.__ABV) + page hooks + panel. The app itself is never touched.
import argparse, hashlib, json, os, sys
D = os.path.dirname(os.path.abspath(__file__)) + '/'
sys.path.insert(0, D)
import fix_autumnbirds as F
ap = argparse.ArgumentParser(); ap.add_argument('--src', default=D + 'index_orig.html'); ap.add_argument('-o', default=D + 'page/index.html'); a = ap.parse_args()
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
  /* [autumnbirds] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N});window.__R3=R3;""")
FR = {}
for v in range(4):
    fs = sorted(f for f in os.listdir(D + 'page/frames') if f.startswith(f'v{v}_')) if os.path.isdir(D + 'page/frames') else []
    FR[v] = [['frames/' + f, '丘の上・10月・' + ('夕方' if v == 3 else '昼') + '、カメラ固定'] for f in fs]
CFG = {
  'title': '秋の空の鳥（内陸の10〜11月）',
  'def': 1,
  'cards': F.CARDS,
  # [name, birthday, label, terrain]
  'towns': [['翔', '1990-10-15', '丘の上・10月', '丘の上'], ['鳥羽', '1990-11-05', '山あい・11月', '山あい'], ['翼', '1990-11-10', '川沿い・11月', '川沿い'], ['翔太', '1990-11-03', '海辺・11月（カモメ・変更なし）', '海辺']],
  'times': ['昼', '夕方'],
  'cams': [['usual', 'いつもの距離'], ['flock', '群れを追う'], ['bird', '1羽アップ']],
  'frames': FR,
}
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__ABCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares the birds crossing an inland autumn sky: the current brown sparrows, a V of white-fronted geese, a wheeling flock of starlings, or crows flying home at dusk. Buttons switch the town, the time of day and a camera that follows the birds, and a strip of frames shows the flight. Also called 秋の鳥.\">")
os.makedirs(os.path.dirname(a.o), exist_ok=True)
open(a.o, 'w', encoding='utf-8').write(t)
print('ok', a.o, len(t))
