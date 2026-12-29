# builds the private test page arcadegoods.html from a frozen copy of the app (work/main_copy.html) + the proposal
# (fix_arcadegoods.py --param: goods from window.__AGV, fronts from window.__AFV) + page hooks + panel. The app itself is never touched.
#   #v0..#v2 = goods in front of the shops (v0 = the app unchanged), #D0..#D3 = entrances and windows (D0 = the app unchanged)
import hashlib, json, subprocess, sys
D = '/home/user/proposals/arcadegoods/'
SRC = D + 'work/main_copy.html'
ORIG = open(SRC, encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
subprocess.run([sys.executable, D + 'fix_arcadegoods.py', '--param', SRC, '-o', D + 'work/_param.html'], check=True)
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
  /* [arcadegoods] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__agLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__agLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N});window.__R3=R3;""")
rep("    function landmark2(k,x,y,z,face,S=2){const g=new THREE.Group();",
    "    function landmark2(k,x,y,z,face,S=2){const g=new THREE.Group();if(k==='arcade')(window.__agFoc=window.__agFoc||[]).push({x,y,z,face});")
CFG = {
  'title': '商店街：店先の品物と入口・窓',
  'vDef': 2, 'dDef': 1,
  'goods': [[0, '現在', 'いまの店先'],
            [1, 'すっきり', '花屋はひな壇とバケツ・八百屋は平台に木箱と値札・角の2軒は業種どおり・本屋の前は何も置かない'],
            [2, 'にぎやか', 'v1に裸電球・のぼり・段ボール・発泡スチロール箱・値札を足す']],
  'fronts': [[0, '現在', 'いまの窓とドア'],
             [1, '業種別', '八百屋・魚屋・花屋は間口を開け放し、ほかはガラス戸とショーウィンドウ'],
             [2, '昭和の引き戸', '木枠の引き戸と欄間、和菓子屋はのれん'],
             [3, '現代のアルミ', 'アルミ枠の大きなガラスと自動ドア、開け放しの店はシャッターボックス']],
  'towns': [['心春', '2017-06-26', '心春（やまだや左）'], ['優真', '2016-04-24', '優真（やまだや右）'], ['星奈', '2016-04-20', '星奈']],
  'cams': [['hana', '花屋'], ['yao', '八百屋'], ['sakana', '魚屋'], ['pan', 'パン屋'], ['cafe', '喫茶'], ['yama', 'やまだや'], ['hikari', 'ひかり堂'], ['michi', '通り'], ['all', '全体']],
  'camDef': {'hana': {'p': [-.08, .32, -.15], 't': [.24, .1, -.6]}, 'yao': {'p': [.08, .32, -.15], 't': [-.24, .1, -.6]},
             'sakana': {'p': [-.08, .32, 1.0], 't': [.24, .1, .55]}, 'pan': {'p': [.05, .28, .6], 't': [-.25, .1, 0]},
             'cafe': {'p': [-.05, .28, -.6], 't': [.25, .1, 0]},
             'yama': {'p': [.3, .35, 1.45], 't': [.6, .12, .9], 'side': 'yama'}, 'hikari': {'p': [.3, .35, 1.45], 't': [.6, .12, .9], 'side': 'hikari'},
             'michi': {'p': [0, .45, 1.3], 't': [0, .12, 0]}, 'all': {'p': [0, 1.6, 2.6], 't': [0, .2, .2]}},
}
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__AGCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares the shopping arcade (商店街): goods displayed in front of each shop (florist, greengrocer, fishmonger, bakery, café, a Japanese sweet shop and a town electrical shop on the corners) and four ways to draw the shop entrances and windows.\">")
open(D + 'arcadegoods.html', 'w', encoding='utf-8').write(t)
print('ok', len(t))
