# builds the private test page carspawn.html from a frozen copy of the app (index_orig.html) + the proposal (fix_carspawn.py, every variant in one file,
# chosen by window.__CSV) + page hooks + panel. The app itself is never touched.
#   #v0 = the app unchanged, #v1 フェード, #v2 縮んで消える (#v2a 短く, #v2b 鼻先で, #v2c 最後に急に), #v3 断面にふた, #v4 端の覆道
#   python3 build_page.py  (reads index_orig.html, a copy of main, from this folder; writes carspawn.html here)
import hashlib, json, sys
import os
D = os.path.dirname(os.path.abspath(__file__)) + '/'
sys.path.insert(0, D)
import fix_carspawn as F
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
t = ORIG
def rep(a, b, cnt=1):
    global t
    assert t.count(a) == cnt, (a[:90], t.count(a)); t = t.replace(a, b)
for a, b in F.edits('page', page=True):
    rep(a, b)
# page hooks: camera presets, a debug handle, the island-edge road ends for the camera, a hold on the animation for the frame strips
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__lgLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [carspawn] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N});window.__R3=R3;""")
rep("if(!reduce.matches)(R3.still?anim.filter(f=>f.live):anim).forEach(f=>f(t));", "if(!reduce.matches&&!window.__csHold)(R3.still?anim.filter(f=>f.live):anim).forEach(f=>f(t));")
rep("      CARS.forEach(c=>{c.p=pose(c)});\n", "      CARS.forEach(c=>{c.p=pose(c)});\n      window.__csT={CARS,segOf,line,choose,nb,DIR,opp,pose,ends:ports.filter(([c,d])=>!nb(c,d)).map(([c,d])=>({c,d,x:WX(c.i)+.5+DIR[d][0]*.5,y:topY(c),z:WX(c.j)+.5+DIR[d][1]*.5,a:DIR[d][0],b:DIR[d][1]}))};\n")
CFG = {
  'title': '車の出入り（島の端の道で、車の断面を見せない）',
  'def': '2b',
  # [variant, name, description, reference]
  'cards': [['0', '現在', '島の端で車が切られ、切り口から中（がらんどう）が見える', ''],
            ['1', 'フェード', '端の手前半マスで車がすっと薄くなって消える。戻る車は端から薄く現れる', '映画・テレビのフェードアウト／フェードイン'],
            ['2', '縮んで消える', '端の手前半マスで車が車輪の位置へ縮んで消える。戻る車はふくらんで現れる', 'アニメやゲームの「しゅっと縮んで消える」表現'],
            ['2a', '縮んで消える・短く', '車の先が端まで25cm（1/4マス）に来てから、なめらかに縮みはじめる。小さくなりながら端へ進み、端の3cm手前で点になって消える', 'アニメやゲームの「しゅっと縮んで消える」表現'],
            ['2b', '縮んで消える・鼻先で', '車の先が端に着くまで元の大きさのまま走り、そこで先を端につけたまま車の半分の長さ（18cm）進むあいだに縮んで消える。端そのもので消え、はみ出さない', 'アニメで物が一点に吸いこまれて消える表現'],
            ['2c', '縮んで消える・最後に急に', '車の先が端まで20cmでもほぼ元の大きさ（98%）。端に着くころでも7割の大きさで、そこから一気に縮み、端の2cm手前で消える', 'アニメの「ため」のある動き（ゆっくり→最後に速く）'],
            ['3', '断面にふた', '切られ方は今のまま、切り口を部品ごとの色の濃い面でふさぐ（中は見えない）', '自動車のカットモデル（切り口を塗った展示模型）'],
            ['4', '端の覆道', '端の道の外側半マスにコンクリートの覆道。車は暗い中へ入り、切れるのは奥の壁の中だけ', '道路の覆道（スノーシェッド）・鉄道模型の「トンネルでレイアウトの端を隠す」']],
  'towns': [],
  'cams': [['out', '端（外から）'], ['in', '端（町から）'], ['all', '全体']],
  # frame strips per variant: [file, caption]
  'strips': {v: [['v%so' % v, '出ていく（島の外から）'], ['v%si' % v, '入ってくる（島の外から）']] + ([['v%st' % v, '出ていく（町から）']] if v in ('0', '4') else []) for v in ('0', '1', '3', '4')},
}
# 2 and its sub-variants: the same close-up frames at one road end on the edge (the car's centre at the same distances from the edge in every strip), going out and coming in
for v in ('2', '2a', '2b', '2c'):
    CFG['strips'][v] = [['c%so' % v, '出ていく（島の端の道を近くから。数字は車の真ん中から島の端までの長さ。車の長さは36cm）'], ['c%si' % v, '入ってくる（同じ場所、同じ長さのコマ）'], ['cmp_o', 'くらべる：上から 2・2a・2b・2c（出ていく、同じコマ）']]
CFG['towns'] = json.load(open(D + 'page_towns.json', encoding='utf-8'))
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__CSCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares ways for cars to leave and come back at a road end on the island edge without their cut-open inside showing: fade, shrink, a lid on the cut, or a short road shed at the edge. Also called 車の出入り.\">")
open(D + 'carspawn.html', 'w', encoding='utf-8').write(t)
print('ok', len(t))
