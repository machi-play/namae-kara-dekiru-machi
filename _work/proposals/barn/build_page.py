# builds the private test page barn.html from a frozen copy of the app (index_8502.html, md5 8502122b) with the chosen horses (fix_horse.py --variant 2)
# + the proposal (fix_barn.py, every variant in one file, chosen by window.__BSV) + page hooks + panel. The app itself is never touched.
#   #v0 = the barn as it is, #v1 切妻, #v2 腰折れ屋根
import hashlib, json, sys
D = '/home/user/proposals/barn/'
sys.path.insert(0, D); sys.path.insert(0, '/home/user/proposals/horse')
import fix_barn as F, fix_horse as FH
ORIG = open(D + 'index_8502.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
t = ORIG
def rep(a, b, cnt=1):
    global t
    assert t.count(a) == cnt, (a[:90], t.count(a)); t = t.replace(a, b)
for a, b in FH.edits(2):
    rep(a, b)
rep(F.A, "{const BV=window.__BSV||0;if(!BV){" + F.A + "          }else if(BV===1){" + F.new(1) + "          }else{" + F.new(2) + "          }}\n")
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__lgLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [barn] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N});window.__R3=R3;""")
rep("faceOf(o.ref.gi,o.ref.gj,false,S)),S);",
    "faceOf(o.ref.gi,o.ref.gj,false,S)),S);(window.__lgFoc=window.__lgFoc||[]).push({k:o.ref.lm,x:WX(o.ref.gi-1)+S/2,y:topY(c),z:WX(o.ref.gj-1)+S/2,face:faceOf(o.ref.gi,o.ref.gj,false,S).r,S});")
CFG = {
  'title': 'ふれあい牧場の納屋',
  'def': 2,
  # [variant, name, description, reference]
  'cards': [[0, '現在', '赤い箱の上に三角の屋根が浮き、扉は長い側の灰色の板に白い棒', ''],
            [1, '切妻', '妻側に扉。35°の切妻屋根を壁に載せて軒と妻に張り出し、白い隅板と破風板、X字の両開き扉と干し草口、側面の窓', '赤い切妻の納屋（白い縁取り）'],
            [2, '腰折れ屋根', '60°と24°の二段勾配（ギャンブレル）の屋根に換気塔（クーポラ）。白い縁取り、X字の両開き扉と干し草口、側面の窓', 'アメリカ式の赤い納屋・北海道のギャンブレル屋根の牛舎']],
  'towns': [['馬場', '2001-04-10', '町1'], ['駒子', '1994-09-02', '町2']],
  'cams': [['near', '正面'], ['q34', '斜め'], ['back', '裏から'], ['all', '全体']],
  # cameras in the farm's frame: t = target (x right, y up, z toward the gate), az from the gate side, el, d
  'camDef': {'near': {'t': [-.66, .1, .6], 'az': 3.05, 'el': .42, 'd': 1.05}, 'q34': {'t': [-.64, .12, .6], 'az': 2.35, 'el': .5, 'd': 1.0},
             'back': {'t': [-.64, .12, .6], 'az': .75, 'el': .45, 'd': 1.0}},
}
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__BSCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares new red barns for the petting farm: a gable barn and a gambrel barn with a cupola, each with its roof seated on the walls, white corner and rake trim, an X-braced double door and hayloft door. Also called ふれあい牧場の納屋.\">")
open(D + 'barn.html', 'w', encoding='utf-8').write(t)
print('ok', len(t))
