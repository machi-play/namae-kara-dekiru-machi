# builds the private test page stationvend.html from index_orig.html (a copy of main at 19dc9ccb, md5 checked) + fix_station_vend.py (every variant in one page,
# chosen by window.__SVV) + camera hooks + the comparison panel (src/panel.js). The app itself is never touched.
#   #v0 現在, #v1 ホームに2台, #v2 駅前に2台, #v3 ホームの端に1台
import hashlib, json, os, sys
D = os.path.dirname(os.path.abspath(__file__)) + '/'
sys.path.insert(0, D)
import fix_station_vend as F
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
md5 = hashlib.md5(ORIG.encode('utf-8')).hexdigest()
assert md5 == '19dc9ccb2f3d6775565aba169a4ab23f', md5
t = ORIG
def rep(a, b):
    global t
    assert t.count(a) == 1, (a[:90], t.count(a)); t = t.replace(a, b)
for a, b in F.edits(None, page=True):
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
  'title': '駅（自動販売機と点字ブロックの案）',
  'def': 2,
  # [variant, name, description, reference]
  'cards': [[0, '現在', 'ホームに平らな黄色い帯が1本と、赤と青の箱が2つ（青い箱に屋根の柱が刺さっている）', ''],
            [1, 'ホームに2台', 'ホームの屋根の柱をはさんで自販機を2台、横にリサイクルボックス。点字ブロックはホームの端の内方線付き点状ブロックだけ', 'JR東日本の地方駅ホーム（上屋の柱の脇の自販機）'],
            [2, '駅前に2台', '自販機2台とリサイクルボックスを駅舎の右の駅前に。点字ブロックは道路から入口まで、裏口からスロープを上ってホームの端まで続く', '国交省 バリアフリー整備ガイドライン（旅客施設編）の誘導経路、駅前の自販機コーナー'],
            [3, 'ホームの端に1台', 'ホームの右端に自販機1台とリサイクルボックス。点字ブロックはホームの端と、階段とスロープの上と下の点状ブロック', '無人駅のホーム端の自販機、階段・スロープの前後の警告ブロック']],
  'towns': json.load(open('/home/user/proposals/crane/work/page_towns.json', encoding='utf-8')),
  'cams': [['plat', 'ホーム'], ['front', '駅前'], ['ramp', 'スロープ'], ['wide', '駅全体'], ['all', 'まち']],
  # cameras in the landmark's frame: t = target (x along the line, y up, z toward the street), az from the street side, el, d
  'camDef': {'plat': {'t': [.42, .2, -.2], 'az': 2.18, 'el': .38, 'd': .95}, 'front': {'t': [.2, .1, .65], 'az': .7, 'el': .44, 'd': .95},
             'ramp': {'t': [.22, .13, .02], 'az': 1.75, 'el': .3, 'd': .8}, 'wide': {'t': [0, .1, 0], 'az': .6, 'el': .52, 'd': 3.6}},
}
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__SVCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares looks for its railway station: drink vending machines with a lit display and a recycling bin on the platform or by the entrance, and yellow tactile paving (warning dots along the platform edge, guiding bars from the street and the back door up the ramp to the platform). Also called 自動販売機, 点字ブロック.\">")
open(D + 'stationvend.html', 'w', encoding='utf-8').write(t)
print('ok', len(t), 'from main md5', md5)
