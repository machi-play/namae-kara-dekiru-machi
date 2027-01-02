# builds the private test page winterpath.html from a frozen copy of main (v2/index_orig.html) + fix_winterpath.py, all variants in one page, switched by window.__WPV
# (#v0 = main as it is, #v1 the first proposal, #v2..#v4 the clearer ones) + the comparison pages' camera hooks + panel. The app itself is never touched.
import hashlib, json, sys
D = '/home/user/proposals/winterpath/'
sys.path.insert(0, D)
import fix_winterpath as F
ORIG = open(D + 'v2/index_orig.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
t = ORIG
def rep(a, b, cnt=1):
    global t
    assert t.count(a) == cnt, (a[:90], t.count(a)); t = t.replace(a, b)
VS = sorted(F.VARIANTS)
allw = ''.join(F.wayw_js(v, 'wayW_%d' % v) for v in VS) + '    const wayW=(...A)=>({%s})[window.__WPV](...A);\n' % ','.join('%d:wayW_%d' % (v, v) for v in VS)
rep(F.LG0, allw + F.LG0 + F.FPDEF)
rep(*F.WK); rep(*F.SP2)
rep("FP=(u0,u1,v0,v1,h,c)=>{if(!winter){", "FP=(u0,u1,v0,v1,h,c)=>{if(!winter||!window.__WPV){")
rep(F.ZOO_C, F.ZOO_CN)
rep(F.ZOO_OLD, "      else if(window.__WPV)wayW(RS,CL,w,'#dedad2',0x2f0);\n" + F.ZOO_OLD)
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__lgLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [winterpath] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N});window.__R3=R3;""")
rep("faceOf(o.ref.gi,o.ref.gj,false,S)),S);",
    "faceOf(o.ref.gi,o.ref.gj,false,S)),S);(window.__lgFoc=window.__lgFoc||[]).push({k:o.ref.lm,x:WX(o.ref.gi-1)+S/2,y:topY(c),z:WX(o.ref.gj-1)+S/2,face:faceOf(o.ref.gi,o.ref.gj,false,S).r,S});")
CFG = {
  'title': '冬の名所の小道 ― 雪をもう少し取りのぞく',
  'fixes': '冬だけの違い。名所の入口から歩道までの石の小道・参道（病院の車回しの間の歩道、市役所の入口の小道、道のない動物園の小道も）の雪の残り方。芝生・屋根・ほかの地面の雪はそのまま。ほかの季節も今のまま。',
  'def': 3,
  'cards': [[0, '現在', '冬は小道が雪で真っ白になり、どこが道か分からない（動物園の小道だけは1と同じ）', ''],
            [1, '掃いた小道（前の案）', 'ハートの広場の入口と同じ：中央を半分ほど掃き、踏まれた雪の跡、両わきに雪', 'ハートの広場の冬の小道（12/10 ユーザー決定）'],
            [2, '中央を広く', '掃いた幅を道の4分の3に広げ、踏まれた雪の跡は少しだけ', '公園の園路をハンドガイド除雪機で一往復したあと（札幌・大通公園の園路など）'],
            [3, '参道の雪かき', '歩く所（8割）をスコップで石まで除雪、濡れて暗い石、両端に低い雪の土手', '雪かき後の神社の参道（北海道神宮の参道など）'],
            [4, '全幅を除雪', '道の幅いっぱい除雪、目地にだけ薄く雪、端にうすい雪のふち', '朝の雪かき後の寺の石畳（永平寺・金閣寺の参道の石畳など）']],
  # [name, birthday, label, landmark]
  'towns': [['城', '2000-05-01', 'お城', 'castle'], ['直太', '2004-06-06', 'お寺', 'temple'], ['勝', '2000-05-01', 'スタジアム', 'stadium'], ['医', '2000-05-01', '病院', 'hospital'],
            ['雪', '2007-08-18', '温泉', 'onsen'], ['時男', '2000-05-01', '時計台', 'clock'], ['光浜', '2000-05-01', '灯台', 'light'],
            ['冬真', '2014-08-16', '動物園（道なし）', 'zoo'], ['愛子', '2000-05-01', 'ハートの広場（見本・変えない）', 'heart']],
  'cams': [['path', '小道'], ['low', '小道（低く）'], ['all', '全体']],
  'camDef': {'path': {'t': [0, 0, 1.3], 'az': .5, 'el': .7, 'd': 2.8}, 'low': {'t': [0, 0, 1.4], 'az': .25, 'el': .3, 'd': 1.6}, 'front': {'t': [0, 0, 1.3], 'az': .5, 'el': .7, 'd': 2.8}},
}
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__ZOCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy comparing how much snow is left on the stone footpaths from landmarks to the street in winter: today they go flat white; the first proposal sweeps the middle like the heart plaza's way in; three more variants clear more (a wider swept band, a shrine approach shovelled to wet stone with low banks, the whole width cleared with snow only in the joints). Also called 冬の参道.\">")
open(D + 'winterpath.html', 'w', encoding='utf-8').write(t)
print('ok', len(t))
