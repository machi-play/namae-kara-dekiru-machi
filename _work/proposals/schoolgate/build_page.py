# builds the private test page schoolgate.html from index_orig.html (a copy of main at e91d0135, md5 checked) + fix_schoolgate.py (every variant in one page,
# chosen by window.__SGV) + camera hooks + the comparison panel (src/panel.js). The app itself is never touched.
#   #v0 現在, #v1 昭和の鉄筋校舎, #v2 平成の校舎, #v3 木の新しい校舎と体育館, #v4 現在＋明かりだけ直す (--variant 0 --lights)
import hashlib, json, os, sys
D = os.path.dirname(os.path.abspath(__file__)) + '/'
sys.path.insert(0, D)
import fix_schoolgate as F
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
md5 = hashlib.md5(ORIG.encode('utf-8')).hexdigest()
assert md5 == 'e91d013545beee4825ced71c3ab54d8a', md5
t = ORIG
def rep(a, b):
    global t
    assert t.count(a) == 1, (a[:90], t.count(a)); t = t.replace(a, b)
for a, b in F.edits(None, page=True):
    rep(a, b)
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__lgLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [schoolgate] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N});window.__R3=R3;""")
rep("function landmark(k,x,y,z,fo={r:0,d:0},S=2){const face=fo.r;", "function landmark(k,x,y,z,fo={r:0,d:0},S=2){const face=fo.r;(window.__lgFoc=window.__lgFoc||[]).push({k,x,y,z,face,S});")
CFG = {
  'title': '小学校（玄関と校舎の案）',
  'def': 1,
  # [variant, name, description, reference]
  'cards': [[0, '現在', '玄関のひさしが左の1階の窓にかかっている。ドアの上の横棒は、上のガラスがひさしに隠れて棒だけに見える', ''],
            [1, '昭和の鉄筋校舎', 'いまの校舎のまま整える。玄関のひさしを窓にかからない幅にして少し上げ、ドアの上の明かり取りのガラスが見えるようにした。横の壁の窓も正面とそろえ、校庭に朝礼台', '昭和の公立小学校の鉄筋校舎（時計塔と昇降口）'],
            [2, '平成の校舎', '校庭側の2階と3階にベランダ、いちばん上の階にひさし、屋上にフェンス。玄関と朝礼台は1と同じ', '平成の公立小学校のベランダつき校舎と屋上フェンス'],
            [3, '木の新しい校舎と体育館', '窓に木の縦格子、木のひさしの下に天井までのガラス扉（上の横棒なし）。校庭の右奥に体育館と渡り廊下、朝礼台', '木を使った近年の小学校（木の縦格子の外壁、体育館と渡り廊下）'],
            [4, '現在＋明かりだけ直す', 'いまの校舎のまま、明かりだけ変える。夜は学校の明かりをすべて消し、夕方は玄関以外の窓をすべてつける（1〜3にも入っている）', '夜は無人で消灯、夕方は先生が残って全部の教室に明かりがつく学校']],
  'towns': json.load(open('/home/user/proposals/crane/work/page_towns.json', encoding='utf-8')),
  'cams': [['front', '正面'], ['door', '玄関'], ['wide', '全体'], ['all', 'まち']],
  # cameras in the landmark's frame: t = target (x right, y up, z toward the street), az from the street side, el, d
  'camDef': {'front': {'t': [-.03, .4, -.3], 'az': .04, 'el': .12, 'd': 2.3}, 'door': {'t': [0, .17, -.25], 'az': .25, 'el': .3, 'd': 1.1},
             'wide': {'t': [0, .2, -.1], 'az': .45, 'el': .45, 'd': 3.2}},
}
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__SGCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares looks for its elementary school: the entrance canopy under the clock tower kept clear of the windows with the door's transom glass showing, and three whole-school looks (a Showa concrete block, a Heisei block with balconies, a modern school with wood louvres and a gym). Also called 小学校, 昇降口.\">")
open(D + 'schoolgate.html', 'w', encoding='utf-8').write(t)
print('ok', len(t), 'from main md5', md5)
