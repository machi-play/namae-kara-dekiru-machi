# builds the private test page page/index.html from a copy of the app (index_orig.html by default, or --src) + the decided plots v5 (fix_plots.py --variant 5:
# 区画は芝だけ) + fix_flowerslope.py (cards 0 / 2 / 1 in one file, chosen by window.__FSV) + page hooks + panel. The app itself is never touched.
import argparse, hashlib, json, os, sys
D = os.path.dirname(os.path.abspath(__file__)) + '/'
sys.path.insert(0, D)
import fix_flowerslope as F
sys.path.insert(0, '/home/user/proposals/plots')
import fix_plots as PL
ap = argparse.ArgumentParser(); ap.add_argument('--src', default=D + 'index_orig.html'); ap.add_argument('-o', default=D + 'page/index.html'); ap.add_argument('--towns'); a = ap.parse_args()
if os.path.realpath(a.o) == os.path.realpath(F.MAIN):
    sys.exit('refusing to write the main app')
t = open(a.src, encoding='utf-8').read()
print('source md5', hashlib.md5(t.encode('utf-8')).hexdigest())
def rep(x, y):
    global t
    assert t.count(x) == 1, (x[:90], t.count(x)); t = t.replace(x, y)
t = PL.apply_new(t, PL.new_edits('5'))  # the decided state: 区画は芝だけ, flowers only in the field
t = F.apply(t, F.edits(0, True))
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__lgLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [flowerslope] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N});window.__R3=R3;""")
CFG = {
  'title': '花畑は平らな所に（山の斜面・丘に置かない）',
  'def': 2,
  'cards': [[0, '現在（main ＋ 区画 v5）', '区画は芝だけ（決定済みの区画 v5）。花畑が山の斜面の段々（5〜7段）にまたがることがある。丘の上の町では丘の段にものる', ''],
            [2, '大きさそのまま、平らな芝生へ', '花畑は平らな所か段差1つまで。山の斜面・段々には置かず、丘の上の町では下の平地を先に。その場で入らなければ、同じ形のまま近くの平らな芝生へ移す（小さくしない）。区画 v5 の上なので花畑の外に花はない', '国営ひたち海浜公園 みはらしの丘のネモフィラ（なだらかな丘ひとつ。段々畑ではない）'],
            [1, '平らな所か段差1つまで', '2と同じきまり（区画 v5 の上）。ただし花の区画の中から選び直すので、場所によっては花畑が少し小さくなる', '国営ひたち海浜公園 みはらしの丘のネモフィラ（なだらかな丘ひとつ。段々畑ではない）']],
  'towns': [],
  'cams': [['usual', 'いつもの距離'], ['close', 'アップ'], ['far', '全体']],
  'camDef': {'close': {'az': .78, 'el': .9, 'd': 4.2}, 'usual': {'az': .78, 'el': .75, 'd': 9.5}},
}
CFG['towns'] = json.loads(a.towns) if a.towns else json.load(open(D + 'src/towns.json', encoding='utf-8'))
P = open(D + 'src/panel.js', encoding='utf-8').read().replace("cam:'close'", "cam:'usual'")
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__FSCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares where the one big flower field goes: on the mountain's stepped terraces now, or on flat ground (one level step at most), moved whole to the nearest flat lawn or chosen again from the flower plots.\">")
open(a.o, 'w', encoding='utf-8').write(t)
print('ok', a.o, len(t))
