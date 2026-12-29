# builds the private test page lmground.html from a frozen copy of the app (index_orig.html) + the proposal
# (main_fix_lmground.py, with the rule read from window.__LGV) + page hooks + panel. The app itself is never touched.
#   #v0 = the app unchanged, #v1 = new rule (driveway), #v2 = new rule + small car park beside the driveway
import hashlib, json, sys
D = '/home/user/proposals/lmground/'
sys.path.insert(0, D)
import main_fix_lmground as F
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
t = ORIG
def rep(a, b, cnt=1):
    global t
    assert t.count(a) == cnt, (a[:90], t.count(a)); t = t.replace(a, b)
for a, b in F.WHEEL_FEET + F.TOWER + F.WAY_OUT + F.edits(1, True) + F.drive_edits('(window.__HDV|0)'):
    rep(a, b)
# page hooks (as on the other comparison pages): camera presets, a debug handle, the landmark's spot for the camera
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__lgLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [lmground] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N});window.__R3=R3;""")
rep("faceOf(o.ref.gi,o.ref.gj,false,S)),S);lgDraw(o.ref);",
    "faceOf(o.ref.gi,o.ref.gj,false,S)),S);lgDraw(o.ref);(window.__lgFoc=window.__lgFoc||[]).push({k:o.ref.lm,x:WX(o.ref.gi-1)+S/2,y:topY(c),z:WX(o.ref.gj-1)+S/2,face:faceOf(o.ref.gi,o.ref.gj,false,S).r,S});")
CFG = {
  'title': '名所の敷地：白い敷石をやめる',
  'def': 1, 'lmDef': 'torii',
  'cards': [[0, '現在', '敷地も手前の区画も白い敷石'],
            [1, '新ルール', '周りと同じ草地＋歩道／車の来る名所は車寄せ'],
            [2, '新ルール＋駐車場', '車寄せの横に小さな駐車場（学校・スタジアム・温泉・動物園）']],
  # [key, label, needs a driveway]
  'lms': [['torii', '鳥居', 0], ['clock', '時計台', 0], ['light', '灯台', 0], ['mill', '風車', 0], ['wheel', '観覧車', 0], ['park', '公園', 0], ['stage', '野外ステージ', 0],
          ['tower', '展望タワー', 0], ['fountain', '噴水広場', 0], ['library', '図書館', 0], ['newtown', 'ビル工事', 0], ['heart', 'ハートの広場', 0], ['castle', 'お城', 0],
          ['temple', 'お寺', 0], ['arcade', '商店街', 0],
          ['hall', '市役所', 1], ['hospital', '病院', 1], ['school', '学校', 1], ['stadium', 'スタジアム', 1], ['onsen', '温泉街', 1], ['zoo', '動物園', 1]],
  # [name, birthday, label]  (the four ways a 2x2 site meets its street; the zoo's own three)
  'towns': [['蓮夏', '1993-02-19', '丘・手前に1区画'], ['陽誠', '2016-01-28', '海辺・横向き'], ['冬悠', '1988-02-24', '山あい・横向き'], ['彩香', '2002-01-14', '丘・道路に直接']],
  'townsLight': [['夏冬', '2006-12-23', '海辺・砂浜'], ['陽誠', '2016-01-28', '海辺・別の浜'], ['星小', '2018-03-08', '海辺・海側が段差'], ['愛美', '2001-12-19', '川沿い・海なし']],
  'townsZoo': [['愛美', '2001-12-19', '川沿い・手前に1区画'], ['蓮夏', '1993-02-19', '丘・横向き'], ['健光', '2003-01-25', '丘・道路に直接']],
  'topics': [['lg', '名所の敷地'], ['dr', '市役所・病院の車寄せ']],
  'titleD': '市役所・病院の車寄せ',
  'cardsD': {'hall': [[0, '現在', '車寄せ1本（入口と出口が同じ）・駐車場も同じ切り下げ'],
                      [1, 'ループ＋横断歩道', '左から入り庇の下を通って右へ出る一方通行・扉前は段差＋縁石・中央の歩道から横断歩道で玄関へ・駐車場は出口側から'],
                      [2, '段差なし＋車止め', '同じループで玄関前は石敷きの段差なし・車止めの柱で歩行者を分ける・駐車場は専用の出入口']],
             'hospital': [[0, '現在', '車寄せ1本・駐車場の中に救急車'],
                          [1, 'ロータリー＋横断歩道', '左から入り庇の下で乗り降りして右へ・島にバス/タクシー乗り場と歩道・駐車場は出口側から・救急は右端の専用レーン'],
                          [2, '段差なし＋車止め', '同じロータリーで玄関前は段差なし＋車止め・駐車場は専用の出入口・救急は右端の専用レーン']]},
  'cams': [['near', '名所'], ['top', '真上'], ['all', '全体']],
  'camDef': {'near': {'az': .55, 'el': .6, 'd': 5.2, 'dy': .2, 'fwd': .6}, 'top': {'az': .0, 'el': 1.3, 'd': 4.6, 'dy': 0, 'fwd': .5}},
}
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__LGCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares how landmark plots meet the street: the current pale paved slab, versus grass like the neighbouring plots with a footpath, or an asphalt driveway with a dropped kerb for landmarks people drive to (city hall, hospital, school, stadium, hot-spring inn, zoo). Also called 名所の敷地 or landmark ground comparison.\">")
open(D + 'lmground.html', 'w', encoding='utf-8').write(t)
print('ok', len(t))
