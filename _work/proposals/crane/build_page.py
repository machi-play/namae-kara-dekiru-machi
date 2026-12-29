# builds the private test page crane.html from a frozen copy of the app (index_orig.html) + the proposal (fix_crane.py, every variant in one file,
# chosen by window.__CRV) + page hooks + panel. The app itself is never touched.
#   #v0 = the app unchanged, #v1 鉄骨（H形鋼）, #v2 鉄筋の束（積み上げ）, #v3 ハーフPC床板（沈み込み）, #v4 ハーフPC床板（積み上げ・少し残して消える）
import hashlib, json, sys
D = '/home/user/proposals/crane/'
sys.path.insert(0, D)
import fix_crane as F
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
t = ORIG
def rep(a, b, cnt=1):
    global t
    assert t.count(a) == cnt, (a[:90], t.count(a)); t = t.replace(a, b)
for a, b in F.edits(None, page=True):
    rep(a, b)
# page hooks (as on the other comparison pages): camera presets, a debug handle, the landmark's spot for the camera
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__lgLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [crane] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N});window.__R3=R3;""")
rep("faceOf(o.ref.gi,o.ref.gj,false,S),S);",
    "faceOf(o.ref.gi,o.ref.gj,false,S),S);(window.__lgFoc=window.__lgFoc||[]).push({k:o.ref.lm,x:WX(o.ref.gi-1)+S/2,y:topY(c),z:WX(o.ref.gj-1)+S/2,face:faceOf(o.ref.gi,o.ref.gj,false,S).r,S});")
CFG = {
  'title': 'クレーンと資材置き場（新しいビルの工事）',
  'def': 1,
  # [variant, name, description, reference]
  'cards': [[0, '現在', 'ジブが左右にゆれ、オレンジの荷がどこからともなく上下する', ''],
            [1, '鉄骨（H形鋼）', 'ビルの横の置き場に角材を敷いてH形鋼を2段に積む。1本ずつ2点吊りで最上階へ運び、置いたら消える', 'JASS 6 鉄骨工事の建方（仮置き場・受け台・1ピース吊り）'],
            [2, '鉄筋の束', '仮囲いの内側に鉄筋の束を受け台に置く。最上階に3束まで積み上がり、3束目のあとまとめて消える', '公共建築工事標準仕様書 5章 鉄筋の保管（角材の上・種類別）と荷揚げ'],
            [3, 'ハーフPC床板', 'クレーンの足元の奥にPC床板を桟木をはさんで平積み。最上階に置くと床に沈んで消える', 'ハーフPCa床板（オムニア板）の平積み保管と揚重'],
            [4, 'ハーフPC床板（積み上げ）', '置き場と4点吊りは3と同じ。最上階に桟木をはさんで3枚まで積み、3枚目を置いたあと少し残してからまとめて消える', 'ハーフPCa床板（オムニア板）の仮置き（桟木・段積み）と揚重']],
  # [name, birthday, label]
  'towns': [['太営', '1989-05-20', '海辺'], ['山未', '2003-01-27', '山あい'], ['TOWN2', '', '丘の上'], ['TOWN3', '', '川沿い']],
  'cams': [['near', '工事現場'], ['yard', '資材置き場'], ['top', '真上'], ['all', '全体'], ['floor', '最上階']],
  # cameras in the landmark's frame: t = target (x right, y up, z toward the street), az from the street side, el, d
  'camDef': {'near': {'t': [.38, .85, -.35], 'az': .9, 'el': .36, 'd': 5.4}, 'top': {'t': [.35, .2, -.4], 'az': .0, 'el': 1.35, 'd': 3.6}, 'floor': {'t': [.33, 1.13, -.42], 'az': .9, 'el': .5, 'd': 1.3}},
  'yardCam': {'0': {'t': [.62, .12, -.15], 'az': 1.1, 'el': .65, 'd': 1.7}, '1': {'t': [.8, .1, -.42], 'az': 1.2, 'el': .62, 'd': 1.7},
              '2': {'t': [.64, .08, -.1], 'az': 1.25, 'el': .75, 'd': 1.5}, '3': {'t': [.76, .1, -.8], 'az': 2.25, 'el': .62, 'd': 1.7}, '4': {'t': [.76, .1, -.8], 'az': 2.25, 'el': .62, 'd': 1.7}},
}
TOWNS = json.load(open(D + 'work/page_towns.json', encoding='utf-8')) if len(sys.argv) < 2 else json.loads(sys.argv[1])
CFG['towns'] = TOWNS
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__CRCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares versions of the tower crane at the new-district construction landmark: a material yard of steel beams, rebar bundles or precast floor slabs on timber bearers, and a crane that picks a piece, lifts it to the top floor of the rising tower, sets it down and goes back. Also called クレーンと資材置き場.\">")
open(D + 'crane.html', 'w', encoding='utf-8').write(t)
print('ok', len(t))
