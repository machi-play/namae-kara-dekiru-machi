# builds the private test page rainbow.html from a frozen copy of the app (index_orig.html) + the proposal (fix_rainbow.py, every variant in one file,
# chosen at build time by window.__RBV) + page hooks + panel. The app itself is never touched.
import hashlib, json, sys
D = '/home/user/proposals/rainbow/'
sys.path.insert(0, D)
import fix_rainbow as F
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
t = ORIG
def rep(a, b, cnt=1):
    global t
    assert t.count(a) == cnt, (a[:90], t.count(a)); t = t.replace(a, b)
PAGE = [6, 7, 8]  # this page: the app as it is (0) and the rainbows fixed in the town
for a, b in F.edits(None, page=PAGE):
    rep(a, b)
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [rainbow] camera presets for the comparison page: the first view, turned by az degrees round the island and/or lowered to a polar angle */
  R3.pose=(az,pol)=>{zoomTo=null;rotLeft=0;controls.autoRotate=false;fit(true);const o=camera.position.clone().sub(controls.target).applyAxisAngle(up,THREE.MathUtils.degToRad(az||0));
    if(pol){const sp=new THREE.Spherical().setFromVector3(o);sp.phi=THREE.MathUtils.degToRad(pol);o.setFromSpherical(sp)}camera.position.copy(controls.target).add(o);controls.update();syncUI()};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N,composer});window.__R3=R3;""")
CFG = {
  'title': '島の虹（回しても動かない虹）',
  'def': 0,
  'cards': [c + [[f'th/v{c[0]}_{k}.jpg' for k in ('fit', 'r90', 'r180')]] for c in F.CARDS if c[0] in [0] + PAGE],
  # [n1, b1, n2, b2, label]
  'towns': [['七海', '2000-07-01', '', '', '七海（ひとり）'], ['陽翔', '2000-05-01', '七海', '2000-07-01', '陽翔＋七海（ふたり）'], ['虹', '2000-04-01', '', '', '虹（ひとり・山あい）'], ['虹川', '2000-04-01', '', '', '虹川（ひとり・川沿い）']],
  'cams': [['fit', '最初の視点'], ['r90', '90°回す'], ['r180', '反対側'], ['top', '上から'], ['low', '低く']],
  'camDef': {'fit': {}, 'r90': {'az': 90}, 'r180': {'az': 180}, 'top': {'pol': 30}, 'low': {'pol': 78}},
}
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__RBCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy on a floating island that compares rainbows that stay fixed in the town when it is turned: arching over the island, behind it in the sky, or a small bow over the water, against the current sky bow. Also called 島の虹.\">")
out = sys.argv[1] if len(sys.argv) > 1 else D + 'rainbow.html'
open(out, 'w', encoding='utf-8').write(t)
print('ok', out, len(t))
