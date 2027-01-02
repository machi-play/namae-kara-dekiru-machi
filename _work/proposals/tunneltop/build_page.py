# builds the private test page (tunneltop.html) from the frozen copy of the app the curved-foot proposals are made on (../mtfoot/index_orig.html)
# + fix_mtfoot.py variant 1 + fix_paddy.py variant 1 (= the paddy page's v4) + fix_tunneltop.py + page hooks + panel. The app itself is never touched.
#   #v0 the app unchanged, #v1..#v3 paddy v4 + fix_tunneltop variants 1..3, #v4 paddy v4 as it is (the 244 view)
import hashlib, json, sys
D = '/home/user/proposals/tunneltop/'
M_D = '/home/user/proposals/mtfoot/'
sys.path.insert(0, M_D)
sys.path.insert(0, D)
import fix_mtfoot as M
import fix_paddy as Pd
import fix_tunneltop as T
ORIG = open(M_D + 'index_orig.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
t = ORIG
def rep(a, b, cnt=1):
    global t
    assert t.count(a) == cnt, (a[:90], t.count(a)); t = t.replace(a, b)
n0 = t.count('\n')
for a, b in M.PAIRS('[null,%s][Math.min(1,window.__DEV|0)]' % M.mvjs(1)):
    rep(a, b)
for a, b in Pd.edits(None, page=True, pv='[0,1,1,1,1][window.__DEV|0]'):
    rep(a, b)
for a, b in T.edits(t, T.page_tv([0, 1, 2, 3, 0])):
    rep(a, b)
assert t.count('\n') == n0
NV = 5
rep('<script type="importmap">', '<script>window.__DEV=Math.min(%d,+((location.hash.match(/^#v(\\d)$/)||[])[1]||0))</script>\n<script type="importmap">' % (NV - 1))
rep("function frame(t){requestAnimationFrame(frame);if(!world||R3.busy||document.hidden||!onScreen)return;",
    "function frame(t){requestAnimationFrame(frame);if(!world||R3.busy||document.hidden||!onScreen)return;"
    "/* [tunneltop] a fixed view for the comparison page (the first touch, wheel or key goes back to the app's own view) */"
    "if(window.__mfView){const V=window.__mfView;camera.position.copy(V.e);camera.near=.05;camera.far=200;camera.fov=V.fov||40;camera.updateProjectionMatrix();camera.lookAt(V.t);camera.updateMatrixWorld(true);"
    "R3.rvTick();TUNU.uInvW.value.copy(world.matrixWorld).invert();if(!reduce.matches)anim.forEach(f=>f(t));fade.forEach(f=>f());(bloom.enabled?composer.render():renderer.render(scene,camera));return}")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [tunneltop] a debug handle for the comparison page */
  window.__MFC=()=>({THREE,camera,controls,world,cvs,rv:()=>RV,home:()=>{window.__mfView=null;camera.fov=28;camera.updateProjectionMatrix();zoomTo=null;rotLeft=0;fit(true)}});window.__R3=R3;""")
# views in the town's own frame: t the point looked at (cells), ty its height, az the bearing of the eye (deg, 0 = from +z), el its height angle, d its distance
SHOT = lambda t, az, ty, d, el: {'t': t, 'ty': ty, 'az': az, 'el': el, 'd': d, 'fov': 40}
VW = lambda c, az: {'near': SHOT([c[0] + .5, c[1] + .5], az, .6, 3, 25), 'wide': SHOT([c[0] + .5, c[1] + .5], az + 30, .9, 7, 35)}
CFG = {'title': 'トンネルの上（「トンネルの所が滑らかになっていない」）',
       'cards': [[0, '現在', '山あいの道路トンネルの丘は四角い段のまま。山の斜面とつながらず、平らな台が坑門の上に残る', ''],
                 [1, '斜面が坑門の天端へ', '丘を山の斜面に入れ、土が坑門の天端（笠石の後ろ）まで下りて、そこから自然な斜面で山へ続く', '面壁型坑門と背面の自然のり面（一般的な山岳道路トンネル）'],
                 [2, '坑口をなだらかなくぼみに', '1 と同じで、坑門のまわりを倍の幅でゆるく下ろし、坑門が斜面のくぼみに収まる', '新しい道路トンネルの坑口（坑口付近を広く緩くした植生のり面）'],
                 [3, '尾根の鼻を抜ける', '坑門の天端から山がまるく立ち上がる（土かぶりの厚い尾根の先端に坑門）。両脇は斜面へ下がる', '尾根の先端に口をあける峠の旧道トンネル'],
                 [4, '田んぼ案 v4 のまま', '「山のすそ」1 ＋「田んぼ」1（このページの 1〜3 の土台）。244 の画像はこれ', '']],
       'towns': [{'n': '田峡', 'b': '2001-09-30', 'o': {}, 'label': '田峡村（244 の場面）', 'views': VW([5, 1], 0)},
                 {'n': '米岳', 'b': '2001-09-30', 'o': {}, 'label': '米村', 'views': VW([5, 1], 0)},
                 {'n': '稜奈', 'b': '2005-09-23', 'o': {}, 'label': '稜奈の里', 'views': VW([5, 1], 0)},
                 {'n': '星岳', 'b': '2012-12-11', 'o': {}, 'label': '星岳（北のトンネル）', 'views': VW([5, 1], 0)},
                 {'n': '星岳', 'b': '2012-12-11', 'o': {}, 'label': '星岳（西のトンネル）', 'views': VW([0, 7], 90)},
                 {'n': '峰子', 'b': '1985-11-03', 'o': {'ter': '山あい', 'lm': 'station'}, 'label': '峰子（駅・線路のトンネル）', 'views': VW([5, 1], 0)}],
       'cams': [['near', '近く'], ['wide', '広く'], ['all', '全体']]}
TITLE, DESC = CFG['title'], ('A private test page for a small 3D town toy comparing ways to let a mountain slope run smoothly over a road tunnel portal '
                             'instead of leaving a square flat-topped block above it. Cards switch the variant; buttons pick the town, autumn or winter, and a close, wide or whole view. Also called トンネルの上.')
PN = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__MFCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + PN + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + TITLE + "</title>\n<meta name=\"claude:search\" content=\"" + DESC + "\">")
open(D + 'tunneltop.html', 'w', encoding='utf-8').write(t)
print('ok', len(t))
