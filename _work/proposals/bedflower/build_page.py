# builds the private test page bedflower.html from the frozen copy of the app (index_orig.html) + fix_bedflower.py, page hooks and a panel.
# The bed builder (the bedT block) is kept twice, as it is and as fixed; window.__BFV picks one when the town is built. The app itself is never touched.
#   #v0 = the app unchanged, #v1 = the fix
import hashlib, json, sys
D = '/home/user/proposals/bedflower/'
sys.path.insert(0, D)
import fix_bedflower as F
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
t = ORIG
def rep(a, b, cnt=1):
    global t
    assert t.count(a) == cnt, (a[:90], t.count(a)); t = t.replace(a, b)
S0 = '  const bedT=(()=>{'; E0 = 'return f})();'
i0 = t.index(S0); i1 = t.index(E0, i0) + len(E0)
old = t[i0:i1]; new = old
for a, b in F.edits(1):
    assert new.count(a) == 1; new = new.replace(a, b)
both = (old.replace(S0, '  const bedT0=(()=>{', 1) + '\n' + new.replace(S0, '  const bedT1=(()=>{', 1) +
        "\n  const bedT=(...a)=>{const m=(window.__BFV?bedT1:bedT0)(...a);m.userData.bedT=1;return m};")
t = t[:i0] + both + t[i1:]
# page hooks (as on the other comparison pages): camera presets and a debug handle
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__lgLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [bedflower] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N});window.__R3=R3;""")
CFG = {
  'title': '噴水広場の木の花壇：花と葉',
  'def': 1,
  'cards': [[0, '現在', '花の真ん中や花びらから下の緑の葉がつき出る。冬はパンジーの葉が雪で白くおおわれる', ''],
            [1, '花は葉の上に', 'どの花も下の葉にそっとのって、葉が花びらをつき抜けない。ふちの花の葉は花のうしろ下にかくれる。冬はパンジーの葉が緑のまま、雪は土の上だけ', '手入れされた花壇（花が葉の上にひらく）・冬のパンジー花壇']],
  'towns': [['冬樹', '1985-12-03', '噴水広場', 'fountain', '', 0]],
  'cams': [['bed', '花壇（近く）'], ['edge', 'ふち'], ['all', '全体']],
}
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__LHCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares the fountain plaza's wooden raised flower beds: as they are (green leaf mounds poke through the flowers; in winter the pansy leaves are capped with snow) and fixed (every flower rests on its leaves; winter pansy leaves stay green).\">")
open(D + 'bedflower.html', 'w', encoding='utf-8').write(t)
print('ok', len(t))
