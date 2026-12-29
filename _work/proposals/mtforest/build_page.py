# builds the private test page (mtforest.html) from the frozen copy of the app the curved-foot proposals are made on (../mtfoot/index_orig.html)
# + fix_mtfoot.py variant 1 + fix_paddy.py variant 1 + later_detail's part 'trees' (going into the app with merge 7) + fix_mtforest.py + page hooks + panel.
# The app itself is never touched.
#   #v0 the app unchanged (with the trees part), #v1 #v2 mtfoot 1 + paddy 1 + fix_mtforest variants 1, 2, #v3 mtfoot 1 + paddy 1 without it (the 255 view)
import hashlib, json, os, subprocess, sys, tempfile
D = '/home/user/proposals/mtforest/'
M_D = '/home/user/proposals/mtfoot/'
sys.path.insert(0, M_D)
sys.path.insert(0, D)
import fix_mtfoot as M
import fix_paddy as Pd
import fix_mtforest as F
ORIG = open(M_D + 'index_orig.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
t = ORIG
def rep(a, b, cnt=1):
    global t
    assert t.count(a) == cnt, (a[:90], t.count(a)); t = t.replace(a, b)
n0 = t.count('\n')
for a, b in M.PAIRS('[null,%s][Math.min(1,window.__DEV|0)]' % M.mvjs(1)):
    rep(a, b)
for a, b in Pd.edits(None, page=True, pv='[0,1,1,1][window.__DEV|0]'):
    rep(a, b)
# later_detail's part 'trees' (every card): run its own script on the page so far
with tempfile.TemporaryDirectory() as td:
    open(td + '/a.html', 'w', encoding='utf-8').write(t)
    subprocess.run([sys.executable, '/home/user/proposals/later_detail/fix_later.py', '--variant', '1', '--part', 'trees', '--src', td + '/a.html', '-o', td + '/b.html'], check=True, stdout=subprocess.DEVNULL)
    t = open(td + '/b.html', encoding='utf-8').read()
n0 = t.count('\n')  # the trees part adds lines of its own
for a, b in F.edits(t, None, page=True):
    rep(a, b)
assert t.count('\n') == n0
NV = 4
rep('<script type="importmap">', '<script>window.__DEV=Math.min(%d,+((location.hash.match(/^#v(\\d)$/)||[])[1]||0))</script>\n<script type="importmap">' % (NV - 1))
rep("function frame(t){requestAnimationFrame(frame);if(!world||R3.busy||document.hidden||!onScreen)return;",
    "function frame(t){requestAnimationFrame(frame);if(!world||R3.busy||document.hidden||!onScreen)return;"
    "/* [mtforest] a fixed view for the comparison page (the first touch, wheel or key goes back to the app's own view) */"
    "if(window.__mfView){const V=window.__mfView;camera.position.copy(V.e);camera.near=.05;camera.far=200;camera.fov=V.fov||40;camera.updateProjectionMatrix();camera.lookAt(V.t);camera.updateMatrixWorld(true);"
    "R3.rvTick();TUNU.uInvW.value.copy(world.matrixWorld).invert();if(!reduce.matches)anim.forEach(f=>f(t));fade.forEach(f=>f());(bloom.enabled?composer.render():renderer.render(scene,camera));return}")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [mtforest] a debug handle for the comparison page */
  window.__MFC=()=>({THREE,camera,controls,world,cvs,rv:()=>RV,home:()=>{window.__mfView=null;camera.fov=28;camera.updateProjectionMatrix();zoomTo=null;rotLeft=0;fit(true)}});window.__R3=R3;""")
# views in the town's own frame: t the point looked at (cells), ty its height, az the bearing of the eye (deg, 0 = from +z), el its height angle, d its distance
SHOT = lambda t, az, ty, d, el: {'t': t, 'ty': ty, 'az': az, 'el': el, 'd': d, 'fov': 40}
TOWNS = json.load(open(D + 'src/towns.json', encoding='utf-8'))
CFG = {'title': '山の木（「山の木どうしがかぶらないように」）',
       'cards': [[0, '現在', 'アプリのまま。山の森は 1 マスに 8 本をばらばらに置くだけで、木どうしが重なり、2〜4 本が 1 つのかたまりになる', ''],
                 [1, '間をあけて置く', '木の枝の広がりどうしが重ならないよう、重なる木は近くの空いた所へ動かす。場所がなければその木は省く', '天然林の樹冠の配置（樹冠どうしが接して隙間を分け合う）'],
                 [2, '混んだ所は小さな木に', '1 と同じで、動かせない木は 4/5 の大きさまで縮めて入れる（省く木が減り、森の密度を保つ）', '林の中の被圧木（混んだ所の背の低い木）'],
                 [3, 'すそ・田んぼ案のまま', '「山のすそ」1 ＋「田んぼ」1（このページの 1〜2 の土台）。255 の画像はこれ', '']],
       'seas': ['秋', '夏', '冬'],
       'towns': [{**tw, 'views': {'near': SHOT(tw['t'], tw['az'], tw['ty'], 3.2, 48), 'wide': SHOT(tw['t'], tw['az'], tw['ty'], 6.5, 40)}} for tw in TOWNS],
       'cams': [['near', '近く'], ['wide', '広く'], ['all', '全体']]}
TITLE, DESC = CFG['title'], ('A private test page for a small 3D town toy comparing ways to keep the trees of the mountain forest from standing inside each other. '
                             'Cards switch the variant; buttons pick the town, the season and a close, wide or whole view. Also called 山の木.')
PN = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__MFCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + PN + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + TITLE + "</title>\n<meta name=\"claude:search\" content=\"" + DESC + "\">")
open(D + 'mtforest.html', 'w', encoding='utf-8').write(t)
print('ok', len(t))
