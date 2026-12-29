# builds the private test page arcadewin.html from a frozen copy of the app (work/main_copy.html = index_orig.html)
# + the decided arcade change (../arcadegoods/fix_arcadegoods.py --goods 1 --front 1, D1) + this proposal (fix_arcadewin.py --param:
# the variant from window.__AWV) + page hooks + panel. The app itself is never touched.   #v0..#v4 (v0 = D1 as decided, unchanged)
import hashlib, json, subprocess, sys
D = '/home/user/proposals/arcadewin/'
SRC = D + 'work/main_copy.html'
print('source md5', hashlib.md5(open(SRC, 'rb').read()).hexdigest())
subprocess.run([sys.executable, '/home/user/proposals/arcadegoods/fix_arcadegoods.py', '--goods', '1', '--front', '1', SRC, '-o', D + 'work/_d1.html'], check=True)
subprocess.run([sys.executable, D + 'fix_arcadewin.py', '--param', D + 'work/_d1.html', '-o', D + 'work/_param.html'], check=True)
t = open(D + 'work/_param.html', encoding='utf-8').read()
def rep(a, b, cnt=1):
    global t
    assert t.count(a) == cnt, (a[:90], t.count(a)); t = t.replace(a, b)
# the close cameras stand inside the arcade, so on this page a solid box that holds the point looked at does not push the eye out
rep("inBox=p=>COL.some(b=>p.x>b[0]&&p.y>b[1]&&p.z>b[2]&&p.x<b[3]&&p.y<b[4]&&p.z<b[5]);",
    "inBox=p=>COL.some(b=>p.x>b[0]&&p.y>b[1]&&p.z>b[2]&&p.x<b[3]&&p.y<b[4]&&p.z<b[5]&&!(controls.target.x>b[0]&&controls.target.y>b[1]-.3&&controls.target.z>b[2]&&controls.target.x<b[3]&&controls.target.y<b[4]&&controls.target.z<b[5]));")
# page hooks (as on the other comparison pages): camera presets, a debug handle, the arcade's spot for the camera
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__agLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [arcadewin] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__agLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__agLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N});window.__R3=R3;""")
rep("    function landmark2(k,x,y,z,face,S=2){const g=new THREE.Group();",
    "    function landmark2(k,x,y,z,face,S=2){const g=new THREE.Group();if(k==='arcade')(window.__agFoc=window.__agFoc||[]).push({x,y,z,face});")
CFG = {
  'title': '商店街：2階の窓',
  'vDef': 2,
  'wins': [[0, '現在', 'D1（業種別の入口）のまま'],
           [1, 'すっきり', '白い上げ下げ窓とアルミの横長連窓を交互に（武蔵小山パルムなど改装後の商店街）'],
           [2, '店ごと', '手すり付き引き違い・上げ下げ窓・横長連窓・出窓・看板建築の小窓・出格子を一軒ずつ（戸越銀座・砂町銀座）'],
           [3, '昭和の木造', '虫籠窓・出格子・木の手すり・木の出窓（谷中銀座・柴又帝釈天参道）'],
           [4, '看板建築', '平らな正面に小さな鉄枠の窓を並べ、上に帯（神田須田町・江戸東京たてもの園）']],
  'towns': [['心春', '2017-06-26', '心春'], ['優真', '2016-04-24', '優真'], ['星奈', '2016-04-20', '星奈']],
  'cams': [['laneR', '通りの2階（右）'], ['laneL', '通りの2階（左）'], ['front', '入口側'], ['right', '外側（右）'], ['left', '外側（左）'], ['back', '奥の入口側'], ['all', '全体']],
  'camDef': {'laneR': {'p': [-.2, .5, .82], 't': [.27, .45, -.1]}, 'laneL': {'p': [.2, .5, .82], 't': [-.27, .45, -.1]}, 'front': {'p': [0, .6, 2.3], 't': [0, .42, .6]},
             'right': {'p': [2.7, 1.0, .3], 't': [.9, .45, 0]}, 'left': {'p': [-2.7, 1.0, .3], 't': [-.9, .45, 0]},
             'back': {'p': [0, .6, -2.3], 't': [0, .42, -.6]}, 'all': {'p': [1.7, 1.5, 2.1], 't': [0, .35, 0]}},
}
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__AGCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares the upper-floor windows of the shopping arcade (商店街) shops: sash windows, ribbon windows, bay windows, lattices, 虫籠窓 and 看板建築-style small windows, varied shop by shop.\">")
open(D + 'arcadewin.html', 'w', encoding='utf-8').write(t)
print('ok', len(t))
