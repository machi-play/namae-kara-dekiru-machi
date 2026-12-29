# builds the private test page density.html from the frozen copy of the app (index_orig9.html) + fix_density.py (every variant in one file, switched by window.__DNV)
# + page hooks (camera presets, debug handle) + panel. The app itself is never touched.
import hashlib, json, sys
D = '/home/user/proposals/density/'
sys.path.insert(0, D)
import fix_density as F
sys.path.insert(0, '/home/user/proposals/instcull/')
import fix_instcull as IC  # main's fix for instanced models culled after the reveal (the parked cars, trees); applied first, as on main
ORIG = open(D + 'index_orig9.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
t = F.apply(IC.apply(ORIG), 0, page=True)
def rep(a, b):
    global t
    assert t.count(a) == 1, (a[:90], t.count(a)); t = t.replace(a, b)
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__lgLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [density] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N});window.__R3=R3;""")
CFG = {
  'title': 'まちの密度（空き地を減らす案）',
  'def': 8,
  'cards': [[0, '現在', '通りに面した区画の86%に家。奥の区画は木が1本か、芝生のまま', ''],
            [1, '家を増やす', '表通りから2区画奥に区画道路を通し、街区を奥行き2区画に。どの区画も道に面し、家の建つ割合も94%に（町の並びは変わる）', '日本の郊外住宅地の区画割り（区画道路と背割りの2列の宅地）'],
            [2, '空き地に中身', '植物は増やさない。月極駐車場・自転車置き場・バス停・物置と物干し・児童公園・子どもの遊ぶ空き地・小さな祠・耕した畑（ほかは現在と同じ）', '日本の町はずれのパッチワーク（市民農園・街区公園・月極駐車場・路傍の祠）'],
            [4, '1＋2', '区画道路で家を増やし、残った空き地に中身', '1と2'],
            [5, '名所を2つ', '名前と誕生月から2つめの名所を決め、1つめと反対側の区画に置く（ほかの家と木は現在と同じ）', '駅前と寺町のように名所が2つある地方の町'],
            [6, '5＋2', '名所を2つにして、残った空き地に中身', '5と2'],
            [7, '空き地に中身（作り込み）', '2の中身を一つずつ作り込み、畑はなし。ひとつながりの空き地には公園か運動場のどちらか1つと、離れてもう1つまで。月極駐車場（白線・車止め・看板・車2〜3台）、サイクルポートと自転車、バス停（丸い標識・時刻表・上屋・ベンチ）、家の横の物干し、児童公園（柵・ブランコ・すべり台・砂場）、祠（石の台・鳥居・石灯籠）、運動場（白線・バックネット・低い柵）', '街区公園・月極駐車場・サイクルポート・路線バスの停留所・物干し・路傍の祠・学校の運動場'],
            [8, '1＋7', '区画道路で家を増やし、残った空き地に作り込んだ中身', '1と7'],
            [9, '5＋7', '名所を2つにして、残った空き地に作り込んだ中身', '5と7']],
  'cams': [['first', '最初の眺め'], ['near', '空き地に寄る'], ['top', '上から']],
}
CFG['towns'] = json.load(open(D + 'work/page_towns.json', encoding='utf-8'))
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__DNCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares ways to make a town look less empty: more houses on new lanes, open lots used as parking, a playground, a small shrine, a sports ground, and a second landmark. Also called まちの密度.\">")
open(D + 'density.html', 'w', encoding='utf-8').write(t)
print('ok', len(t), hashlib.md5(t.encode('utf-8')).hexdigest())
