# builds the private test page later_rail.html from the frozen app copy (index_orig.html) + fix_later_rail.py (page form: the fix behind window.__LRV) + page hooks + panel.
#   #v0 = the app unchanged (現在), #v1.. = the fixes (41+55, 28, 5, 69 indicator, 70 crossing timing) with the card's switches
import hashlib, json, sys
D = '/home/user/proposals/later_rail/'
sys.path.insert(0, D)
import fix_later_rail as F
t = open(D + 'work/main3.html', encoding='utf-8').read()  # the current main (md5 in work/main3.md5)
ST = json.load(open(D + 'work/page_stats.json', encoding='utf-8'))
print('source md5', hashlib.md5(t.encode('utf-8')).hexdigest())
def rep(a, b):
    global t
    assert t.count(a) == 1, (a[:90], t.count(a)); t = t.replace(a, b)
for a, b in F.edits(page=True): rep(a, b)
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__lgLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [later_rail] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N});window.__R3=R3;""")
X5 = {'spot': [[5.1, .5, 4.5], [6.7, 1.1, 5.9]], 'up': [[5.5, .4, 4.5], [8.0, 2.9, 7.5]], 'back': [[5.1, .5, 4.5], [2.8, 1.2, 5.7]], 'all': None}
X7 = dict(X5, xa=[[4.95, .42, 4.75], [5.4, .55, 5.38]], xb=[[5.95, .42, 4.25], [5.6, .55, 3.62]])
CFG = {
  'title': '線路と踏切のあとでやること（41・55 坑口を奥へ／28 線路を近い島の端へ／5 トンネルの道路の線／69 方向指示器／70 踏切の待ち時間）',
  'def': 5,
  'cards': [[0, '現在', '今のアプリ（変更なし）。警報は列車が6秒以内に近づくと鳴り始め、遮断機は3.5秒後に下りる。車の踏切待ち：' + ST['v0'], '', {}],
            [1, '修正後（警報3秒前・橙の矢印）', '41・55／28／5に加えて、69：方向指示器は列車の進む向きの矢印が点く（両方から来るときは両方）。70：警報は列車が踏切に着く3秒前から、遮断機は1.8秒後に下り、最後尾が抜けたらすぐ上がる。車の踏切待ち：' + ST['3'],
             '踏切の全方向形警報灯と列車進行方向指示器（JR・私鉄の踏切）／切通しの坑口（江ノ電・箱根登山鉄道）', {'v': 1, 't': 3}],
            [2, '矢印を白に', '1と同じで、方向指示器の矢印が白く点く', 'LEDの白い矢印の方向指示器', {'v': 1, 't': 3, 'w': 1}],
            [3, '警報2.5秒前', '1と同じで、警報が着く2.5秒前から（遮断機は1.5秒後）。車の踏切待ち：' + ST['2.5'], '', {'v': 1, 't': 2.5}],
            [4, '警報2秒前（車とぶつかる）', '1と同じで、警報が着く2秒前から（遮断機は1.2秒後）。車の踏切待ち：' + ST['2'], '', {'v': 1, 't': 2}],
            [5, '警報2.8秒前（決定）', '1と同じ（橙の矢印）で、警報は列車が着く2.8秒前から、遮断機は1.68秒後に下りる。列車が着くまでに渡り切れない車は、警報の直前でも停止線で止まる。車の踏切待ち：' + ST['2.8'], '', {'v': 1, 't': 2.8}]],
  'towns': [['旅', '2000-07-01', '旅7', 'station', X7, '41：踏切がトンネルの口に重なっていた町。69・70：列車はトンネルから来て、同じ道を戻っていく'],
            ['誠奈', '2000-07-01', '誠奈（69・70）', 'station', {'xa': [[2.95, .42, 5.75], [3.4, .55, 6.38]], 'xb': [[3.95, .42, 5.25], [3.6, .55, 4.62]], 'all': None}, '69・70：踏切の方向指示器と待ち時間'],
            ['旅', '2000-09-01', '旅9', 'station', X5, '41'],
            ['駅真', '2000-06-01', '駅真6', 'station', X5, '41'],
            ['山坂', '2000-07-01', '山坂7', 'station', X5, '41'],
            ['優駅', '2000-03-01', '優駅3', 'station', X5, '41'],
            ['軌子', '2000-01-05', '軌子（28）', '', {'all': None, 'spot': [[6.0, 0, 4.5], [10.5, 3.2, 9.5]]}, '28：画像213の町。線路が近い島の端（奥）へ伸びる'],
            ['風太', '2000-05-01', '風太（5）', 'mill', {'spot': [[6.0, .6, 9.3], [4.4, .95, 9.7]], 'all': None}, '5：道路トンネルの線'],
            ['都子', '2000-05-01', '都子（5）', 'hall', {'spot': [[4.0, .4, 7.5], [3.0, .75, 7.5]], 'all': None}, '5：道路トンネルの線']],
  'cams': [['xa', '踏切（手前の柱）'], ['xb', '踏切（向こうの柱）'], ['spot', '見どころ'], ['up', '上から'], ['back', '裏から'], ['all', '全体']],
}
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__LRCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>線路と踏切（あとでやること）</title>\n<meta name=\"claude:search\" content=\"名前からできるまちの試作ページ。踏切とトンネルの口が重なる町で坑口を1マス奥へ下げる案、駅から線路を近い島の端へ伸ばす案、トンネル内の道路の線を町と同じ白い破線にそろえる案、踏切の警報機に列車の進む向きを示す矢印の方向指示器を付ける案、踏切の警報を短くして車の待ち時間を減らす案を、今のアプリと切り替えて見比べる。\">")
open(D + 'later_rail.html', 'w', encoding='utf-8').write(t)
print('ok', len(t), hashlib.md5(t.encode('utf-8')).hexdigest())
