# builds the private test page stationbin.html from index_orig.html (a copy of main at 15412935, md5 checked) + fix_station_bin.py (案3 of fix_station_vend.py
# with each bin, chosen by window.__SVV) + camera hooks + the comparison panel (src/panel.js). The app itself is never touched.
#   #v0 現在, #v3 案3 のまま, #v4 案A 赤と白, #v5 案B 缶とペットの2つ箱, #v6 案C 濃い灰色とオレンジのふた
import hashlib, json, os, sys
D = os.path.dirname(os.path.abspath(__file__)) + '/'
sys.path.insert(0, os.path.dirname(D[:-1]))
import fix_station_bin as F
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
md5 = hashlib.md5(ORIG.encode('utf-8')).hexdigest()
assert md5 == '15412935f80d4782e5a30ec4b9931a57', md5
t = ORIG
def rep(a, b):
    global t
    assert t.count(a) == 1, (a[:90], t.count(a)); t = t.replace(a, b)
for a, b in F.page_edits():
    rep(a, b)
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__lgLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [stationvend] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N});window.__R3=R3;""")
rep("function landmark(k,x,y,z,fo={r:0,d:0},S=2){const face=fo.r;", "function landmark(k,x,y,z,fo={r:0,d:0},S=2){const face=fo.r;(window.__lgFoc=window.__lgFoc||[]).push({k,x,y,z,face,S});")
CFG = {
  'title': '駅（自販機横のリサイクルボックスの案）',
  'def': 4,
  # [variant, name, description, reference]
  'cards': [[0, '現在', 'ホームに平らな黄色い帯が1本と、赤と青の箱が2つ', ''],
            [3, 'ホームの端に1台（今のボックス）', 'ホームの右端に自販機1台。ボックスは灰色の四角い箱に、ふたの板と平たい黒い丸が2つ', '無人駅のホーム端の自販機'],
            [4, '案A 赤と白', '自販機と同じ赤で、上の部分が白。丸い投入口が2つ、ふちが赤く盛り上がる。下に缶とペットボトルの絵、足元に濃い赤の帯', '飲料メーカーの自販機横の赤いリサイクルボックス（上部が白、丸い投入口が2つ）'],
            [5, '案B 缶とペットの2つ箱', '灰緑色の箱を2つ並べる。自販機側が缶（黄色のふち）、外側がペットボトル（青いふち）。それぞれ下に絵', '駅や公園の缶・ペットボトル分別の2連リサイクルボックス'],
            [6, '案C 濃い灰色とオレンジのふた', '濃い灰色の箱に、オレンジの上部。投入口のふちは濃い灰色。下に缶とペットボトルの絵', '樹脂製の濃い灰色の回収ボックス（オレンジのふた）']],
  'towns': json.load(open('/home/user/proposals/crane/work/page_towns.json', encoding='utf-8')),
  'cams': [['bin', 'ボックス'], ['plat', 'ホーム'], ['wide', '駅全体'], ['all', 'まち']],
  # cameras in the landmark's frame: t = target (x along the line, y up, z toward the street), az from the street side, el, d
  'camDef': {'bin': {'t': [.65, .17, -.17], 'az': -1.45, 'el': .2, 'd': .34}, 'plat': {'t': [.42, .2, -.2], 'az': 2.18, 'el': .38, 'd': .95},
             'wide': {'t': [0, .1, 0], 'az': .6, 'el': .52, 'd': 3.6}},
}
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__SVCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares looks for the recycling bin beside the drink vending machine at the end of its railway station's platform: a red and white bin, a twin bin for cans and PET bottles, and a dark grey bin with an orange top. Also called リサイクルボックス, 自動販売機.\">")
open(D + 'stationbin.html', 'w', encoding='utf-8').write(t)
print('ok', len(t), 'from main md5', md5)
