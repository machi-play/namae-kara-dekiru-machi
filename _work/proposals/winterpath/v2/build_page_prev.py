# builds the private test page winterpath.html from a frozen copy of the app (index_orig.html) + fix_winterpath.py --part lg, switched at build time by window.__WPV
# (0 = the app as it is, 1 = the fix) + the comparison pages' camera hooks + panel. The app itself is never touched.
import hashlib, json, sys
D = '/home/user/proposals/winterpath/'
sys.path.insert(0, D)
import fix_winterpath as F
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
t = ORIG
def rep(a, b, cnt=1):
    global t
    assert t.count(a) == cnt, (a[:90], t.count(a)); t = t.replace(a, b)
for a, b in F.EDITS['lg']:
    rep(a, b)
rep("FP=(u0,u1,v0,v1,c)=>{if(!winter){", "FP=(u0,u1,v0,v1,c)=>{if(!winter||!window.__WPV){")
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__lgLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [winterpath] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N});window.__R3=R3;""")
rep("faceOf(o.ref.gi,o.ref.gj,false,S)),S);",
    "faceOf(o.ref.gi,o.ref.gj,false,S)),S);(window.__lgFoc=window.__lgFoc||[]).push({k:o.ref.lm,x:WX(o.ref.gi-1)+S/2,y:topY(c),z:WX(o.ref.gj-1)+S/2,face:faceOf(o.ref.gi,o.ref.gj,false,S).r,S});")
CFG = {
  'title': '冬の名所の小道（ハートの広場と同じ雪の扱い）',
  'fixes': '冬だけの違い。名所の入口から歩道までの石の小道・参道（病院の車回しの間の歩道も）を、ハートの広場の小道と同じに：湿った敷石（その小道の石の色）、真ん中を掃いて両わきに雪、踏まれた雪の跡。ほかの季節は今のまま。',
  'def': 1,
  'cards': [[0, '現在', '冬は小道が雪で真っ白になり、どこが道か分からない', ''],
            [1, '掃いた小道', 'ハートの広場の入口の小道と同じ：濡れた敷石、中央を掃き、両わきに雪の土手', 'ハートの広場の冬の小道（12/10 ユーザー決定）。雪国の神社の参道・公園の園路の雪かき']],
  # [name, birthday, label, landmark]
  'towns': [['城', '2000-05-01', 'お城', 'castle'], ['勝', '2000-05-01', 'スタジアム', 'stadium'], ['禅', '2000-05-01', 'お寺', 'temple'], ['医', '2000-05-01', '病院', 'hospital'],
            ['時男', '2000-05-01', '時計台', 'clock'], ['光浜', '2000-05-01', '灯台', 'light'], ['愛子', '2000-05-01', 'ハートの広場（見本）', 'heart']],
  'cams': [['path', '小道'], ['low', '小道（低く）'], ['all', '全体']],
  'camDef': {'path': {'t': [0, 0, 1.3], 'az': .5, 'el': .7, 'd': 2.8}, 'low': {'t': [0, 0, 1.4], 'az': .25, 'el': .3, 'd': 1.6}, 'front': {'t': [0, 0, 1.3], 'az': .5, 'el': .7, 'd': 2.8}},
}
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__ZOCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy comparing how the stone footpaths from landmarks to the street look in winter: today they go flat white under the snow; the proposal draws them as damp flagstones swept down the middle with snow banked along both sides, like the heart plaza's way in. Also called 冬の参道.\">")
open(D + 'winterpath.html', 'w', encoding='utf-8').write(t)
print('ok', len(t))
