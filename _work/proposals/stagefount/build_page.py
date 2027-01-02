# builds the private test page stagefount.html from index_orig.html (a copy of main at 16ee5235, md5 checked) + every variant of
# ../stagespot/fix_stagespot.py (window.__SSV) and ../fountainglow/fix_fountainglow.py (window.__FGV) in one page
# + camera hooks + the comparison panel (src/panel.js). The app itself is never touched.   #s0f0 .. #s3f2
import hashlib, json, os, re
D = os.path.dirname(os.path.abspath(__file__)) + '/'
P0 = '/home/user/proposals/'
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
md5 = hashlib.md5(ORIG.encode('utf-8')).hexdigest()
assert md5 == '16ee5235adb8b06cc3088eaae363dea1', md5
def load(p):  # the scripts' own anchor and replacement strings (everything above the argument parsing)
    src = open(p, encoding='utf-8').read(); ns = {}
    exec(src.split('\nap = argparse')[0], ns); return ns
SS = load(P0 + 'stagespot/fix_stagespot.py'); FG = load(P0 + 'fountainglow/fix_fountainglow.py')
t = ORIG
def rep(a, b):
    global t
    assert t.count(a) == 1, (a[:90], t.count(a)); t = t.replace(a, b)
# stage: each variant's own statement, chosen at build time
ret = lambda s: (s.count('const bm=') == 1 and s.replace('const bm=', 'return ')) or 1/0
rep(SS['A'], "const bm=(()=>{switch(window.__SSV|0){" + ''.join(f"case {k}:{{{ret(v)}}}" for k, v in SS['V'].items()) + "default:{" + ret(SS['A']) + "}}})();")
# fountain: each variant's own material fields; the anchor ends the material's options object and its constructor call
pre = "emissive:"; tail = "});"
def fields(s):
    assert s.startswith(pre), s
    return re.sub(r'\}(/\*.*?\*/)?\);$', '', s)
opts = {k: fields(v) for k, v in FG['V'].items()}; opts[0] = fields(FG['A'])
rep(FG['A'], "...[" + ','.join("{" + opts[k] + "}" for k in sorted(opts)) + "][window.__FGV|0]});")
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__lgLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [stagefount] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N});window.__R3=R3;""")
rep("function landmark(k,x,y,z,fo={r:0,d:0},S=2){const face=fo.r;", "function landmark(k,x,y,z,fo={r:0,d:0},S=2){const face=fo.r;(window.__lgFoc=window.__lgFoc||[]).push({k,x,y,z,face,S});")
CFG = {
  'title': 'ステージのスポットライトと噴水のきらめき（夜）',
  'def': [1, 1],
  # [variant, name, description, reference]
  'stage': [[0, '現在', '夜は5本の光の筋がこく、下までくっきり見える', ''],
            [1, '薄くする', '夜も昼と同じくらいの薄さにする', 'ふつうのライブ会場の照明（光は床に当たり、筋はかすかに見える）'],
            [2, '先に向かって消える', '少しだけ薄くして、ライトの近くは明るく、先に行くほど消えていく', 'うすいもやの中のコンサートの照明'],
            [3, '薄く＋消える', '昼と同じ薄さで、先に向かって消えていく', '1と2をあわせたもの']],
  'fount': [[0, '現在', '夕方と夜は、上の水が青白く光って目立つ', ''],
            [1, 'ひかえめ', '水の光りかたを3分の1にする。下から照らされたように、かすかに光る', '夜にライトアップされた公園の噴水'],
            [2, '光らない', '水は光らず、広場の明かりで見えるだけ', 'ライトアップのない夜の噴水']],
  'towns': json.load(open(P0 + 'crane/work/page_towns.json', encoding='utf-8')),
  'cams': [['stage', 'ステージ'], ['fount', '噴水'], ['all', 'まち']],
  # cameras in the landmark's frame: t = target (x right, y up, z toward the street), az from the street side, el, d; lm: the landmark
  'camDef': {'stage': {'lm': 'stage', 't': [0, .45, -.3], 'az': .15, 'el': .2, 'd': 2.4},
             'fount': {'lm': 'fountain', 't': [0, .55, 0], 'az': .3, 'el': .18, 'd': 1.9}},
}
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__SFCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares, at dusk and night, softer spotlight beams over the open-air stage and a softer or no glow on the fountain's jets. Also called 野外ステージ, 噴水.\">")
open(D + 'stagefount.html', 'w', encoding='utf-8').write(t)
print('ok', len(t), 'from main md5', md5)
