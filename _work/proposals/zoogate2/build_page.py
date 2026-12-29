# builds the private test page zoogate2.html from a frozen copy of the app (index_orig.html) + zoo2 (fix_zoo.py --param) + this proposal (fix_zoogate2.py --param)
# + zoo2's page hooks + panel. The app itself is never touched.
#   #v0 = the app unchanged; #v5 = zoo2 with bed 2 and its gold collar (image 241); #v1..#v4 = zoo2 with bed 2 and gate 1..4
import hashlib, json, sys
D = '/home/user/proposals/zoogate2/'
sys.path.insert(0, '/home/user/proposals/zoo2'); sys.path.insert(0, D)
import fix_zoo as F
import fix_zoogate2 as G
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
t = ORIG
def rep(a, b, cnt=1):
    global t
    assert t.count(a) == cnt, (a[:90], t.count(a)); t = t.replace(a, b)
for a, b in F.edits(param=True) + G.edits(0, param=True):
    rep(a, b)
# zoo2's page hooks: camera presets, a debug handle, the zoo's spot and its footpath for the camera
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__lgLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [zoogate2] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N});window.__R3=R3;""")
rep("faceOf(o.ref.gi,o.ref.gj,false,S)),S);",
    "faceOf(o.ref.gi,o.ref.gj,false,S)),S);(window.__lgFoc=window.__lgFoc||[]).push({k:o.ref.lm,x:WX(o.ref.gi-1)+S/2,y:topY(c),z:WX(o.ref.gj-1)+S/2,face:faceOf(o.ref.gi,o.ref.gj,false,S).r,S});")
rep("mid:1})})}", "mid:1})})}window.__zpPath=ZPATH.map(z=>[WX(z.c.i)+.5,topY(z.c),WX(z.c.j)+.5]);")
PI = 3.14159
CFG = {
  'title': '動物園の門：アーチと赤い玉のつなぎ方',
  'fixes': '0以外はどれも決定済みの直しを入れた形：肉球マークはアーチの頂上に／扉は約85°／子どもの風船・ほら穴なし／道のない動物園は入口から歩道まで石の小道／真ん中はトピアリー（ゾウ）。カードはアーチと柱の上の玉のつなぎ方だけが違う。',
  'def': 2,
  # [variant, name, description, reference]
  'cards': [[0, '現在', 'いまの本体のまま（アーチが柱と玉を突き抜ける、肉球マークが看板に半分埋まる）', ''],
            [5, '受け金具（前の案）', 'アーチを玉の中心へ斜めに差し込み、金の口金（画像241の形）', ''],
            [1, '擬宝珠の親柱', '赤い玉は柱の上の飾り（擬宝珠）としてそのまま。アーチは柱の内側の面から立ち上がり、看板の下へ。玉にもかさ石にも触れない', '橋の親柱の擬宝珠（日本橋・三条大橋）と、柱の内側から立ち上がる公園の鉄のアーチ門'],
            [2, '玉の上の座金', '赤い玉はそのまま。玉のてっぺんに金の座金を載せ、アーチの脚をまっすぐ下ろして座金に収める', '門柱の球飾りの上に金物を据えて鉄のアーチを受ける洋風の門（公園・庭園の鋳鉄の門）'],
            [3, '柱頭で受ける（玉なし）', '玉をやめ、柱の上に一回り小さい柱頭を重ね、その上にアーチの脚を立てる', '柱頭（インポスト）からアーチが立ち上がる古典的なアーチ門'],
            [4, '門柱灯', '1と同じアーチで、赤い玉を白い球の門柱灯（金の台座）に。夕方と夜は灯る', '洋館・学校・公園の門柱の上の球形の門灯']],
  # [name, birthday, label]
  'towns': [['獅香', '1997-06-07', '海辺'], ['馬夏', '2015-04-23', '山あい'], ['鹿雪', '2005-04-09', '川沿い・冬'], ['心桜', '2014-06-12', '道なし（丘）']],
  'cams': [['front', '門の正面'], ['side', '横'], ['back', '後ろ（中から）'], ['jf', 'つなぎ目（前）'], ['jb', 'つなぎ目（後ろ）'], ['bed', '花壇'], ['all', '全体']],
  # cameras in the zoo's frame: t = target (x right, y up, z toward the gate), az from the gate side, el, d
  'camDef': {'front': {'t': [0, .5, 1.42], 'az': 0, 'el': .08, 'd': 1.7}, 'side': {'t': [0, .5, 1.42], 'az': PI / 2, 'el': .1, 'd': 1.5},
             'back': {'t': [0, .5, 1.42], 'az': PI, 'el': .15, 'd': 1.7}, 'jf': {'t': [.3, .58, 1.42], 'az': .35, 'el': .12, 'd': .6},
             'jb': {'t': [.3, .58, 1.42], 'az': 2.5, 'el': .25, 'd': .6}, 'bed': {'t': [0, .12, -.03], 'az': .35, 'el': .55, 'd': 1.15},
             'path': {'t': [0, 0, 0], 'az': .3, 'el': 1.1, 'd': 8}},
}
P = open(D + 'src/panel.js', encoding='utf-8').read()
P = P.replace("const ST={v:CFG.def,town:0,scene:'町',cam:'gate'};", "const ST={v:CFG.def,town:0,scene:'町',cam:'front'};")
assert "cam:'front'" in P
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__ZOCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares four ways for the zoo gate's green arch to meet the red balls on its pillars: balls as post finials with the arch rising from the pillars, a gold base ring on each ball carrying the arch's legs, capitals instead of balls, and globe gate lamps. Also called 動物園の門のアーチ.\">")
open(D + 'zoogate2.html', 'w', encoding='utf-8').write(t)
print('ok', len(t))
