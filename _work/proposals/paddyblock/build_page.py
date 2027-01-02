# builds the private test page from the frozen app copy the pending paddy proposals apply to (mtfoot/index_orig.html) + mtfoot v1 + paddy v1 + fix_paddyblock + page hooks + panel.
# The app itself is never touched.   python3 build_page.py  -> paddyblock.html
#   #v0 = that app unchanged (現在), #p4 = paddy v4 (mtfoot 1 + paddy 1), #v1..#v3 = paddy v4 + fix_paddyblock variants 1..3
import hashlib, json, sys
D = '/home/user/proposals/paddyblock/'
MT = '/home/user/proposals/mtfoot/'
sys.path.insert(0, MT); sys.path.insert(0, D)
import fix_mtfoot as M
import fix_paddy as P
import fix_paddyblock as PB
ORIG = open(MT + 'index_orig.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
t = ORIG
def rep(a, b, cnt=1):
    global t
    assert t.count(a) == cnt, (a[:90], t.count(a)); t = t.replace(a, b)
# __DEV: 0 現在, 1..3 paddyblock variants (on paddy v4), 4 paddy v4
for a, b in M.PAIRS('[null,%s][window.__DEV|0]' % ','.join([M.mvjs(1)] * 4)):
    rep(a, b)
for a, b in P.edits(None, page=True, pv='[0,1,1,1,1][window.__DEV|0]'):
    rep(a, b)
for a, b in PB.edits(None, page=True, pv='[0,1,2,3,0][window.__DEV|0]'):
    rep(a, b)
rep('<script type="importmap">', '<script>window.__devOf=h=>h==="#p4"?4:Math.min(3,+((h.match(/^#v(\\d)$/)||[])[1]||0));window.__DEV=window.__devOf(location.hash)</script>\n<script type="importmap">')
rep("function frame(t){requestAnimationFrame(frame);if(!world||R3.busy||document.hidden||!onScreen)return;",
    "function frame(t){requestAnimationFrame(frame);if(!world||R3.busy||document.hidden||!onScreen)return;"
    "/* [paddyblock] a fixed view for the comparison page (the first touch, wheel or key goes back to the app's own view) */"
    "if(window.__mfView){const V=window.__mfView;camera.position.copy(V.e);camera.near=.05;camera.far=200;camera.fov=V.fov||40;camera.updateProjectionMatrix();camera.lookAt(V.t);camera.updateMatrixWorld(true);"
    "R3.rvTick();TUNU.uInvW.value.copy(world.matrixWorld).invert();if(!reduce.matches)anim.forEach(f=>f(t));fade.forEach(f=>f());(bloom.enabled?composer.render():renderer.render(scene,camera));return}")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [paddyblock] a debug handle for the comparison page */
  window.__MFC=()=>({THREE,camera,controls,world,cvs,rv:()=>RV,home:()=>{window.__mfView=null;camera.fov=28;camera.updateProjectionMatrix();zoomTo=null;rotLeft=0;fit(true)}});window.__R3=R3;""")
W = lambda: {'t': [7.8, 7.8], 'ty': .3, 'az': 40, 'el': 62, 'd': 25, 'fov': 40}
CFG = {'title': '田んぼをブロックに（「○×○のブロックになるように見たい」）',
       'cards': [[0, 'v0', '0 現在', '田んぼは 1 枚ずつ、木や草地をはさんで町じゅうに散らばる（山の上の段にも入る）', ''],
                 [4, 'p4', 'paddy v4', '山の田んぼを平地へ（mtfoot 1＋paddy 1）。平地の田んぼはまだ 1 枚ずつ散らばり、木で遮られる', ''],
                 [1, 'v1', '1 大きな長方形', '同じ枚数を、空いた平地に入るいちばん大きな長方形（2×2〜5×5）にまとめる。中の木はブロックのとなりの区画へ', '圃場整備された平野の大区画水田（庄内平野）'],
                 [2, 'v2', '2 3×3／2×3＋角の木', '3×3・2×3 のブロックを草の道 1 本で区切る。中の木はなくし、ブロックの角に 1 本、いちばん大きいブロックには杉 2 本の鎮守の杜', '田の角に立つ鎮守の杜や一本木（関東平野・北陸の農村の水田）'],
                 [3, 'v3', '3 2×2 の小区画', '2×2 のブロックを 3 区画ごとの格子にそろえ、あいだを草の農道にする。中の木はとなりの区画へ', '条里制の地割（奈良盆地の碁盤目の田）']],
       'towns': [{'n': '峠豊', 'b': '1990-04-12', 'o': {}, 'label': '峠豊（病院・トンネル・245 の町）', 'view': W()},
                 {'n': '田峡', 'b': '2001-09-30', 'o': {}, 'label': '田峡', 'view': W()},
                 {'n': '米岳', 'b': '2001-09-30', 'o': {}, 'label': '米岳', 'view': W()},
                 {'n': '米峰', 'b': '1990-04-12', 'o': {}, 'label': '米峰', 'view': W()}],
       'cams': [['shot', '真上から広く'], ['all', 'アプリの視点']]}
TITLE = CFG['title']
DESC = 'A private test page for a small 3D town toy comparing ways to group scattered rice paddies into rectangular blocks of fields, with trees kept outside the blocks. Also called 田んぼのブロック.'
PN = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__MFCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + PN + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + TITLE + "</title>\n<meta name=\"claude:search\" content=\"" + DESC + "\">")
open(D + 'paddyblock.html', 'w', encoding='utf-8').write(t)
print('ok', len(t))
