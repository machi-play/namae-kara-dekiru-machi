# builds the private test page camera2.html from a frozen copy of the app (index_orig.html) + the proposal (fix_camera.py, every variant in one file,
# chosen at load by window.__CAV from the hash) + page hooks + panel. The app itself is never touched.
#   #v0 = the app unchanged; #v1..#v4 the chosen zoom (1/3) with the fixes for 7 and 6, and four ways of keeping the eye out of things (2 = the proposal)
import hashlib, json, sys
D = '/home/user/proposals/camera2/'
sys.path.insert(0, D)
import fix_camera as F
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
rep('<script type="importmap">', '<script>window.__CAV=Math.min(%d,+((location.hash.match(/^#v(\\d)$/)||[])[1]||0))</script>\n<script type="importmap">' % (NV - 1))
# page hooks: a debug handle for the panel and the test scripts
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [camera2] a debug handle for the comparison page */
  window.__CAM=()=>({THREE,camera,controls,world,N,fitD,edgeD,COL,cvs,scene,under,tris,floorAt,rv:()=>RV,home:()=>{zoomTo=null;zf=null;rotLeft=0;fit(true)},rendered:window.__caEye});window.__R3=R3;""")
# the eye as drawn (after it is kept out of the buildings), for the checks
rep("(bloom.enabled?composer.render():renderer.render(scene,camera));camera.position.copy(keep);syncUI()}",
    "window.__caEye=camera.position.clone();window.__caKeep=keep.clone();window.__caNear=camera.near;if(!window.__noRender)(bloom.enabled?composer.render():renderer.render(scene,camera));camera.position.copy(keep);syncUI()}")
CFG = {
  'title': 'カメラ：寄り1/3＋かくかくしない視点',
  # [variant, name, description, reference]
  'cards': [[0, '現在', 'いちばん近い距離は島全体の26%。建物の箱に入ると、目線が15%ずつ後ろへ跳んで外へ出る', ''],
            [1, '寄り1/3＋今のよけ方', '8.7%まで寄れる。建物は15%ずつ跳んでよけ、屋根・木・山は持ち上げてよける（かくかくする）', '比べるための今のしくみ'],
            [2, '寄り1/3＋なめらかによける', '建物・木・山の上に、段のないなだらかな「床」をしき、目線はその上を坂をのぼるように動く（おすすめ）', 'Google Earth：山や建物の上をなめらかに越えるカメラ'],
            [3, '寄り1/3＋よけない', '目線は建物・木・山に入ってしまう。中では壁が消え、近くの面が切れて見える', 'ゲームの自由カメラ（壁抜け）'],
            [4, '寄り1/3＋近くは透ける', 'よけないが、目線のすぐ近く（0.55より近く）の物は細かい網目で透けていく', 'スーパーマリオ オデッセイ：カメラに近い物が網目で透ける']],
  'fixes': '1〜4 共通：いちばん近い距離は今の1/3。ホイール・ピンチ・ダブルクリック（ダブルタップ）は指した所へ寄る（＋−ボタンとキーはまん中へ）。ダブルタップは半分ずつ寄るだけで、全体に戻ることはない。',
  # [name, birthday, label]
  'towns': [['翔太', '2001-07-14', '翔太（丘の上）'], ['広海', '1995-08-03', '広海（海辺）'], ['山未', '2003-01-27', '山未（山あい）']],
  'cams': [['all', '全体'], ['sign', '駅名標（いちばん近く）'], ['tall', '高い建物に入る位置（低い目線）']],
}
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__CACFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares ways of keeping the camera out of buildings, trees and hills at a closer zoom: today's stepwise jump-back, a smooth floor the eye glides over, no keep-out at all, and dissolving what comes near the eye. Also tests zooming toward the pointer and the double tap. Also called カメラのかくかく.\">")
open(D + 'camera2.html', 'w', encoding='utf-8').write(t)
print('ok', len(t))
