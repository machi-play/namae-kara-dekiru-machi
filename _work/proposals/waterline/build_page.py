# builds the private test page waterline.html from a frozen copy of the app (work/index_orig.html) + the proposal (fix_waterline.py, every variant in one file,
# chosen when a town is built by window.__WLV) + page hooks + panel. The app itself is never touched.
#   #v0 = the app unchanged, #v1 水中の光（推奨）, #v2 少しにごった川
import hashlib, json, sys
D = '/home/user/proposals/waterline/'
sys.path.insert(0, D)
import fix_waterline as F
ORIG = open(D + 'work/index_orig.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
t = F.apply(ORIG, None, page=True)
def rep(a, b, cnt=1):
    global t
    assert t.count(a) == cnt, (a[:90], t.count(a)); t = t.replace(a, b)
# page hooks (as on the other comparison pages): camera presets and a debug handle
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__wlLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [waterline] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__wlLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__wlLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N});window.__R3=R3;""")
CFG = {
  'title': '橋のたもとの水面に出る縦線（later_list 82）',
  'def': 1,
  # [variant, name, description, reference]
  'cards': [[0, '現在', '橋の本体の角（親柱の真下）が水の中まで続き、その縦の角が透けて水面に細い線として見える', ''],
            [1, '水中の光', '水面から8cmより深い川の石（川底・護岸・橋台・橋の本体）は日なたも影もなくなり、空からのやわらかい光だけで同じ石の色に沈む。水面より上は何も変わらない', '澄んだ川でも深い所の石垣は水の色に溶けて見える（鴨川・中之島の護岸）'],
            [2, '少しにごった川', '川の水面の不透明度を .86 から .94 へ。水の中の物がおよそ半分しか透けない（線はうすく残る）', '街なかの川のうすい濁り（隅田川・道頓堀）']],
  # [name, birthday, label]
  'towns': [['織江', '2000-05-01', '織江']],
  'cams': [['end', '橋のたもと'], ['arch', '水面すれすれ'], ['over', '斜め上から'], ['all', '全体']],
  # cameras in the bank end's frame (u along the road toward the bridge's middle, y up, o across toward the river beside the bridge)
  'camDef': {'end': {'p': [-.05, .7, 1.35], 't': [-.47, .3, .5]}, 'arch': {'p': [.1, .38, 1.25], 't': [-.42, .25, .45]}, 'over': {'p': [1.6, 2.2, 3.2], 't': [-.2, .1, .6]}},
}
if len(sys.argv) > 1:
    CFG['towns'] = json.loads(sys.argv[1])
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__WLCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares ways to stop a thin vertical line showing on the river's surface where a stone arch bridge meets the bank (the bridge body's corner under the clear water): the current app, underwater light that fades the river's stone below the surface, and slightly less clear water.\">")
open(D + 'waterline.html', 'w', encoding='utf-8').write(t)
print('ok', len(t))
