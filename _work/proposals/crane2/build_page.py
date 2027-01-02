# builds the private test page crane2.html from a frozen copy of the app (index_orig.html) + the decided crane script (../crane/fix_crane.py --variant 4)
# + this proposal (fix_crane2.py, every variant in one file, chosen by window.__CRB) + page hooks + panel. The app itself is never touched.
#   #v0 = the crane as it is (with the decided 案4 cycle), #v1 hammerhead, #v2 flat-top, #v3 luffing, #v4 JCC type, #v5 the shape as it is with only the mast's top fixed, #v6 JCC type in detail on a short mast
import hashlib, json, sys
D = '/home/user/proposals/crane2/'
sys.path.insert(0, D)
sys.path.insert(0, '/home/user/proposals/crane/')
import fix_crane as F0
import fix_crane2 as F
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
t = F0.apply(ORIG, F0.edits(4))
def rep(a, b, cnt=1):
    global t
    assert t.count(a) == cnt, (a[:90], t.count(a)); t = t.replace(a, b)
for a, b in F.edits(None, page=True):
    rep(a, b)
# page hooks (as on the other comparison pages): camera presets, a debug handle, the landmark's spot for the camera
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__lgLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [crane2] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N});window.__R3=R3;""")
rep("faceOf(o.ref.gi,o.ref.gj,false,S),S);",
    "faceOf(o.ref.gi,o.ref.gj,false,S),S);(window.__lgFoc=window.__lgFoc||[]).push({k:o.ref.lm,x:WX(o.ref.gi-1)+S/2,y:topY(c),z:WX(o.ref.gj-1)+S/2,face:faceOf(o.ref.gi,o.ref.gj,false,S).r,S});")
CFG = {
  'title': 'クレーン本体の形（新しいビルの工事）',
  'def': 6,
  # [variant, name, description, reference]
  'cards': [[0, '現在', '今の形（四角い旋回体・棒のジブ・三角すいの頂部）。動きは決定した案4（ハーフPCを3枚積んで消える）', ''],
            [1, 'ハンマーヘッド', '格子の塔頂（キャットヘッド）からジブとカウンタージブへ吊り材。三角格子のジブの下をトロリーが走る。後ろにおもりの板と巻上げドラム、根元の横に運転室', 'Liebherr EC-H・Potain MD などの水平ジブ式'],
            [2, 'トップレス（フラットトップ）', '塔頂も吊り材もなし。深い格子のジブとカウンタージブが同じ高さで一直線。おもりはカウンタージブの下', 'Potain MDT・Liebherr EC-B などのフラットトップ式'],
            [3, 'ラッフィング（起伏）ジブ', '旋回台に機械室・立てたおもり・Aフレーム。格子ジブを起伏ロープで起こし、角度で吊り位置を変える（フックはジブ先端から）', 'Liebherr HC-L・Wolff などの起伏式'],
            [4, 'JCC型', '白い起伏式。マスト頂部にクライミングフレーム、赤帯の箱形機械室と後ろのおもり、背の高いAフレーム、先端が赤白のジブ', '国内の高層ビル工事に多いJCC（北川鉄工所）型クライミングクレーン'],
            [5, '今の形のまま（はみ出しだけ直す）', '形は0と同じ。マスト頂部の斜材と横材を6mm下げ、丸い端がマストの上に飛び出さないようにした', ''],
            [6, 'JCC型（詳しく・低い旋回体）', '旋回体を最上階の約1.5階上に下げ、マストはクライミングフレーム2段で建物の床につなぐ（間に昇降ジャッキ）。手すり付きの旋回台、はしご付き機械室、積み重ねたおもり、低いAフレームに起伏シーブ、前面ガラスの運転室、先細りの格子ジブと先端シーブ。巻上げロープは2本掛けで黄黒しまのフックブロック（シーブ・スイベル・フック）へ、フックに吊り天秤、8本の玉掛けワイヤでハーフPCのトラス筋を吊る。高さはジブの起伏角で出す', '国内の高層ビル工事のJCC-V型クライミングクレーン、ハーフPC（オムニア版）の天秤吊り']],
  'towns': [],
  'cams': [['near', '工事現場'], ['head', 'クレーン頂部'], ['top', '真上'], ['all', '全体'], ['floor', '最上階'], ['hook', 'フック・吊り具'], ['cab', '運転室・機械室'], ['jibtop', 'ジブ先端']],
  # cameras in the landmark's frame: t = target (x right, y up, z toward the street), az from the street side, el, d
  'camDef': {'near': {'t': [.38, 1.0, -.35], 'az': .9, 'el': .32, 'd': 5.6}, 'head': {'t': [.5, 1.9, -.7], 'az': 1.05, 'el': .25, 'd': 3.0},
             'top': {'t': [.35, .2, -.4], 'az': .0, 'el': 1.35, 'd': 3.9}, 'floor': {'t': [.33, 1.13, -.42], 'az': .9, 'el': .5, 'd': 1.3},
             # cameras following a moving part (the panel updates them every frame): az from the street side, or from the jib's own direction with rel
             'hook': {'follow': 'hook', 'dy': -.04, 'az': .7, 'el': .2, 'd': .42}, 'cab': {'follow': 'cab', 'rel': 1, 'az': 2.5, 'el': .35, 'd': .85},
             'jibtop': {'follow': 'head', 'rel': 1, 'az': 2.0, 'el': .35, 'd': .55}},
}
CFG['towns'] = json.load(open('/home/user/proposals/crane/work/page_towns.json', encoding='utf-8'))
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__CRCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares shapes of the tower crane at the new-district construction landmark, after real tower cranes: hammerhead, flat-top, luffing jib and the Japanese JCC climbing type; the crane keeps its pick-and-place cycle of precast floor slabs. Also called クレーン本体の形.\">")
open(D + 'crane2.html', 'w', encoding='utf-8').write(t)
print('ok', len(t))
