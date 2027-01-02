# builds the private test page zoo2.html from a frozen copy of the app (index_orig.html) + the proposal (fix_zoo.py --param: the fixes and every
# flower-bed variant in one file, chosen by window.__ZOV) + page hooks + panel. The app itself is never touched.
#   #v0 = the app unchanged; #v1..#v4 = gate (10, 11, 16), balloon (17), den (19) and footpath (45) fixed, with flower bed variant 1..4 (20)
import hashlib, json, sys
D = '/home/user/proposals/zoo2/'
sys.path.insert(0, D)
import fix_zoo as F
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
t = ORIG
def rep(a, b, cnt=1):
    global t
    assert t.count(a) == cnt, (a[:90], t.count(a)); t = t.replace(a, b)
for a, b in F.edits(param=True):
    rep(a, b)
# page hooks (as on the other comparison pages): camera presets, a debug handle, the zoo's spot and its footpath for the camera
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__lgLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [zoo2] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N});window.__R3=R3;""")
rep("faceOf(o.ref.gi,o.ref.gj,false,S)),S);",
    "faceOf(o.ref.gi,o.ref.gj,false,S)),S);(window.__lgFoc=window.__lgFoc||[]).push({k:o.ref.lm,x:WX(o.ref.gi-1)+S/2,y:topY(c),z:WX(o.ref.gj-1)+S/2,face:faceOf(o.ref.gi,o.ref.gj,false,S).r,S});")
rep("mid:1})})}", "mid:1})})}window.__zpPath=ZPATH.map(z=>[WX(z.c.i)+.5,topY(z.c),WX(z.c.j)+.5]);")
CFG = {
  'title': '動物園：門・風船・ほら穴・入口からの道・真ん中の花壇',
  'fixes': '1〜4はどれも：肉球マークを門のアーチの上に／扉を約85°まで開く／アーチの端を赤い玉の中心へ向けて玉に収め、金の受け金具／子どもの赤い風船を消す／ライオンの柵にかかる岩のほら穴を消す／道路のない動物園（4町）は入口から歩道まで石の小道（段差は階段）。カードは真ん中の丸い花壇の案。',
  'def': 1,
  # [variant, name, description, reference]
  'cards': [[0, '現在', 'いまの本体のまま（花壇は緑の株と小花）', ''],
            [1, '季節の花壇', '外の輪と内の輪の2重の植え込みに真ん中の株。春パンジー＋チューリップ・夏マリーゴールド＋サルビア・秋小菊＋ホウキギ・冬ハボタン', '日本の公園・動物園の円形花壇の季節の植え替え（日比谷公園・上野動物園の花壇など）'],
            [2, 'トピアリー（ゾウ）', '芝の上に刈り込みのゾウ（門の方を向く）、足もとにベゴニアの輪。冬は雪をかぶる', '動物園の入口のトピアリー（サンディエゴ動物園など）'],
            [3, 'ヤシとカンナ', 'カナリーヤシ（フェニックス）を真ん中に、赤・橙・黄のカンナ。冬はカンナを刈ってヤシだけ', '宮崎のフェニックス自然動物園ほか、南国風の動物園の植栽'],
            [4, 'グラスと多年草', '岩のまわりに観賞用グラス（チカラシバ・ススキ）、夏はトリトマとエキナセア。冬は枯れ草を立てたまま', '動物園の自然風植栽（ナチュラリスティック・プランティング）']],
  # [name, birthday, label]
  'towns': [['心桜', '2014-06-12', '道なし①（丘）'], ['冬真', '2014-08-16', '道なし②（丘・冬）'], ['陸空', '1994-12-27', '道なし③（丘・冬）'], ['翼空', '1991-09-11', '道なし④（丘・秋）'],
            ['馬夏', '2015-04-23', '山あい'], ['獅香', '1997-06-07', '海辺'], ['鹿雪', '2005-04-09', '川沿い・冬'], ['猿熊', '1981-12-13', '丘・冬']],
  'cams': [['gate', '門'], ['bed', '花壇'], ['lion', 'ライオン'], ['path', '入口からの道'], ['zoo', '動物園'], ['all', '全体']],
  # cameras in the zoo's frame: t = target (x right, y up, z toward the gate), az from the gate side, el, d
  'camDef': {'gate': {'t': [0, .45, 1.42], 'az': .45, 'el': .3, 'd': 2.0}, 'bed': {'t': [0, .12, -.03], 'az': .35, 'el': .55, 'd': 1.15},
             'lion': {'t': [-.8, .12, .62], 'az': .5, 'el': .55, 'd': 1.5}, 'zoo': {'t': [0, .1, 0], 'az': .4, 'el': .75, 'd': 5.2},
             'front': {'t': [0, .2, 1.6], 'az': .3, 'el': .6, 'd': 4.0}, 'path': {'t': [0, 0, 0], 'az': .3, 'el': 1.1, 'd': 8}},
}
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__ZOCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares fixes to the zoo landmark (a gate whose arch now ends in the red balls with the paw badge on its crown and the gates opened wider, the child's balloon and the lion's rock den removed, a paving-stone footpath with steps from the gate to the street for zoos no road reaches) and four plantings for the round flower bed in the middle: seasonal bedding, a topiary elephant, a palm with cannas, ornamental grasses. Also called 動物園の門と花壇.\">")
open(D + 'zoo2.html', 'w', encoding='utf-8').write(t)
print('ok', len(t))
