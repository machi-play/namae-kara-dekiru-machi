# builds the private test page sheep.html from a frozen copy of the app (index_orig.html) + the proposal (fix_sheep.py, every variant in one file,
# chosen by window.__SSV) + page hooks + panel. The app itself is never touched.
#   #v0 = the app unchanged, #v1 サフォーク, #v2 コリデール, #v3 サウスダウン（ベビードール）親子
import hashlib, json, sys
D = '/home/user/proposals/sheep/'
sys.path.insert(0, D)
import fix_sheep as F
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
  /* [sheep] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N,sun});window.__R3=R3;""")
rep("faceOf(o.ref.gi,o.ref.gj,false,S)),S);",
    "faceOf(o.ref.gi,o.ref.gj,false,S)),S);(window.__lgFoc=window.__lgFoc||[]).push({k:o.ref.lm,x:WX(o.ref.gi-1)+S/2,y:topY(c),z:WX(o.ref.gj-1)+S/2,face:faceOf(o.ref.gi,o.ref.gj,false,S).r,S});")
CFG = {
  'title': 'ふれあい牧場の羊',
  'def': 1,
  # [variant, name, description, reference]
  'cards': [[0, '現在', '球を寄せた胴に棒の脚。草のない砂の上で、頭だけが胴から離れて下がる', ''],
            [1, 'サフォーク', '黒い顔と脚、密な白い毛、ローマ鼻と垂れた長い耳。木の飼い葉桶の干し草を食べる', '日本でいちばん多い肉用種（北海道・士別のサフォーク）'],
            [2, 'コリデール', '白い顔の額に毛の房、ひざまで毛のある白い脚、横に張った耳', '日本で長く飼われてきた毛肉兼用種'],
            [3, 'サウスダウン 親子', '小さく丸い体、口元のほかは顔まで毛、短い脚と小さな耳。子羊2頭と黒い母羊', 'ベビードール・サウスダウン（牧場で人気の小型種）']],
  # [name, birthday, label]
  'towns': [['羊子', '2003-03-21', '町1'], ['牧野', '1991-11-08', '町2']],
  'cams': [['side', '横'], ['q34', '斜め上'], ['head', '顔'], ['past', '放牧地'], ['pen', '囲い'], ['all', '全体']],
  # cameras in the farm's frame: t = target (x right, y up, z toward the gate), az from the gate side, el, d
  'camDef': {'side': {'t': [.52, .05, -.5], 'az': 1.5708, 'el': .2, 'd': .6}, 'q34': {'t': [.5, .05, -.47], 'az': .75, 'el': .6, 'd': 1.0},
             'head': {'t': [.54, .045, -.53], 'az': .15, 'el': .5, 'd': .5}, 'past': {'t': [-.33, .05, .4], 'az': .9, 'el': .35, 'd': .6},
             'pen': {'t': [.52, .05, -.5], 'az': .4, 'el': .95, 'd': 1.9}},
}
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__SSCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares more lifelike sheep for the petting farm: a black-faced Suffolk, a white-faced Corriedale with a topknot and a small round Babydoll Southdown ewe with lambs, each with a fleece of wool locks, slender legs with dark hooves, a neck and head that stay joined while they eat hay from a wooden trough. Also called ふれあい牧場の羊.\">")
open(D + 'sheep.html', 'w', encoding='utf-8').write(t)
print('ok', len(t))
