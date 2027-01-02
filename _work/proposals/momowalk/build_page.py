# builds the private test page momo_walk.html (published over the momo test page) from the frozen copy of main (index_orig.html, momo v12 plain merged)
# + fix_momowalk.py, both ways of choosing the walk's direction in one file (window.__MOMOV), + page hooks + panel (src/panel.js, the momo page's). Main is never touched.
#   #v0 = the app unchanged (the walk along the field's longer side), #v1 = fix_momowalk (the way whose ends lead somewhere)
import hashlib, json, sys
D = '/home/user/proposals/momowalk/'
sys.path.insert(0, D)
import fix_momowalk as W
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
t = ORIG
def rep(a, b, cnt=1):
    global t
    assert t.count(a) == cnt, (a[:90], t.count(a)); t = t.replace(a, b)
OLD = "ax=Math.max(...I)-Math.min(...I)>=Math.max(...J)-Math.min(...J),"
rep(OLD, "ax=window.__MOMOV===1?" + W.RULE + ":" + OLD[3:])
# card 1 also keeps trees and petals off steps (fix_momowalk's other edits, switched on for card 1 only)
for o, n in W.EDITS[2:]:
    rep(o, n.replace('onSteps(', 'window.__MOMOV===1&&onSteps(').replace('&&!window.__MOMOV===1&&onSteps(', '&&!(window.__MOMOV===1&&onSteps(').replace(',.11)){E(3)', ',.11))){E(3)'))
# the walks and field cells, recorded for the cameras
rep("      /* the walk: a gravel strip", "      (window.__mWk=window.__mWk||[]).push([x0,ty,z0,ax,pc,sl,sh]);\n      /* the walk: a gravel strip")
rep("    function fieldRows(x0,ty,z0,fk,sd,cc){", "    function fieldRows(x0,ty,z0,fk,sd,cc){(window.__mFld=window.__mFld||[]).push([x0,ty,z0]);")
# page hooks (as on the other comparison pages): camera presets, a debug handle
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__lgLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [momo] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,fade,N,composer});window.__R3=R3;""")
COL = ['#d8336b', '#f28bb3', '#fbf3f5']
assert t.count("momo:['#d8336b','#f28bb3','#fbf3f5']") == 1
CFG = {
  'title': '桃の花（花桃の里）',
  'def': 1,
  'cards': [[0, '現在（道は畑の長い辺の向き）', '花桃の里の道は畑の長い辺に沿う。正方形の畑ではいつも同じ向きで、海辺では砂浜と家の壁をつなぐことが多い', ''],
            [1, '道の向き（行き先のある向き）', '道の両端の先が、同じ高さの道路・広場・芝生（家・水・砂浜・島の端・段差でない）になる向きを選ぶ。両方とも同じなら今までどおり長い辺。木の並び・色・花びらはそのまま', '月川温泉郷の花桃の里: 並木の間の道は集落や道路から入って抜ける']],
  'col': {0: COL, 1: COL},
  'towns': [['桃子', '2000-03-03', '桃子（海辺）'], ['もも', '2011-04-10', 'もも（海辺）'], ['桃太', '1995-07-21', '桃太（川沿い）']],
  'scenes': [['momo', '桃のまち']],
  'cams': [['far', '遠景（全体）'], ['walk', '花桃の道'], ['close', '花のアップ']],
}
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__MMCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares which way the gravel walk runs through a field of flowering peach trees (花桃の里): along the field's longer side, or the way whose ends lead to a street or open lawn.\">")
open(D + 'momo_walk.html', 'w', encoding='utf-8').write(t)
print('ok', len(t))
