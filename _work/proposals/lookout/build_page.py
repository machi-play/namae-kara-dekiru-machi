# builds the private test pages from a frozen copy of the app (index_orig.html) + the proposal (fix_lookout.py, every design in one file, chosen by window.__LKOPT) + page hooks + panel.
#   lookout.html  #v1..#v3 (the designs; the fallback for a name with no hill is a button)     lookout_v0.html  #v0 the app unchanged (same panel)
# The designs are built on the chain the lookout is applied after: fix_zou.py -> fix_kanji.py -> fix_stairpath.py (the footpath meets its flights squarely) -> fix_lookout.py.
# The app itself is never touched.
import hashlib, json, subprocess, sys
D = '/home/user/proposals/lookout/'
W = D + 'work/sp/'
sys.path.insert(0, D)
import fix_lookout as F
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
src = D + 'index_orig.html'
for k, (scr, out) in enumerate([('/home/user/proposals/kanji_zou/fix_zou.py', 'pg_z.html'), ('/home/user/proposals/kanji_audit/fix_kanji.py', 'pg_kj.html'),
                                 ('/home/user/proposals/stairpath/fix_stairpath.py', 'pg_kjs.html')]):
    subprocess.run([sys.executable, scr, '--src', src, '-o', W + out], check=True, stdout=subprocess.DEVNULL)
    src = W + out
CHAIN = open(src, encoding='utf-8').read()
P = open(D + 'src/panel.js', encoding='utf-8').read()
FOC = json.load(open(D + 'work/foc.json', encoding='utf-8')) if len(sys.argv) < 2 else {}

CFG = {
  'title': '展望台・見晴らし公園（丘のいちばん上に立つ、ただ一つの高い所のランドマーク）',
  'def': 1, 'main': 'index.html', 'base0': 'v0.html',
  # [variant, name, description, reference]
  'cards': [[0, '現在', '今のアプリ。丘の上の段はただの芝生（同じ町・同じ季節）', ''],
            [1, '木の展望デッキと東屋', '見晴らし側に柱で持ち上げた木のデッキ（三方に手すり、前に2段の階段）。デッキにベンチ2つと有料望遠鏡、奥に四角い屋根の東屋（冬は雪が斜面だけに薄く積もり、軒・隅棟・宝珠が見える）', '卯辰山公園 見晴らし台（金沢）など、丘の公園の木製展望デッキ'],
            [2, '見晴らし広場', '石の手すり壁に鉄柵、壁ぎわのベンチ、まん中に方位盤。バラの花壇と藤棚、角に桜ともみじ', '港の見える丘公園 展望台（横浜）'],
            [3, '八角形の展望塔', '木のルーバーを縦に並べた2階建ての八角形の塔、2階に手すり付きの回廊。入口は門の側、ベンチと望遠鏡は見晴らし側', '日本平夢テラス（静岡）']],
  # [name, birthday, label, give it the lookout, focus for #v0]
  'towns': [['炎太', '2000-04-15', '炎太台（丘・4段）', 1], ['見月', '1980-12-01', '見月町（丘・4段）', 1], ['望朗', '1976-02-01', '望朗が丘（丘・4段）', 1],
            ['見穂', '2014-04-06', '見野（川沿い・丘のない町）', 0]],
  'cams': [['near', '近景'], ['view', '見晴らし側'], ['route', '道から階段'], ['all', '全体']],
  'camDef': {'near': {'t': [0, .15, 0], 'az': .55, 'el': .6, 'd': 3.8}, 'view': {'t': [0, .15, 0], 'az': 0, 'el': .35, 'd': 2.6}, 'route': {'t': [0, 0, 0], 'az': 1.1, 'el': .5, 'd': 3.6}},
  'note': '',
}
for t in CFG['towns']:
    t.append(FOC.get(t[0]))
CFG['note'] = open(D + 'src/note.html', encoding='utf-8').read().strip()


def page(base):
    t = ORIG if base else CHAIN
    def rep(a, b):
        nonlocal t
        assert t.count(a) == 1, (a[:90], t.count(a)); t = t.replace(a, b)
    if not base:
        for a, b in F.edits(1, page=True):
            rep(a, b)
        t = F.rows(t)
    rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__lgLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
    rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
        """  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [lookout] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N});window.__R3=R3;""")
    rep("faceOf(o.ref.gi,o.ref.gj,false,S)),S);lgDraw(o.ref);",
        "faceOf(o.ref.gi,o.ref.gj,false,S)),S);lgDraw(o.ref);(window.__lgFoc=window.__lgFoc||[]).push({k:o.ref.lm,x:WX(o.ref.gi-1)+S/2,y:topY(c),z:WX(o.ref.gj-1)+S/2,face:faceOf(o.ref.gi,o.ref.gj,false,S).r,lv:o.ref.lv,path:o.ref.lp&&o.ref.lp.map(([i,j])=>[WX(i)+.5,topY(C[i][j]),WX(j)+.5])});")
    cfg = dict(CFG, base=base)
    rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__LKCFG=" + json.dumps(cfg, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
    rep("<title>名前からできるまち</title>", "<title>展望台・見晴らし公園（比較）</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy comparing designs for a new hilltop landmark, a lookout park (展望台・見晴らし公園) on the highest terrace, reached from the street by a stone footpath and flights of steps.\">")
    return t


open(D + 'lookout.html', 'w', encoding='utf-8').write(page(False))
open(D + 'lookout_v0.html', 'w', encoding='utf-8').write(page(True))
print('ok')
