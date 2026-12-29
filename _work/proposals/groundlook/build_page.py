# builds the private test page groundlook.html from a copy of the app (index_orig.html by default, or --src) + fix_groundlook.py (every variant in one file,
# chosen by window.__GLV) + page hooks + panel. The app itself is never touched.
#   #v0 = the app unchanged, #v1 ムラのある芝, #v2 + 秋の枯れ芝, #v3 + 踏み跡, #v4 + 木の下, #v5 1 + 明るい秋の芝, #v6 the same, greener
import argparse, hashlib, json, os, sys
D = os.path.dirname(os.path.abspath(__file__)) + '/'
sys.path.insert(0, D)
import fix_groundlook as F
ap = argparse.ArgumentParser(); ap.add_argument('--src', default=D + 'index_orig.html'); ap.add_argument('-o', default=D + 'groundlook.html'); a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
print('source md5', hashlib.md5(t.encode('utf-8')).hexdigest())
def rep(x, y):
    global t
    assert t.count(x) == 1, (x[:90], t.count(x)); t = t.replace(x, y)
for x, y in F.edits(None, page=True):
    rep(x, y)
# page hooks (as on the other comparison pages): camera presets and a debug handle
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__lgLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [groundlook] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N});window.__R3=R3;""")
CFG = {
  'title': 'まちの地面（芝のムラ・秋の色・踏み跡）',
  'def': 5,
  # [variant, name, description, reference]
  'cards': [[0, '現在', '芝はマスごとに一色で、つなぎ目が市松に見える。秋は砂浜と同じような砂色', ''],
            [1, 'ムラのある芝', '芝の色をゆるやかにムラにして（黄みの所・深い緑の所）、マスのつなぎ目の線と市松を消す。雪も同じ', '鉄道模型・ジオラマのターフ（色の違う静電植毛を混ぜてまく）'],
            [2, '＋秋の枯れ芝', '1に加えて、秋の芝をくすんだオリーブ茶色に。落ち葉の赤茶がふんわり混じり、砂浜とはっきり分かれる', '秋の公園の芝生（芝の冬枯れ・休眠したコウライシバ）'],
            [3, '＋踏み跡', '2に加えて、人が近道する所の芝がすり切れて土が出る（通りから通りへ・浜へ・階段の上下・家の横）。冬は踏まれて灰色の雪', '公園のけもの道（デザイアパス）'],
            [4, '＋木の下', '3に加えて、木の根元の芝が薄くなる。秋は木の下に落ち葉の輪、冬は幹のまわりだけ雪がとける', '根開き（ねびらき）・落ち葉だまり'],
            [5, '＋明るい秋の芝', '1に加えて、秋の芝を明るい金色がかったオリーブに。2より軽く、砂浜（白っぽいクリーム色）とははっきり分かれる。落ち葉の赤茶は薄く、ところどころだけ', '色づき始めた秋の公園の芝生（芝が色づき始めた頃）'],
            [6, '＋明るい秋の芝（緑寄り）', '5と同じで、色を少し緑寄りの麦わら色に。砂浜との差はより大きく、秋らしさは少し控えめ', '色づき始めた秋の公園の芝生（まだ緑が残る頃）']],
  # [name, birthday, label]
  'towns': [['悠太', '2000-10-01', '悠浜（秋・海辺）'], ['陽翔', '2000-04-01', '陽の里（春）'], ['雪菜', '2000-01-15', '雪菜町（冬）'], ['山川', '2000-07-01', '山町（夏）']],
  'cams': [['far', '全体'], ['usual', 'いつもの距離'], ['close', 'アップ']],
  'camDef': {'close': {'az': .78, 'el': .9, 'd': 3.2}, 'usual': {'az': .78, 'el': .75, 'd': 8.5}},
}
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__GLCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares how the town's ground is drawn: the lawn as one flat colour per cell now, soft patches of colour across the lawn, a darker dormant autumn turf that no longer looks like the beach sand, worn footpaths where people cut across, and the ground under the trees (fallen leaves, snow melting round the trunks). Also called まちの地面.\">")
open(a.o, 'w', encoding='utf-8').write(t)
print('ok', a.o, len(t))
