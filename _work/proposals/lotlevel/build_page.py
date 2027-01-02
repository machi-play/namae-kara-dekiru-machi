# builds the private test page lotlevel.html from the frozen copy of main (index_orig2.html, md5 ed2437ce...) + fix_lotlevel.py (both cards in one file,
# switched by window.__LLV) + page hooks (camera presets, debug handle) + panel (src/panel.js, after the density page's). Main itself is never touched.
#   python3 build_page.py towns.json      towns: [[name, birthday, label, [i, j] for the near camera], ...]
import hashlib, json, sys
D = '/home/user/proposals/lotlevel/'
sys.path.insert(0, D)
import fix_lotlevel as F
ORIG = open(D + 'index_orig2.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
t = F.apply(ORIG, 1, page=True)
def rep(a, b):
    global t
    assert t.count(a) == 1, (a[:90], t.count(a)); t = t.replace(a, b)
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__lgLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [lotlevel] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N});window.__R3=R3;""")
CFG = {
  'title': '児童公園・運動場・祠をどの段に置くか',
  'def': 1,
  'cards': [[0, '現在', '空き地の使い道は段を見ずに決まる。下に広い空き地があっても2段目や山の上に公園や祠が乗り、入口が家の裏や木や崖を向くこともある', ''],
            [1, 'いちばん下の段に、道の近くに', '人が行く使い道（児童公園・運動場・祠）は、空きがあればいちばん下の段の道に近い空き地へ。入口は道から歩いて来られる側に向け、入口の前は木・階段・ほかの使い道でふさがない。そうできない場所には置かない（丘の上・山あいで空き地のほとんどが上の段にある町だけは上の段でもよい）。物干し・駐車場・バス停などはそのまま',
             '街区公園の配置の目安（誘致距離250m・住宅地の平坦地・道路に接する出入口）']],
  'cams': [['first', '最初の眺め'], ['near', '公園に寄る'], ['top', '上から']],
}
CFG['towns'] = json.load(open(sys.argv[1], encoding='utf-8'))
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__LLCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares where a playground, a sports ground and a small shrine stand: on a raised terrace as now, or on the lowest level near a street with a way in that can be walked to. Also called 公園の段.\">")
open(D + 'lotlevel.html', 'w', encoding='utf-8').write(t)
print('ok', len(t), hashlib.md5(t.encode('utf-8')).hexdigest())
