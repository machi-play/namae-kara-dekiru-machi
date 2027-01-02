# builds the private test page walkmat.html from index_orig.html (a copy of main at e91d0135, md5 checked) + fix_walkmat.py (every variant in one page,
# chosen by window.__WMV) + the coordinator's pending hallparksnow edits (the hall's car park keeps no snow; on in variants 1 and 2 only)
# + camera hooks + the comparison panel (src/panel.js). The app itself is never touched.   #v0 現在, #v1 御影石の平板を歩道まで, #v2 冬は融雪
import hashlib, json, os, sys
D = os.path.dirname(os.path.abspath(__file__)) + '/'
sys.path.insert(0, D)
import fix_walkmat as F
ORIG = open(D + 'index_orig.html', encoding='utf-8').read()
md5 = hashlib.md5(ORIG.encode('utf-8')).hexdigest()
assert md5 == 'e91d013545beee4825ced71c3ab54d8a', md5
t = ORIG
def rep(a, b):
    global t
    assert t.count(a) == 1, (a[:90], t.count(a)); t = t.replace(a, b)
for a, b in F.edits(None, page=True):
    rep(a, b)
# hallparksnow (pending, by the coordinator): the car park's asphalt and bay lines keep no snow -- here only in variants 1 and 2
rep("const asph=(x0,x1,z0,z1)=>B(x1-x0,.004,z1-z0,'#8d9096',(x0+x1)/2,.02,(z0+z1)/2,{roughness:.9},false);",
    "const asph=(x0,x1,z0,z1)=>{const m=B(x1-x0,.004,z1-z0,'#8d9096',(x0+x1)/2,.02,(z0+z1)/2,{roughness:.9},false);if(WMV)m.userData.nosnow=1;return m};")
rep("for(let u=0;u<=n;u++)B(.008,.0015,(z1-z0)*.9,'#f4f4f4',x0+u*w,.024,z0+(z1-z0)*.45,{},false);B(x1-x0,.0015,.008,'#f4f4f4',(x0+x1)/2,.024,z0+.004,{},false);",
    "for(let u=0;u<=n;u++){const m=B(.008,.0015,(z1-z0)*.9,'#f4f4f4',x0+u*w,.024,z0+(z1-z0)*.45,{},false);if(WMV)m.userData.nosnow=1}{const m=B(x1-x0,.0015,.008,'#f4f4f4',(x0+x1)/2,.024,z0+.004,{},false);if(WMV)m.userData.nosnow=1}")
rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__lgLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [walkmat] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__lgLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__lgLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N});window.__R3=R3;""")
rep("function landmark(k,x,y,z,fo={r:0,d:0},S=2){const face=fo.r;", "function landmark(k,x,y,z,fo={r:0,d:0},S=2){const face=fo.r;(window.__lgFoc=window.__lgFoc||[]).push({k,x,y,z,face,S});")
CFG = {
  'title': '市役所の歩道と駐車場・噴水広場の道（つなぎ目）',
  'def': 1,
  # [variant, name, description, reference]
  'cards': [[0, '現在', '市役所の前の歩道が途中で石の種類が変わり、冬は奥だけ雪が積もる。駐車場と入口の道は色が違い、縁石が途中で切れている。噴水広場と道のあいだに芝生のすきま', ''],
            [1, '御影石の平板を歩道まで', '玄関から歩道まで同じ石の平板で、目地も同じ間隔。冬はまわりの広場と同じように全体に雪が積もる。駐車場と入口の道は同じアスファルト、縁石はひと続き。噴水広場は道が広場のふちまで届く', '市役所の玄関前の御影石張りのアプローチ'],
            [2, '同じ石で、冬は融雪', '石と駐車場・噴水広場は1と同じ。冬は玄関から歩道まで雪がとけて、少し濃いぬれた色になる', '雪国の役所の玄関前のロードヒーティング（融雪舗装）']],
  'towns': json.load(open('/home/user/proposals/crane/work/page_towns.json', encoding='utf-8')),
  'cams': [['walk', '市役所の歩道'], ['park', '市役所の駐車場'], ['fount', '噴水広場の道'], ['all', 'まち']],
  # cameras in the landmark's frame: t = target (x right, y up, z toward the street), az from the street side, el, d; lm: the landmark set on the town
  'camDef': {'walk': {'lm': 'hall', 't': [-.08, 0, 1.0], 'az': 0, 'el': .6, 'd': 1.1}, 'park': {'lm': 'hall', 't': [.65, 0, 1.0], 'az': 0, 'el': .7, 'd': 1.4},
             'fount': {'lm': 'fountain', 't': [0, 0, 1.0], 'az': .5, 'el': .6, 'd': 1.0}, 'all': {'lm': 'hall'}},
}
P = open(D + 'src/panel.js', encoding='utf-8').read()
rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__WMCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + P + "\n}\n</script>")
rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"A private test page for a small 3D town toy that compares fixes where a landmark's own paving meets its way in: the city hall's granite walk carried on to the street in one stone (snowed on, or kept clear in winter), its car park and driveway in one asphalt with a continuous kerb, and the fountain square's brick path reaching the square. Also called 市役所の歩道, 噴水広場.\">")
open(D + 'walkmat.html', 'w', encoding='utf-8').write(t)
print('ok', len(t), 'from main md5', md5)
