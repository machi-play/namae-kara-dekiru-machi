# builds the private test page skyfixed.html from a frozen copy of the app (index_orig.html, or --src) + the proposal (fix_skyfixed.py, every variant
# in one file, chosen by #v0..#v3 through window.__SFV / window.__SFP) + page hooks + panel (+ the still gallery, when shots/gal.json exists).
# The app itself is never touched.
import argparse, hashlib, json, os, sys
D = '/home/user/proposals/skyfixed/'
sys.path.insert(0, D)
import fix_skyfixed as F
ap = argparse.ArgumentParser()
ap.add_argument('--src', default=D + 'index_orig.html')
ap.add_argument('-o', '--out', default=D + 'skyfixed.html')
ap.add_argument('--def', dest='dv', type=int, default=1)
ap.add_argument('--nogal', action='store_true')
a = ap.parse_args()
ORIG = open(a.src, encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
t = ORIG


def rep(x, y):
    global t
    assert t.count(x) == 1, (x[:90], t.count(x))
    t = t.replace(x, y)


for x, y in F.edits(None, params={k: f'window.__SFP.{k}' for k in ('R', 'CL', 'MEL', 'SEL')}):
    rep(x, y)
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
    """  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [skyfixed] camera presets for the comparison page: the first view, turned by az degrees round the island, lowered to a polar angle, zoomed by z (0 first view .. 1 closest) */
  R3.pose=(az,pol,z)=>{zoomTo=null;rotLeft=0;controls.autoRotate=false;fit(true);const o=camera.position.clone().sub(controls.target).applyAxisAngle(up,THREE.MathUtils.degToRad(az||0));
    if(pol){const sp=new THREE.Spherical().setFromVector3(o);sp.phi=THREE.MathUtils.degToRad(pol);o.setFromSpherical(sp)}if(z)o.setLength(o.length()*Math.pow(controls.minDistance/o.length(),z));camera.position.copy(controls.target).add(o);controls.update();syncUI()};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,N,fitD,sunSpr,moon,estar});window.__R3=R3;""")
P = {v: ({k: float(p[k]) for k in p} if p else None) for v, p in F.VARIANTS.items()}
CFG = {
    'title': '太陽と月の置き場所（拡大で近づく）',
    'def': a.dv,
    'cards': F.CARDS,
    'params': P,
    'towns': [['陽翔', '2000-05-01', '', '', '陽翔（春）'], ['一花', '2000-10-01', '', '', '一花（秋・一番星）'], ['三雪', '2000-01-01', '', '', '三雪（冬・雪・三日月）']],
    'cams': [['fit', '最初の視点'], ['low', '低く'], ['lowmid', '低く・中くらい拡大'], ['lownear', '低く・いちばん拡大'], ['r90', '90°回す'], ['r90low', '90°回して低く'], ['r90near', '90°回して低く・いちばん拡大']],
    'camDef': {'fit': {}, 'low': {'pol': 80}, 'lowmid': {'pol': 80, 'z': .5}, 'lownear': {'pol': 80, 'z': 1}, 'r90': {'az': 90}, 'r90low': {'az': 90, 'pol': 80}, 'r90near': {'az': 90, 'pol': 80, 'z': 1},
                # the gallery's views (no buttons): evening facing the setting sun, night facing the moon, lowered to 78°
                'e0': {'az': 110, 'pol': 78}, 'e5': {'az': 110, 'pol': 78, 'z': .5}, 'e1': {'az': 110, 'pol': 78, 'z': 1}, 'e90': {'az': 20, 'pol': 78},
                'n0': {'pol': 78}, 'n5': {'pol': 78, 'z': .5}, 'n1': {'pol': 78, 'z': 1}, 'n90': {'az': 90, 'pol': 78}},
}
PN = open(D + 'src/panel.js', encoding='utf-8').read()
GAL = ''
if not a.nogal and os.path.exists(D + 'shots/gal.json'):
    CFG['gal'] = json.load(open(D + 'shots/gal.json', encoding='utf-8'))
    GAL = open(D + 'src/gallery.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__SFCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + PN + "\n" + GAL + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy on a floating island that compares where the sun and the moon hang: infinitely far as now, or at fixed places a little outside the island like the lamps of a diorama, so zooming in brings them nearer. Also called 太陽と月の置き場所.\">")
open(a.out, 'w', encoding='utf-8').write(t)
print('ok', a.out, len(t))
