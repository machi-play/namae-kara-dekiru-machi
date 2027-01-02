# builds the private test page zoosign.html from a frozen copy of the app before merge 7 (index_orig.html, md5 08ca93c7) + zoo2 --variant 2 + zoogate2 --gate 2
# (= base.html, what merge 7 makes) + this proposal (fix_zoosign.py --param) + zoogate2's page hooks + panel. The app itself is never touched.
#   #v0 = base as it is; #v1..#v4 = this proposal's variants
import hashlib, json, subprocess, sys
D = '/home/user/proposals/zoosign/'
sys.path.insert(0, D)
import fix_zoosign as Z
subprocess.run(['python3', '/home/user/proposals/zoo2/fix_zoo.py', '--variant', '2', D + 'index_orig.html', D + 'work/z2.html'], check=True)
subprocess.run(['python3', '/home/user/proposals/zoogate2/fix_zoogate2.py', '--gate', '2', '--src', D + 'work/z2.html', '-o', D + 'base.html'], check=True)
print('source md5', hashlib.md5(open(D + 'index_orig.html', 'rb').read()).hexdigest())
t = open(D + 'base.html', encoding='utf-8').read()
def rep(a, b, cnt=1):
    global t
    assert t.count(a) == cnt, (a[:90], t.count(a)); t = t.replace(a, b)
for a, b in Z.edits(0, param=True):
    rep(a, b)
# page hooks (as zoogate2's): camera presets, a debug handle, the zoo's spot and its footpath for the camera
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__lgLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [zoosign] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N});window.__R3=R3;""")
rep("faceOf(o.ref.gi,o.ref.gj,false,S)),S);",
    "faceOf(o.ref.gi,o.ref.gj,false,S)),S);(window.__lgFoc=window.__lgFoc||[]).push({k:o.ref.lm,x:WX(o.ref.gi-1)+S/2,y:topY(c),z:WX(o.ref.gj-1)+S/2,face:faceOf(o.ref.gi,o.ref.gj,false,S).r,S});")
rep("mid:1})})}", "mid:1})})}window.__zpPath=ZPATH.map(z=>[WX(z.c.i)+.5,topY(z.c),WX(z.c.j)+.5]);")
PI = 3.14159
CFG = {
  'title': '動物園の門：看板と肉球マークの付け方',
  'fixes': '0は今の形（動物園の直し＋門のアーチは玉の上の金の座金で受ける形）。1〜4は看板「どうぶつえん」と肉球マークの付け方だけが違う。アーチ・金の座金・赤い玉はそのまま。',
  'def': 1,
  'cards': [[0, '現在', '平らな看板がアーチに真横に刺さり、アーチの上側は看板の中に消える。肉球マークは頂上に半分埋まる', ''],
            [1, '吊り看板', '一回り小さい看板をアーチの下に金の吊り棒2本で下げる。アーチは看板の上を離れて通る。肉球マークは頂上の金の留め金から短い柱で立てる', '牧場・公園の門の吊り看板（上の梁から金具で下げる名板）'],
            [2, '両面パネル', '薄い看板2枚をアーチの前と後ろに、金の留め金と短い腕で1.5cm離して取り付ける。アーチは2枚の間を通る。肉球マークは1と同じ', '商店街アーチの名板（鉄骨の骨組みの両面に金具で留めたパネル）'],
            [3, '帯看板', 'アーチの曲がりに沿う帯状の看板をアーチの下側に付け、文字もカーブに沿って並べる。肉球マークは頂上に溶接した短い柱の上', '動物園・遊園地の入口の弧形の名板（アーチに沿って文字が並ぶ門）'],
            [4, '冠看板', '看板をアーチの上に金の柱2本で立てる。肉球マークは看板の上に載せる', '遊園地・公園の門の頂部に立てた名板']],
  'towns': [['獅香', '1997-06-07', '海辺'], ['馬夏', '2015-04-23', '山あい'], ['鹿雪', '2005-04-09', '川沿い・冬'], ['心桜', '2014-06-12', '道なし（丘）']],
  'cams': [['front', '門の正面'], ['q34', '斜め前'], ['back', '後ろ（中から）'], ['all', '全体']],
  'camDef': {'front': {'t': [0, .62, 1.42], 'az': 0, 'el': .1, 'd': 1.3}, 'q34': {'t': [0, .66, 1.42], 'az': .75, 'el': .22, 'd': 1.1},
             'back': {'t': [0, .62, 1.42], 'az': PI, 'el': .15, 'd': 1.4},
             'path': {'t': [0, 0, 0], 'az': .3, 'el': 1.1, 'd': 8}},
}
P = open(D + 'src/panel.js', encoding='utf-8').read()
P = P.replace("const ST={v:CFG.def,town:0,scene:'町',cam:'gate'};", "const ST={v:CFG.def,town:0,scene:'町',cam:'front'};")
assert "cam:'front'" in P
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__ZOCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy comparing four ways to mount the zoo gate's name board and paw badge on its green arch: a board hung below the arch, panels clamped to both faces, a curved band following the arch, and a board standing on top. Also called 動物園の看板.\">")
open(D + 'zoosign.html', 'w', encoding='utf-8').write(t)
print('ok', len(t))
