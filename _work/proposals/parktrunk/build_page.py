# builds the private test page parktrunk.html from a frozen copy of the app (index_orig.html) + the proposal (fix_parktrunk.py, every variant in one file,
# chosen by window.__PTV on this page only) + page hooks + panel. The app itself is never touched.
#   #v0 = the app unchanged, #v1 trunk into the crown + slides' beds without snow, #v2 as 1 + the park's and library's trees bare cherries in winter
import hashlib, json, sys
D = '/home/user/proposals/parktrunk/'
sys.path.insert(0, D)
import fix_parktrunk as F
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
print('source md5', hashlib.md5(ORIG.encode('utf-8')).hexdigest())
t = ORIG
def rep(a, b, cnt=1):
    global t
    assert t.count(a) == cnt, (a[:90], t.count(a)); t = t.replace(a, b)
# every variant's change, each switched by the page's flag
rep(F.A_TRUNK, "if(window.__PTV>=1)" + F.B_TRUNK.replace(';/*', '/*', 1).rstrip(';') + ";else " + F.A_TRUNK)
rep(F.A_PSL, F.A_PSL + "if(window.__PTV>=1)bt.userData.nosnow=1;")
rep(F.A_LSL, "if(window.__PTV>=1)" + F.B_LSL + "else " + F.A_LSL)
rep(F.A_PARK, "if(winter&&window.__PTV>=2){WT.yc++;const tm=WT.grp('#f38db3',Math.abs(Math.round(x*97+z*31)),h*1.2,.35,'park');tm.position.set(x,y0,z);g.add(tm);return}" + F.A_PARK)
rep(F.A_LIB, "if(winter&&window.__PTV>=2){WT.yc++;const H=h*.45+r*1.75,tm=WT.grp('#f38db3',4*Math.abs(Math.round(x*97+z*31)),H,r/H,'park');tm.position.set(x,.04,z);g.add(tm);return}" + F.A_LIB)
# page hooks: camera presets, a debug handle, the landmarks' spots
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__lgLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [parktrunk] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N,draw:t=>draw(t)});window.__R3=R3;""")
rep("curRef=o.ref;landmark(o.ref.lm,WX(o.ref.gi-1)+S/2,topY(c)-(LFL[o.ref.lm]||0),WX(o.ref.gj-1)+S/2,(LGV&&lgSea(o.ref)||faceOf(o.ref.gi,o.ref.gj,false,S)),S);",
    "curRef=o.ref;const FO=(LGV&&lgSea(o.ref)||faceOf(o.ref.gi,o.ref.gj,false,S));(window.__lgFoc=window.__lgFoc||[]).push({k:o.ref.lm,x:WX(o.ref.gi-1)+S/2,y:topY(c)-(LFL[o.ref.lm]||0),z:WX(o.ref.gj-1)+S/2,face:FO.r,S});landmark(o.ref.lm,WX(o.ref.gi-1)+S/2,topY(c)-(LFL[o.ref.lm]||0),WX(o.ref.gj-1)+S/2,FO,S);")
CFG = json.load(open(D + 'src/cfg.json', encoding='utf-8'))
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__PTCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares the park's trees in winter (the trunk reaching into the crown, or bare cherry trees) and slides without snow on their sliding beds.\">")
open(D + 'parktrunk.html', 'w', encoding='utf-8').write(t)
print('ok', len(t))
