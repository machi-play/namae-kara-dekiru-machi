# builds the private test page horse.html from a frozen copy of the app (index_8502.html, md5 8502122b) + the proposal (fix_horse.py, every variant in one file,
# chosen by window.__HSV) + page hooks + panel. The app itself is never touched.
#   #v0 = the app unchanged, #v1 サラブレッド, #v2 道産子, #v3 ペイントホース（トビアノ）
import hashlib, json, sys
D = '/home/user/proposals/horse/'
sys.path.insert(0, D)
import fix_horse as F
ORIG = open(D + 'index_8502.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
t = ORIG
def rep(a, b, cnt=1):
    global t
    assert t.count(a) == cnt, (a[:90], t.count(a)); t = t.replace(a, b)
for a, b in F.edits(None, page=True):
    rep(a, b)
# page hooks (as on the other comparison pages): camera presets, a debug handle, the landmark's spot for the camera
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__lgLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [horse] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N});window.__R3=R3;""")
rep("faceOf(o.ref.gi,o.ref.gj,false,S)),S);",
    "faceOf(o.ref.gi,o.ref.gj,false,S)),S);(window.__lgFoc=window.__lgFoc||[]).push({k:o.ref.lm,x:WX(o.ref.gi-1)+S/2,y:topY(c),z:WX(o.ref.gj-1)+S/2,face:faceOf(o.ref.gi,o.ref.gj,false,S).r,S});")
CFG = {
  'title': 'ふれあい牧場の馬',
  'def': 1,
  # [variant, name, description, reference]
  'cards': [[0, '現在', 'カプセルの胴に棒の脚、短い筒の首と頭', ''],
            [1, 'サラブレッド', '深い胸と丸い尻、締まった細い脚と飛節の曲がり、長い首と細面の頭。鹿毛（星・後ろ白）、黒鹿毛、芦毛', '競走馬サラブレッドの体形（体高約160cm、胴の長さ≒体高）'],
            [2, '道産子', '短く太い脚、深く幅のある胴、太い首と大きめの頭、長いたてがみと豊かな尾。鹿毛、尾花栗毛（流星）、月毛', '北海道和種馬（体高約130cm のがっしりした在来馬）'],
            [3, 'ペイントホース', '牧場馬のがっしりした体に、背をまたぐ白い斑と白い脚。鹿毛・黒・栗毛の地に流星や星', 'アメリカン・ペイントホースのトビアノ模様']],
  # [name, birthday, label]
  'towns': [['馬場', '2001-04-10', '町1'], ['駒子', '1994-09-02', '町2']],
  'cams': [['side', '横'], ['q34', '斜め上'], ['head', '顔'], ['pen', '囲い'], ['all', '全体']],
  # cameras in the farm's frame: t = target (x right, y up, z toward the gate), az from the gate side, el, d
  'camDef': {'side': {'t': [-.5, .07, -.37], 'az': 0, 'el': .3, 'd': .8}, 'q34': {'t': [-.52, .08, -.5], 'az': .75, 'el': .65, 'd': 1.25},
             'head': {'t': [-.42, .14, -.34], 'az': .45, 'el': .25, 'd': .5}, 'pen': {'t': [-.52, .06, -.5], 'az': .4, 'el': .95, 'd': 2.2}},
}
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__HSCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares more lifelike horses for the petting farm: a Thoroughbred build, a sturdy Hokkaido native pony (Dosanko) and a tobiano Paint Horse, each with a deep chest, tapering legs with hocks and dark hooves, a neck and head that stay joined while grazing, a mane, forelock and tail. Also called ふれあい牧場の馬.\">")
open(D + 'horse.html', 'w', encoding='utf-8').write(t)
print('ok', len(t))
