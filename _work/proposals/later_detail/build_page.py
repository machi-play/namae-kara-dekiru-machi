# builds the private test page later_detail.html from a frozen copy of the app (index_main3.html, merge 3) + the proposal (fix_later.py, every variant)
# + page hooks + panel. The app's module code is kept as text; a small loader applies the chosen version's exact-once edits (#v0 / #v1 / #v2 / #v3)
# and runs it. The app itself is never touched.
import hashlib, json, sys
D = '/home/user/proposals/later_detail/'
sys.path.insert(0, D)
import fix_later as F
ORIG = open(D + 'index_main3.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
t = ORIG
def rep(a, b, cnt=1):
    global t
    assert t.count(a) == cnt, (a[:90], t.count(a)); t = t.replace(a, b)
# page hooks (as on the other comparison pages): camera presets, a debug handle, the landmark's spot for the camera
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__lgLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [later_detail] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N});window.__R3=R3;""")
# while a preset camera is held (until the first wheel/drag/tap), the eye is not stepped out of boxes nor tilted at low angles, so the preset shows what it names
rep("    if(COL.length&&inBox(camera.position)){", "    if(!window.__lgLock&&COL.length&&inBox(camera.position)){")
rep("controls.maxPolarAngle);if(lo>0)camera.rotateX(lo*.15)}", "controls.maxPolarAngle);if(lo>0&&!window.__lgLock)camera.rotateX(lo*.15)}")
rep("faceOf(o.ref.gi,o.ref.gj,false,S)),S);lgDraw(o.ref);",
    "faceOf(o.ref.gi,o.ref.gj,false,S)),S);lgDraw(o.ref);(window.__lgFoc=window.__lgFoc||[]).push({k:o.ref.lm,x:WX(o.ref.gi-1)+S/2,y:topY(c),z:WX(o.ref.gj-1)+S/2,face:faceOf(o.ref.gi,o.ref.gj,false,S).r,S});")
SAME = '1と同じ'
CFG = {
  'title': 'あとで一覧の直し（公園・座る人・病院・競技場の照明・山の木・街灯・花畑・温泉）',
  'cards': [[0, '現在'], [1, '新'], [2, '別案'], [3, '足湯案']],
  'topics': [
    {'k': 'park', 'label': '33・35 公園', 'lm': 'park', 'season': '春',
     'towns': [['友子', '2000-05-01', '友子'], ['李子', '2000-05-01', '李子（山あい）']],
     'cams': [['gate', '入口', {'t': [-.18, .05, .92], 'az': .35, 'el': .45, 'd': 1.3}], ['edge', '敷石の端', {'t': [-.45, .05, .3], 'az': .5, 'el': .9, 'd': 1.1}],
              ['low', '正面から', {'t': [0, .05, .6], 'az': .1, 'el': .22, 'd': 2.2}], ['all', '全体', None]],
     'cards': {0: '入口は段が2つ（縁石→敷石）。広場の敷石が小道より3cm右にずれて角が欠けて見える', 1: '入口は1段（生け垣の台と敷石が同じ高さ）。広場の左端を小道にそろえ、目地も一本につなぐ', 2: SAME}},
    {'k': 'sit_heart', 'label': '36 座る人（ハートの広場）', 'lm': 'heart',
     'towns': [['蓮夏', '1993-02-19', '蓮夏']],
     'cams': [['b1', 'ベンチ左', {'t': [-.52, .08, -.25], 'az': 1.3, 'el': .15, 'd': .7}], ['b2', 'ベンチ右', {'t': [.52, .08, -.25], 'az': -1.3, 'el': .15, 'd': .7}], ['all', '全体', None]],
     'cards': {0: '座面が人の背丈の約半分（約90cm）で、すねが長すぎる', 1: 'ベンチを作り直し：座面42cm・背もたれ上端約80cm・脚つき（公園のベンチ程度）。すねは床まで', 2: '座面36cmの低いベンチ（公園の低いベンチ程度）', 3: SAME}},
    {'k': 'sit_lib', 'label': '36 座る人（図書館）', 'lm': 'library',
     'towns': [['蓮夏', '1993-02-19', '蓮夏']],
     'cams': [['ring', '丸ベンチ', {'t': [-.4, .08, .55], 'az': .3, 'el': .2, 'd': .7}], ['all', '全体', None]],
     'cards': {0: '丸ベンチの座面が高く、足がぶら下がる', 1: '丸ベンチを同じ基準の高さ（42cm）に下げ、木と下草も一緒に下げる', 2: '座面36cm', 3: SAME}},
    {'k': 'sit_onsen', 'label': '36 座る人（足湯）', 'lm': 'onsen',
     'towns': [['蓮夏', '1993-02-19', '蓮夏']],
     'cams': [['fb', '足湯', {'t': [-.5, .08, .3], 'az': .6, 'el': .25, 'd': .8}], ['fb2', '足湯（後ろ）', {'t': [-.5, .08, .3], 'az': 2.6, 'el': .25, 'd': .8}], ['all', '全体', None]],
     'cards': {0: '足湯のふちが高く、足が地面に2cm沈む', 1: 'ふちを座面の高さ（42cm）に下げ、外向きに座って足は石畳の上', 2: 'ふち36cm', 3: '湯船を石の枠で囲み、湯に向いてふちに座る。すねは湯の中、足は湯船の底（温泉街の足湯）'}},
    {'k': 'hdoor', 'label': '8 病院の扉', 'lm': 'hospital',
     'towns': [['蓮夏', '1993-02-19', '蓮夏']],
     'cams': [['door', '玄関', {'t': [-.42, .12, -.2], 'az': .15, 'el': .15, 'd': .55}], ['all', '全体', None]],
     'cards': {0: '自動ドアのガラスに青い横棒（取っ手を横切る）', 1: '青い横棒をなくす（市役所の自動ドアも同じ部品）', 2: '左右の扉それぞれに、取っ手をよけた白いすりガラス帯（衝突防止の表示）'}},
    {'k': 'hsign', 'label': '9 病院の看板', 'lm': 'hospital',
     'towns': [['蓮夏', '1993-02-19', '蓮夏']],
     'cams': [['sign', '看板', {'t': [.5, .45, -.26], 'az': .3, 'el': .15, 'd': .55}], ['side', '看板（横）', {'t': [.5, .45, -.26], 'az': 1.2, 'el': .1, 'd': .5}], ['all', '全体', None]],
     'cards': {0: '白い縦ルーバーの先が「病院」の看板を突き抜ける', 1: '看板の台を厚くしてルーバーの先を台の中に収め、看板はその4mm手前', 2: SAME}},
    {'k': 'flood', 'label': '14 競技場の照明', 'lm': 'stadium',
     'towns': [['蓮夏', '1993-02-19', '蓮夏']],
     'cams': [['f1', '照明（前）', {'t': [-.9, .66, .28], 'az': -1.2, 'el': .1, 'd': .45}], ['f2', '照明（後ろ）', {'t': [-.9, .66, .28], 'az': 1.9, 'el': .1, 'd': .45}], ['all', '全体', None]],
     'cards': {0: '照明の柱の先が灯具の板を突き抜ける', 1: '灯具を柱から少し前に出して腕を長くし、柱の先は板の後ろで止まる', 2: SAME}},
    {'k': 'trees', 'label': '53 山の木', 'lm': None,
     'towns': [['李子', '2000-05-01', '李子（すもも町）']],
     'cams': [['w1', '擁壁の上', {'w': [-6.25, .86, .47], 'az': 0, 'el': .3, 'd': 1.4}], ['w2', '擁壁（横）', {'w': [-6.25, .86, .47], 'az': 1.57, 'el': .3, 'd': 1.4}],
              ['w3', '山すそ', {'w': [-4.6, 1.0, -1.25], 'az': 1.57, 'el': .15, 'd': 1.2}], ['all', '全体', None]],
     'cards': {0: '山の木が擁壁の縁ぎりぎり・はみ出して立つ', 1: '木を縁から6cm以上内側へ。根元の輪は斜面に沿って地面に置き、葉は斜面に刺さらない（沈む木 0本）', 2: SAME, 3: SAME}},
    {'k': 'lamp', 'label': '57 果村の街灯', 'lm': None,
     'towns': [['果', '2000-04-01', '果（果村）']],
     'cams': [['l1', '玄関の階段', {'w': [-1.45, .45, -2.4], 'az': 1.2, 'el': .35, 'd': 1.4}], ['l2', '真上', {'w': [-1.45, .4, -2.0], 'az': 0, 'el': 1.2, 'd': 1.8}], ['all', '全体', None]],
     'cards': {0: '玄関前の階段の上り口のすぐ脇に街灯', 1: '［採用：新］家の階段が降りてくる歩道では、街灯を階段から15cm以上離す（反対の角へ。無理なら置かない）。どの町も同じ決まり', 2: SAME, 3: SAME}},
    {'k': 'flowers', 'label': '52 花畑', 'lm': None,
     'towns': [['花畑', '2000-07-01', '花畑（夏）'], ['花畑', '2000-10-01', '花畑（秋）']],
     'cams': [['all', '全体', None]],
     'cards': {0: '遠く用の花への切り替えが一瞬で、花畑全体の細かい粒が一度に入れ替わる', 1: '0.35秒かけて一輪ずつ入れ替える（どの花も近く用か遠く用のどちらか一方だけ）', 2: SAME, 3: SAME}},
    {'k': 'onsenwin', 'label': '73 温泉の窓（ちらつき）', 'lm': 'onsen',
     'towns': [['蓮夏', '1993-02-19', '蓮夏'], ['泉', '2000-05-01', '泉']],
     'cams': [['wl', '2階の窓（左から）', {'t': [-.62, .42, -.45], 'az': -1.9, 'el': .12, 'd': .9}], ['wr', '2階の窓（右から）', {'t': [.5, .45, -.2], 'az': 1.3, 'el': .06, 'd': .6}], ['all', '全体', None]],
     'cards': {0: '2階の窓が壁から3cm浮き、横から見ると枠とガラスの裏が同じ面でちらつく', 1: '2階の窓を2階の壁に付け、ガラスを枠より厚くして同じ面をなくす（旅館の木枠窓）', 2: SAME, 3: SAME}},
    {'k': 'onsenpost', 'label': '78 温泉の柱と窓', 'lm': 'onsen',
     'towns': [['蓮夏', '1993-02-19', '蓮夏'], ['泉', '2000-05-01', '泉']],
     'cams': [['front', '正面', {'t': [0, .2, -.2], 'az': 0, 'el': .08, 'd': 1.1}], ['all', '全体', None]],
     'cards': {0: '1階の柱が窓枠の上を通る（窓4つ）', 1: '柱を窓と窓のあいだ（柱間の端）に立て、窓はどれも柱のあいだに3cm弱の余白つき（真壁づくり）', 2: SAME, 3: SAME}},
  ],
}
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__LDCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares fixes left for later: the park's paving edge and one-step entrance, the seat height of seated people on benches, the hospital's automatic door band and sign, the stadium floodlight mast, mountain trees kept back from retaining walls, a street lamp moved away from a house's front steps, a smooth near/far switch for flower fields, and the hot-spring inn's windows, front posts and footbath.\">")
# the module code becomes text; a loader applies the chosen version's edits and runs it
k = t.index('<script type="module">'); e = t.index('</script>', k)
code = t[k + len('<script type="module">'):e]
EDITS = {str(v): F.edits(v) for v in (1, 2)}
EDITS['3'] = F.edits(1, tuple('bathwet' if p == 'bath' else p for p in F.PARTS))
for v, L in EDITS.items():
    s = code
    for a, b in L:
        assert s.count(a) == 1, (v, a[:80]); s = s.replace(a, b)
ej = json.dumps(EDITS, ensure_ascii=False).replace('</', '<\\/').replace('<!--', '<\\!--')
loader = ('<script type="text/plain" id="ldsrc">' + code + '</script>\n<script type="application/json" id="ldedits">' + ej + '</script>\n'
          '<script type="module">/* [later_detail] runs the app with the chosen version: #v0 the app as it is, #v1 新, #v2 別案, #v3 新 with the footbath in the water (default 1) */\n'
          '{const m=location.hash.match(/^#v(\\d)$/),v=m?+m[1]:1;window.__LDV=[0,1,2,3].includes(v)?v:1;let s=document.getElementById(\'ldsrc\').textContent;'
          'const E=JSON.parse(document.getElementById(\'ldedits\').textContent)[window.__LDV]||[];for(const [a,b] of E){const i=s.indexOf(a);if(i<0||s.indexOf(a,i+1)>=0)throw new Error(\'edit anchor\');s=s.slice(0,i)+b+s.slice(i+a.length)}'
          'const sc=document.createElement(\'script\');sc.type=\'module\';sc.textContent=s;document.body.appendChild(sc)}')
t = t[:k] + loader + t[e:]
open(D + 'later_detail.html', 'w', encoding='utf-8').write(t)
print('ok', len(t))
