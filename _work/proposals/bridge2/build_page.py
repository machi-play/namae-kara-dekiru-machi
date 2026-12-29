# builds the private test page bridge.html from a frozen copy of the app (index_orig.html) + the proposal (fix_bridge.py, every variant in one file,
# chosen by window.__BRV) + page hooks + panel. The app itself is never touched.
#   #v0 = the app unchanged, #v1 石橋, #v2 木の太鼓橋, #v3 鋼の桁橋, #v4 コンクリート橋
import hashlib, json, sys
D = '/home/user/proposals/bridge2/'
sys.path.insert(0, D)
import fix_bridge as F
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
t = ORIG
def rep(a, b, cnt=1):
    global t
    assert t.count(a) == cnt, (a[:90], t.count(a)); t = t.replace(a, b)
for a, b in F.edits(None, page=True):
    rep(a, b)
# page hooks (as on the other comparison pages): camera presets and a debug handle
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__lgLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [bridge2] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N});window.__R3=R3;""")
CFG = {
  'title': '橋（道路橋）の作り',
  'def': 1,
  # [variant, name, description, reference]
  'cards': [[0, '現在', '路面は道路と同じ灰色、茶色の桁に赤い手すり。手すりの柱が歩道に埋まって短く見える', ''],
            [1, '石橋', '白っぽい御影石の路面と石のアーチ、石の欄干（柱と笠石）、両端に灯りのついた石の親柱', '日本橋（東京）、眼鏡橋（長崎）'],
            [2, '木の太鼓橋', '茶色の板張りの床、木の桁と木の橋脚、2段の木の高欄、両端の親柱に擬宝珠', '錦帯橋（岩国）、渡月橋（京都・嵐山）の高欄'],
            [3, '鋼の桁橋', '緑に塗った鋼の桁（補剛材つき）と緑の鋼の高欄、新しい黒っぽい舗装と伸縮装置、親柱に街灯', '両国橋（隅田川）'],
            [4, 'コンクリート橋', 'コンクリートの桁に白い地覆、こげ茶の鋼の高欄、銘板つきのコンクリートの親柱と伸縮装置', '各地の県道・市道のPC桁橋']],
  # deck profiles: [profile, name, description, reference]
  'pcards': [[0, '現在', '両端がへこみ中央がふくらむ波形。勾配は最大25%（1マス）・16%（2マス）', ''],
             [1, 'ゆるい凸カーブ', '岸と同じ高さから短いすりつけで上り、一つの凸カーブで越える。最大8%、中央の高さ0.02（1マス）・0.04（2マス）', '道路構造令の縦断勾配と縦断曲線'],
             [2, 'ほぼ平ら', 'わずかな反りだけの平らな橋。最大3%、中央の高さ0.0075・0.015', '中小河川の桁橋（排水のための反り程度）'],
             [3, '取り付け道路から上る', '岸の道路が橋の手前（半マス）から上り始め、橋全体が一つの凸カーブの頂上。最大7%', '堤防を越える橋の取り付け道路の坂']],
  'towns': [['川', '2000-01-15', '川（2マス）'], ['美川', '1985-08-20', '美川（1マス）'], ['大川', '1985-08-20', '大川'], ['動', '1990-05-10', '動']],
  'cams': [['near', '橋'], ['side', '川から'], ['flat', '真横'], ['road', '道から'], ['rail', '欄干'], ['all', '全体']],
  # cameras in the bridge's frame: t = target [u along the road, y, o across], az from the side (o) toward the road (u), el, d
  'camDef': {'flat': {'t': [0, .33, 0], 'az': 0, 'el': 0, 'd': 2.6}, 'near': {'t': [0, .32, 0], 'az': .75, 'el': .42, 'd': 3.0}, 'side': {'t': [0, .27, 0], 'az': .25, 'el': .1, 'd': 3.3},
             'road': {'t': [0, .36, 0], 'az': 1.45, 'el': .22, 'd': 2.3}, 'rail': {'t': [.15, .36, .2], 'az': .55, 'el': .3, 'd': 1.7}},
}
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__BRCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares looks for the road bridge over the river: a stone arch bridge with a stone balustrade, a wooden drum-bridge style deck, a green steel girder bridge and a concrete bridge with a white kerb and a dark brown railing, each with newel posts at its ends, and four deck profiles from a steep bump to a gentle crest. Also called 橋（道路橋）の作り.\">")
open(D + 'bridge.html', 'w', encoding='utf-8').write(t)
print('ok', len(t))
