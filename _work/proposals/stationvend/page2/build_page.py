# builds the private test page stationbin.html from index_orig.html (a copy of main at 1b078195 = merge44, md5 checked) + fix_station_bin.py (案3 of fix_station_vend.py
# with the holed bin and its markings, chosen by window.__SVV) + camera hooks + the comparison panel (src/panel.js). The app itself is never touched.
#   #v0 現在, #v1 案3 ＋ 穴のあいたリサイクルボックス, #v2-#v4 the same with a marking under the inlets (白い表示, リサイクルの帯, 色分けの表示)
import hashlib, json, os, sys
D = os.path.dirname(os.path.abspath(__file__)) + '/'
sys.path.insert(0, os.path.dirname(D[:-1]))
import fix_station_bin as F
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
md5 = hashlib.md5(ORIG.encode('utf-8')).hexdigest()
assert md5 == '1b078195e1165497576f5787913ecc8b', md5
t = ORIG
def rep(a, b):
    global t
    assert t.count(a) == 1, (a[:90], t.count(a)); t = t.replace(a, b)
for a, b in F.page_edits():
    rep(a, b)
rep("    {const dy=eyeY(camera.position.distanceTo(controls.target),", "    if(!window.__lgLock){const dy=eyeY(camera.position.distanceTo(controls.target),")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [stationvend] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N});window.__R3=R3;""")
rep("function landmark(k,x,y,z,fo={r:0,d:0},S=2){const face=fo.r;", "function landmark(k,x,y,z,fo={r:0,d:0},S=2){const face=fo.r;(window.__lgFoc=window.__lgFoc||[]).push({k,x,y,z,face,S});")
rep("R3.co&&R3.co.go(T,hits,lab,()=>tok===mkTok);", "/* [stationvend] this page: no landmark tour, the panel's cameras keep the view */")
rep("if(!RV){const moved=clearSight(),lift=floorAt(camera.position.x,camera.position.z)+.12-camera.position.y;", "if(!RV&&!window.__lgLock){const moved=clearSight(),lift=floorAt(camera.position.x,camera.position.z)+.12-camera.position.y;")
CFG = {
  'title': '駅（自販機横のリサイクルボックスの案）',
  'def': 1,
  # [variant, name, description, reference]
  'cards': [[0, '現在（自販機なし）', 'ホームに平らな黄色い帯が1本と、赤と青の箱が2つ', ''],
            [1, '案3 ＋ 穴のあいたリサイクルボックス', 'ホームの右端に自販機1台。となりの灰色の箱はそのままで、前の2つの丸が本当の穴になる（中が暗く、ふちが少し盛り上がる）', '駅のホームの自販機横の灰色のリサイクルボックス'],
            [2, '案1 ＋ 白い表示', '案1の箱の、それぞれの穴の下に白い札。黒い字で「かん／びん」「ペット／ボトル」と2行で書いてある', 'JR東日本の駅のホームのリサイクルボックス（穴の下の白い表示）'],
            [3, '案1 ＋ リサイクルの帯', '案1の箱の、穴の下に紺色の帯を1本。白いリサイクルマーク（3つの矢印）と「リサイクル」の字', '駅や公共施設のリサイクルボックスの「リサイクル」の帯'],
            [4, '案1 ＋ 色分けの表示', '案1の箱の、それぞれの穴の下に色の札。左は青で缶とびんの絵と「かん／びん」、右はオレンジでペットボトルの絵と「ペット／ボトル」', '飲料メーカーの自販機横の色分けされたリサイクルボックス']],
  'towns': json.load(open('/home/user/proposals/crane/work/page_towns.json', encoding='utf-8')),
  'cams': [['plat', 'ホーム'], ['bin', 'ボックス'], ['binf', '穴（正面）'], ['binl', '表示（正面）'], ['bino', '穴（ななめ）'], ['wide', '駅全体'], ['all', 'まち']],
  # cameras in the landmark's frame: t = target (x along the line, y up, z toward the street), az from the street side, el, d
  'camDef': {'bin': {'t': [.65, .17, -.17], 'az': -1.45, 'el': .2, 'd': .34}, 'binf': {'t': [.638, .186, -.1735], 'az': -1.5708, 'el': .18, 'd': .15}, 'binl': {'t': [.638, .156, -.1735], 'az': -1.5708, 'el': .1, 'd': .17},
             'bino': {'t': [.638, .186, -.1735], 'az': -2.25, 'el': .3, 'd': .17}, 'plat': {'t': [.42, .2, -.2], 'az': 2.18, 'el': .38, 'd': .95},
             'wide': {'t': [0, .1, 0], 'az': .6, 'el': .52, 'd': 3.6}},
}
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__SVCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that shows the recycling bin beside the drink vending machine at the end of its railway station's platform, a plain grey box whose two round inlets are now real holes, with three ways of marking it as a recycling bin. Also called リサイクルボックス, 自動販売機.\">")
open(D + 'stationbin.html', 'w', encoding='utf-8').write(t)
print('ok', len(t), 'from main md5', md5)
