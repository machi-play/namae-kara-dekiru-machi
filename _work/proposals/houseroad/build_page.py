# builds the private test page houseroad.html from a frozen copy of main (index_cur.html) + fix_houseroad.py (every variant in one page, chosen by window.__HRV;
# #v0 = main as it is) + the comparison pages' camera hooks + panel. The app itself is never touched.
import hashlib, json, sys
D = '/home/user/proposals/houseroad/'
sys.path.insert(0, D)
import fix_houseroad as F
ORIG = open(D + 'index_cur.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
t = ORIG
def rep(a, b, cnt=1):
    global t
    assert t.count(a) == cnt, (a[:90], t.count(a)); t = t.replace(a, b)
t = F.apply(t, F.edits(None, page=(0, 1, 5, 6)))
# page hooks: the houses the cameras look at (picked from the layout alone, so every version shows the same house), camera presets and a debug handle
rep("    /* [houseroad] 外構: the comparison page", """    /* [houseroad page] the camera's house: ap, one whose door opens on to open ground, the nearest the island's middle */
    {const h=L.all.filter(h=>{if(h.o?.k!=='b')return false;const [a,b]=doorOf(h),n=C[h.i+a]?.[h.j+b];return !!n&&n.t==='grass'&&Math.abs(topY(n)-topY(h))<.05}).sort((p,q)=>Math.hypot(p.i-N/2,p.j-N/2)-Math.hypot(q.i-N/2,q.j-N/2))[0];
      window.__lgFoc=[];if(h){const [a,b]=doorOf(h);window.__lgFoc.push({k:'ap',x:WX(h.i)+.5,y:topY(h),z:WX(h.j)+.5,face:Math.atan2(a,b)})}}
    /* [houseroad] 外構: the comparison page""")
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__lgLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [houseroad] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N});window.__R3=R3;""")
CFG = {
  'title': '家のまわり（外構）― 玄関アプローチ',
  'fixes': '家が芝生に置いただけに見える問題。玄関が芝生側に向いた家から歩道（または町の階段）までの敷石や飛び石。木や花は増やしません。冬は雪が積もります。',
  'def': 6,
  'cards': [[0, '現在', '家は芝生の上に置いただけ。芝生側に玄関がある家は歩道までの道がない', ''],
            [1, '玄関アプローチ', '芝生側に玄関がある家から、歩道（段差は町の階段）まで平板を並べた小道', '戸建ての玄関アプローチ（平板敷き・飛び石）'],
            [5, '自然な玄関アプローチ', '1の道を庭らしく。短い道は大きさも向きも少しずつ違う飛び石を千鳥に、長い道は見切りで縁どった細い真砂土の小道を芝生の縁に沿って曲がりながら。となりの家の小道に合流。木の幹は避ける', '飛び石の千鳥打ち／真砂土の園路と見切り'],
            [6, '飛び石の玄関アプローチ', '5の飛び石をすべての玄関に。石の大きさ・向き・千鳥はそのまま、間隔は1の平板より広く一歩ずつ（芝生のすき間は平板の約3倍）。2区画より長くなる道は作らず、となりの家の飛び石に近づいたらそこで合流して一本に', '飛び石の千鳥打ち']],
  'towns': [['雪菜', '2000-01-01', '丘の上・冬'], ['結愛', '2000-05-01', '山あい・春'], ['陽翔', '2000-04-01', '山あい・春'], ['悠太', '2000-10-01', '海辺・秋'], ['蓮', '2000-03-01', '川沿い']],
  'cams': [['ap', '芝生側の玄関'], ['all', '全体']],
  'camDef': {'t': [0, .1, .6], 'az': .75, 'el': .72, 'd': 4.2},
}
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__HRCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy comparing how its houses reach the street from a door on the lawn side: today nothing; a line of paving slabs; a natural approach of stepping stones or a narrow edged gravel path; or stepping stones a stride apart for every short way. Also called 外構・玄関アプローチ・飛び石.\">")
open(D + 'houseroad.html', 'w', encoding='utf-8').write(t)
print('ok', len(t))
