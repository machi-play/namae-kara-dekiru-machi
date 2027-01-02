# builds the private test pages from a frozen copy of the app (index_orig.html) + the proposals + page hooks + panel. The app itself is never touched.
#   python3 build_page.py mtfoot   -> mtfoot.html  (item 234: 山のすそを草原まで曲線に)   #v0 = the app unchanged, #v1..#v3 fix_mtfoot.py variants
#   python3 build_page.py paddy    -> paddy.html   (item 77/238: 山の田んぼ)            #v0 = the app unchanged, #v1..#v3 fix_paddy.py variants, #v4 = paddy 1 + mtfoot 1
import hashlib, json, sys
D = '/home/user/proposals/mtfoot/'
sys.path.insert(0, D)
import fix_mtfoot as M
import fix_paddy as P
KIND = sys.argv[1] if len(sys.argv) > 1 else 'mtfoot'
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
t = ORIG
def rep(a, b, cnt=1):
    global t
    assert t.count(a) == cnt, (a[:90], t.count(a)); t = t.replace(a, b)
mv = {k: M.mvjs(k) for k in (1, 2, 3)}
if KIND == 'mtfoot':
    for a, b in M.edits(None, page=True):
        rep(a, b)
    NV = 4
else:
    for a, b in M.PAIRS('[null,null,null,null,%s][window.__DEV|0]' % mv[1]):
        rep(a, b)
    for a, b in P.edits(None, page=True, pv='[0,1,2,3,1][window.__DEV|0]'):
        rep(a, b)
    NV = 5
rep('<script type="importmap">', '<script>window.__DEV=Math.min(%d,+((location.hash.match(/^#v(\\d)$/)||[])[1]||0))</script>\n<script type="importmap">' % (NV - 1))
rep("function frame(t){requestAnimationFrame(frame);if(!world||R3.busy||document.hidden||!onScreen)return;",
    "function frame(t){requestAnimationFrame(frame);if(!world||R3.busy||document.hidden||!onScreen)return;"
    "/* [mtfoot] a fixed view for the comparison page (the first touch, wheel or key goes back to the app's own view) */"
    "if(window.__mfView){const V=window.__mfView;camera.position.copy(V.e);camera.near=.05;camera.far=200;camera.fov=V.fov||40;camera.updateProjectionMatrix();camera.lookAt(V.t);camera.updateMatrixWorld(true);"
    "R3.rvTick();TUNU.uInvW.value.copy(world.matrixWorld).invert();if(!reduce.matches)anim.forEach(f=>f(t));fade.forEach(f=>f());(bloom.enabled?composer.render():renderer.render(scene,camera));return}")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [mtfoot] a debug handle for the comparison page */
  window.__MFC=()=>({THREE,camera,controls,world,cvs,rv:()=>RV,home:()=>{window.__mfView=null;camera.fov=28;camera.updateProjectionMatrix();zoomTo=null;rotLeft=0;fit(true)}});window.__R3=R3;""")
SHOT = lambda t, az, ty=.6, d=6.5, el=30: {'t': t, 'ty': ty, 'az': az, 'el': el, 'd': d, 'fov': 40}
if KIND == 'mtfoot':
    CFG = {'title': '山のすそ（「草原まで曲線にして」）',
           'cards': [[0, '現在', '山の斜面は曲線だが、すその空き地（1〜2段）は四角い段のまま、茶色い崖で草原へ下りる', ''],
                     [1, 'すそを次の段まで', '山に接する空き地 1 列を斜面に入れ、草原の高さまで曲線で下ろす。家・道・線路・トンネルの段はそのまま', '富士山や岩木山の裾野（コニーデのすそ）'],
                     [2, '広くゆるやかなすそ', '空き地 2 列まで斜面に入れ、もっと長くゆるい曲線で草原へ', '八ヶ岳・浅間山の広い裾野'],
                     [3, 'いちばん下に低い土手', '1 と同じ曲線で、草原の手前に 10cm ほどの低い土手を残す', '田畑のきわの土手（法面）']],
           'towns': [{'n': '峰子', 'b': '1985-11-03', 'o': {'ter': '山あい', 'lm': 'station'}, 'label': '峰子（駅とトンネル・報告の場面）', 'view': SHOT([7.5, 2], 20)},
                     {'n': '神奈', 'b': '2000-05-01', 'o': {'lm': 'torii', 'season': '春'}, 'label': '神の里', 'view': SHOT([5, 4], 60)},
                     {'n': '李子', 'b': '2000-05-01', 'o': {}, 'label': '李の里', 'view': SHOT([5, 4], 60)},
                     {'n': '車太', 'b': '2000-05-01', 'o': {}, 'label': '車太町（大きい町）', 'view': SHOT([6, 5], 60, d=8)}],
           'cams': [['shot', '山のすそ'], ['all', '全体']]}
    TITLE, DESC = CFG['title'], 'A private test page for a small 3D town toy comparing ways to let a mountain\'s curved slope run on down to the surrounding grassland instead of stepping down in square terraces. Also called 山のすそ.'
else:
    V238 = SHOT([4.5, 4.5], 45, ty=.9, d=11, el=38)
    CFG = {'title': '山の田んぼ（「山が何なのかよく分からない」）',
           'cards': [[0, '現在', '田んぼ（fx 田んぼ）が山の上の段にも入り、四角い段のピラミッドになって山が見えない', ''],
                     [1, 'ふもとの段だけ田んぼ', '田んぼは 1〜2 段目まで。山（3 段目から上）はひと続きの斜面と森に戻す', '山すその平地に田、上は山林（里山）'],
                     [2, '等高線の棚田', '山のいちばん下の 2 段の田んぼは斜面に刻んだ細い平らな段（等高線ぞい）に。上は斜面に戻す', '星野村・大山千枚田などの棚田'],
                     [3, '田んぼを平地へ', '山の上の田んぼを同じ数だけ 1 段目の空き地へ移す（家・道・線路・花畑のとなりは使わない）', '盆地の平らな水田'],
                     [4, 'ふもとだけ＋曲線のすそ', '1 に「山のすそ」案 1 を重ねる：すその空き地も草原まで曲線で下りる', '里山のなだらかな裾']],
           'towns': [{'n': '峠豊', 'b': '1990-04-12', 'o': {}, 'label': '峠の里（238 と同じ形）', 'view': V238},
                     {'n': '田峡', 'b': '2001-09-30', 'o': {}, 'label': '田峡村', 'view': V238},
                     {'n': '米岳', 'b': '2001-09-30', 'o': {}, 'label': '米村', 'view': V238},
                     {'n': '米峰', 'b': '1990-04-12', 'o': {}, 'label': '米峰町', 'view': V238}],
           'cams': [['shot', '238 と同じ向き'], ['all', '全体']]}
    TITLE, DESC = CFG['title'], 'A private test page for a small 3D town toy comparing ways to keep rice paddies from turning a mountain into a stepped pyramid of square blocks: paddies only at the foot, contour terraces cut into the slope, or paddies moved to flat ground. Also called 山の田んぼ.'
PN = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__MFCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + PN + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + TITLE + "</title>\n<meta name=\"claude:search\" content=\"" + DESC + "\">")
open(D + KIND + '.html', 'w', encoding='utf-8').write(t)
print('ok', KIND, len(t))
