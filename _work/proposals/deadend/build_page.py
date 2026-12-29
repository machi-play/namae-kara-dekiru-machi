# builds the private test page deadend.html from a frozen copy of the app (index_orig.html) + the proposal (fix_deadend.py, every variant in one file,
# chosen at load by window.__DEV from the hash) + page hooks + panel. The app itself is never touched.
#   #v0 = the app unchanged, #v1 標識は柵の後ろのまん中, #v2 標識の板を柵に取り付け, #v3 標識の板を左の柱の上に
import hashlib, json, sys
D = '/home/user/proposals/deadend/'
sys.path.insert(0, D)
import fix_deadend as F
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
t = ORIG
def rep(a, b, cnt=1):
    global t
    assert t.count(a) == cnt, (a[:90], t.count(a)); t = t.replace(a, b)
for a, b in F.edits(None, page=True):
    rep(a, b)
NV = len(F.VARIANTS)
# the variant is known before the app's module runs
rep('<script type="importmap">', '<script>window.__DEV=Math.min(%d,+((location.hash.match(/^#v(\\d)$/)||[])[1]||0))</script>\n<script type="importmap">' % (NV - 1))
# page hooks: where each dead end is (for the cameras), a fixed close view, a debug handle
rep("/* dead end at sea, river bank or island edge: kerb, barrier and a sign */",
    "/* dead end at sea, river bank or island edge: kerb, barrier and a sign */(window.__DEL=window.__DEL||[]).push({w:world,fx,fz,ty,a,b,along});")
rep("function frame(t){requestAnimationFrame(frame);if(!world||R3.busy||document.hidden||!onScreen)return;",
    "function frame(t){requestAnimationFrame(frame);if(!world||R3.busy||document.hidden||!onScreen)return;"
    "/* [deadend] a fixed close view for the comparison page (the first touch, wheel or key goes back to the app's own view) */"
    "if(window.__deView){const V=window.__deView;camera.position.copy(V.e);camera.near=.004;camera.far=80;camera.fov=V.fov||40;camera.updateProjectionMatrix();camera.lookAt(V.t);camera.updateMatrixWorld(true);"
    "R3.rvTick();TUNU.uInvW.value.copy(world.matrixWorld).invert();if(!reduce.matches)anim.forEach(f=>f(t));fade.forEach(f=>f());(bloom.enabled?composer.render():renderer.render(scene,camera));return}")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [deadend] a debug handle for the comparison page */
  window.__DEC=()=>({THREE,camera,controls,world,cvs,rv:()=>RV,home:()=>{window.__deView=null;camera.fov=28;camera.updateProjectionMatrix();zoomTo=null;rotLeft=0;fit(true)}});window.__R3=R3;""")
CFG = {
  'title': '行き止まりの柵と標識（「重なっているよ」）',
  # [variant, name, description, reference]
  'cards': [[0, '現在', '標識の細い柱が右の柵の柱のすぐ前に立ち、柱が2本重なって見える。柵の柱の足は歩道のふちに1cm めり込み、端の縁石は歩道の上に6cm 重なって（同じ高さの面がちらつく）', ''],
            [1, '柵の後ろのまん中', '標識は柵のすぐ後ろのまん中（端の縁石と柵のあいだ）に立ち、板は柵の上に出る', '道路の終わりの車止めの後ろに立つ「車両進入禁止」標識'],
            [2, '柵に取り付け', '標識の板を柵のまん中の表に取り付ける。標識の柱はなし', '工事用バリケードの中央に付ける「通行止め」の板'],
            [3, '左の柱の上', '標識の板を、来る車から見て左（日本の標識の側）の柵の柱の上に載せる。柱は1本', '車止め柵の端の支柱に付ける標識（左側に設置）']],
  'fixes': '1〜3 共通の直し：端の縁石は左右の歩道のあいだにぴったり入り（歩道と同じ色・高さ、上の面は重ならない）、柵の柱と横木は歩道から1cm 離して車道に立てる（柱の足が歩道に入らない）。',
  # [name, birthday, label]
  'towns': [['翔太', '2001-07-14', '翔太（丘の上・切り通し）'], ['帆夏', '2000-05-01', '帆夏（海に出る道）'], ['小里', '2000-05-01', '小里（崖の前）']],
  'cams': [['near', '近く・低い目線'], ['foot', '右の柱の足もと'], ['front', '正面'], ['top', '上から'], ['all', '全体']],
}
if len(sys.argv) > 1:
    CFG['towns'] = json.loads(sys.argv[1])
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__DECFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares fixes for the red-and-white barrier at a road's dead end: the do-not-enter sign's thin post no longer doubles a barrier post (standing behind the bar in the middle, fixed on the bar, or riding on one post), and the posts' feet and the end kerb no longer overlap the pavements. Also called 行き止まりの柵.\">")
open(D + 'deadend.html', 'w', encoding='utf-8').write(t)
print('ok', len(t))
