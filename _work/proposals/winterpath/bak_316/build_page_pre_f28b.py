# builds the private test page winterpath.html from a frozen copy of main (index_orig_f63e.html) + fix_winterpath.py, the variants on the page in one page, switched by window.__WPV
# (#v0 = main as it is, #v3 the winter clearing the user picked, #v5/#v6 the paving by landmark in every season with 3's clearing) + the comparison pages' camera hooks + panel. The app itself is never touched.
import hashlib, json, sys
D = '/home/user/proposals/winterpath/'
sys.path.insert(0, D)
import fix_winterpath as F
ORIG = open(D + 'index_orig_f63e.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
t = ORIG
def rep(a, b, cnt=1):
    global t
    assert t.count(a) == cnt, (a[:90], t.count(a)); t = t.replace(a, b)
VS = [3, 5, 6]
allw = ''.join(F.wayw_js(v, 'wayW_%d' % v) if v < 5 else F.pave_js(v, 'wayW_%d' % v, 'PV_%d' % v) for v in VS) + '    const wayW=(...A)=>({%s})[window.__WPV](...A);\n' % ','.join('%d:wayW_%d' % (v, v) for v in VS)
rep(F.LG0, allw + F.pave7_js(v8=True) + F.FOOT_JS.replace(F.LOWP[0], F.LOWP[1].replace('m.parent', 'window.__WPV>=9&&m.parent')) + F.FOOT_ZOO + F.LG0 + F.FPDEF5.replace('FP=(u0,u1,v0,v1,h,c)=>{', 'FT=[],FP=(u0,u1,v0,v1,h,c)=>{if(!window.__WPV||window.__WPV<5&&!winter){B2(u0,u1,v0,v1,h,c);return}'
  + 'if(window.__WPV>=8&&u1-u0>=.002){const ft=FT[0]||(FT[0]=lgFoot(W,S,vEnd,y)),b0=Math.max(v0,ft(u0,u1,v0,0)+.0025),e0=Math.max(v0-.004,ft(u0,u1,v0,.005)+.006),k0=Math.max(e0,ft(u0,u1,v0,.035)+.006);if(v1-b0>=.002)wayP(W,u0,u1,b0,v1,e0,Math.min(v1,vr)-.004,y,h,c,R.lm,hash(R.lm+R.gi*31+R.gj+u0),k0);return}'
  + 'if(window.__WPV===7&&u1-u0>=.002&&v1-v0>=.002){wayP(W,u0,u1,v0,v1,v0-.004,Math.min(v1,vr)-.004,y,h,c,R.lm,hash(R.lm+R.gi*31+R.gj+u0));return}'))
rep(*F.WK); rep(*F.SP2)
rep(F.ZOO_C, F.ZOO_CN)
# v9's edits, each only when the page shows 9
(o9, n9), (l9, m9), (b9, c9), (p9, q9), (k9, j9), (f9, g9), (w9, x9), (s9, t9), (y9, z9) = F.V9
rep(o9, 'if(!(window.__WPV>=9))' + o9)
rep(l9, l9.replace('v0:.955', 'get v0(){return window.__WPV>=9?-.195:.955}'))
rep(b9, '{const bx=window.__WPV>=9?.59:.45,bz=.28;')
rep(p9, "person(.05,.7,'#2b4a7a').position.y=window.__WPV>=9?.0105:0;person(window.__WPV>=9?-.06:-.1,.4,'#e86f9a',.9).position.y=window.__WPV>=9?.0105:0}")
rep(k9, "castle:{w:.36,c:'#d2cabb',get v0(){return window.__WPV>=9?.755:undefined}}")
rep(w9, w9.replace('-.96,.96,-.96,.96', "...(window.__WPV>=9?[-1,1,-1,1]:[-.96,.96,-.96,.96])"))
rep(f9, f9.replace('onsen:.03}', 'onsen:.03,get castle(){return window.__WPV>=9?.03:0}}'))
# 10, 11: the onsen's entrance (11 with the porch)
rep(F.ENT_BOX[0], 'if(window.__WPV>=10){' + F.ENT_BOX[1] + '}else ' + F.ENT_BOX[0])
rep(F.ENT_OLD, 'if(window.__WPV>=10)' + F.ent_js('window.__WPV===11') + 'else ' + F.ENT_OLD)
rep(s9, 'if(window.__WPV>=9)' + t9 + 'else ' + s9)
rep(y9, 'p.position.y=GY+(window.__WPV>=9?.0165:.012)-.028')
rep(F.ZS_OLD, F.ZS_OLD.replace("SR.zp?.28:.3", "SR.zp?(window.__WPV>=8?.18:.28):.3"))
rep(F.ZOO_IF + F.ZOO_OLD, "      if(window.__WPV>=8)" + F.ZOO_NEW8.strip()[:-1] + ";\n      else if(window.__WPV===7)" + F.ZOO_NEW7.strip()[:-1] + ";\n      else if(window.__WPV>=5||winter&&window.__WPV)wayW(RS,CL,w,'#dedad2',0x2f0,'zoo');\n      else " + F.ZOO_IF.lstrip() + F.ZOO_OLD)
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
  'title': '名所の小道 ― 名所ごとの舗装と冬の雪かき',
  'fixes': '名所の入口から歩道までの小道・参道（道のない動物園の小道も。市役所の小道は歩道までの数cmだけ）。3は冬だけの雪かき（今の小さな四角い敷石）。5・6は小道の舗装を名所に合わせて変え（春夏秋冬すべて）、冬は3と同じ雪かき。7は5と同じ舗装を町の作り（少し盛り上がった面取りの石と縁石、パステルの色）で。8は7の小道が名所の階段・段・台座の一番下の段の手前で止まるようにしたもの（スタジアムで縁石と雪の土手が階段に重なっていた件）。動物園の小道も階段の足元や壁の笠石の手前で止まり、動物園の階段の下には床を確保。9は8に加えて、温泉は宿の入口から、お城は門から小道を続けたもの（温泉の露天風呂は岩が小道にかからないよう少し横へ、お城の芝生はまわりの地面と同じ高さに）。10・11は9に加えて温泉の入口を作ったもの（引き戸・のれん・踏み石・提灯、11は小さな屋根つき）。鳥居・風車・観覧車・野外ステージ・ハートの広場は小道がなく、駅・病院・学校・動物園（道あり）は自分の前庭や車道なので変わらない。',
  'def': 11,
  'cards': [[0, '現在', '小道は一色の平らな石（模様なし）。冬は雪で真っ白', ''],
            [3, '参道の雪かき（前の案）', '冬だけ：歩く所を石まで除雪、両端に低い雪の土手。舗装はどの名所も同じ小さな四角い敷石', '雪かき後の神社の参道（北海道神宮など）'],
            [5, '名所ごとの舗装＋雪かき', '寺＝延段（大小の御影石）、城＝大きな切石、温泉＝濡れた丸い石畳、時計台・噴水・図書館・商店街＝赤レンガ、公園・動物園＝真砂土、ほか＝インターロッキング。冬は3の雪かき', '京都の寺の延段（大徳寺）／安土城の大手道／銀山温泉／北海道庁赤れんが庁舎前／公園の真砂土の園路'],
            [7, '5を町の作りで（前の案）', '5と同じ舗装を、少し盛り上がった面取りの石・レンガで。両側に縁石（公園は木の縁）、色は町のパステル。冬は真ん中を除雪、目地に雪、両側にやわらかい雪の土手', '京都の寺の延段／大手道／銀山温泉／赤れんが庁舎前の歩道／公園の真砂土と木の縁'],
            [11, '10＋入口に小さな屋根（おすすめ）', '10の入口の上に切妻の小さな屋根（庇）。柱の腕木で支え、冬は屋根に雪', '道後温泉本館・旅館の玄関の庇'],
            [10, '9＋温泉の入口', '宿の真ん中の柱間を6cm引っこめた入口に格子の引き戸、♨ののれん（3枚）、小道まで続く低い踏み石、両側に赤い提灯', '銭湯・共同浴場の入口（引き戸とのれん）'],
            [9, '8＋入口から小道', '8と同じで、温泉は宿の入口から、お城は門の石の枠から歩道まで同じ舗装・縁石・雪の土手で続ける。露天風呂は岩が小道にかからないよう14cm横へ。お城の芝生はまわりの地面と同じ高さ（段なし）。門の下は雪のない敷石', '湯の町の石畳（銀山温泉）／城の大手門から続く石畳'],
            [8, '7＋階段の手前で止める', '7と同じ舗装で、名所の階段・段・台座の一番下の段の手前で小道が止まる（縁石・石・雪の土手も階段に重ならない）。動物園の階段の下に一段分の床（幅くらい）を確保', 'スタジアム・タワー・城などの正面階段の足元'],
            [6, '5と同じ、寺は玉砂利と飛び石', '寺の参道だけ白い玉砂利に飛び石。ほかは5と同じ', '明治神宮・伊勢神宮の玉砂利の参道、庭の飛び石']],
  # [name, birthday, label, landmark]
  'towns': [['直太', '2004-06-06', 'お寺', 'temple'], ['神', '2000-05-01', '鳥居（小道なし）', 'torii'], ['城', '2000-05-01', 'お城', 'castle'], ['雪', '2007-08-18', '温泉', 'onsen'],
            ['鐘太', '2000-05-01', '時計台', 'clock'], ['文', '2000-05-01', '図書館', 'library'], ['噴', '2000-05-01', '噴水', 'fountain'],
            ['店', '2000-05-01', '商店街', 'arcade'], ['園', '2000-05-01', '公園', 'park'], ['勝', '2000-05-01', 'スタジアム', 'stadium'], ['塔子', '2000-05-01', '展望タワー', 'tower'],
            ['冬真', '2014-08-16', '動物園（道なし）', 'zoo']],
  'cams': [['path', '小道'], ['low', '小道（低く）'], ['wide', 'まわりも'], ['all', '全体']],
  'camDef': {'path': {'t': [0, 0, 1.3], 'az': .5, 'el': .7, 'd': 2.8}, 'low': {'t': [0, 0, 1.4], 'az': .25, 'el': .3, 'd': 1.6}, 'wide': {'t': [0, 0, .9], 'az': .55, 'el': .62, 'd': 5.5}, 'front': {'t': [0, 0, 1.3], 'az': .5, 'el': .7, 'd': 2.8}},
}
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__ZOCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy comparing the paving of the footpaths from landmarks to the street: today one plain stone colour, white under snow in winter; the winter shovelling proposal; and paving that fits each landmark in every season (granite slabs or raked gravel with stepping stones at a temple, dressed stone at a castle, wet setts at a hot spring, red brick at Western-style buildings, park grit), shovelled in winter; the low-poly version builds that paving as slightly raised stones with edging in the town's pastel colours, and the recommended version also stops each path at the foot of the landmark's steps and gives the zoo's stair a floor at its foot. Also called 名所の参道の舗装.\">")
open(D + 'winterpath.html', 'w', encoding='utf-8').write(t)
print('ok', len(t))
