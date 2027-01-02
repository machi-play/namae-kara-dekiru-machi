#!/usr/bin/env python3
# builds stationfront.html: main + fix_station.py --variant A (work/base_A.html, made fresh from the app) with every design of fix_stationfront.py behind #v0..#v5.
# The app itself (/home/user/name-town/index.html) is only read.
import hashlib, json, os, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__)) + '/'
APP = '/home/user/name-town/index.html'
if '--keep-base' not in sys.argv:
    subprocess.check_call(['cp', APP, D + 'work/main_snap.html'])
    subprocess.check_call([sys.executable, D + '../station_access/fix_station.py', D + 'work/main_snap.html', '--variant', 'A', '-o', D + 'work/base_A.html'])
subprocess.check_call([sys.executable, D + 'mkfix.py'])
sys.path.insert(0, D); import importlib; F = importlib.import_module('fix_stationfront'); importlib.reload(F)
R = lambda f: open(D + 'src/' + f, encoding='utf-8').read()
BASE = open(D + 'work/base_A.html', encoding='utf-8').read()
print('base (main + fix_station A) md5', hashlib.md5(BASE.encode('utf-8')).hexdigest())
class P:
    def __init__(s): s.t = BASE
    def rep(s, a, b):
        assert s.t.count(a) == 1, (a[:90], s.t.count(a)); s.t = s.t.replace(a, b)
p = P()
CFG = json.load(open(D + 'src/cfg.json', encoding='utf-8'))
# page hooks: a camera the page can hold (the app's own zoom-follow, eye lift and push-out of buildings wait while it does), presets and a debug handle
p.rep("if(!reduce.matches)(R3.still?anim.filter(f=>f.live):anim).forEach(f=>f(t));", "if(!reduce.matches&&!window.__simHold)(R3.still?anim.filter(f=>f.live):anim).forEach(f=>f(t));")
p.rep("    {const d=camera.position.distanceTo(controls.target),f=Math.min(1,", "    if(!window.__npLock){const d=camera.position.distanceTo(controls.target),f=Math.min(1,")
p.rep("if(lo>0)camera.rotateX(lo*.15)}", "if(lo>0&&!window.__npLock)camera.rotateX(lo*.15)}")
p.rep("if(COL.length&&inBox(camera.position)){", "if(COL.length&&!window.__npLock&&inBox(camera.position)){")
p.rep("  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};",
"""  R3.spin=v=>{controls.autoRotate=v};R3.resetView=()=>{firstFit=true};
  /* [stationfront] camera presets and a debug handle for the comparison page */
  R3.fitAll=()=>{window.__npLock=false;zoomTo=null;rotLeft=0;fit(true);syncUI()};
  R3.setPose=o=>{if(!o)return;zoomTo=null;rotLeft=0;camera.position.copy(o.p);controls.target.copy(o.t);controls.update();syncUI();
    if(!R3.__lk){R3.__lk=1;['wheel','dblclick','pointerdown'].forEach(ev=>renderer.domElement.addEventListener(ev,()=>{window.__npLock=false},{passive:true}))}};
  R3.dbg=()=>({world,THREE,camera,controls,renderer,scene,anim,N,composer});window.__R3=R3;""")
# the readings (as the patch adds them), the brush font, the title
p.rep(F.GLOBAL_OLD, F.GLOBAL_OLD + "\n" + F.SRC['global'].rstrip('\n'))
p.rep(F.HEAD_OLD, F.HEAD_NEW)
p.rep("<title>名前からできるまち</title>", "<title>" + CFG['title'] + "</title>\n<meta name=\"claude:search\" content=\"" + CFG['search'] + "\">")
# the station house: the shared helpers, then the design the hash asks for (0: the app's own code, untouched)
V = F.SRC['v']
sw = "if(SFV===0){" + F.SRC['house_old'][len(F.HOUSE_HEAD):] + "}\n" + "\n".join("          else if(SFV===%d)%s" % (n, V[str(n)].strip()) for n in range(1, 6))
p.rep(F.SRC['house_old'], F.HOUSE_HEAD + "const SFV=(window.__SF||{}).v|0,sfN0=g.children.length;window.__sfG=g;\n" + F.SRC['common'] + "          " + sw +
      "\n          g.children.slice(sfN0).forEach(m=>{m.userData.sfh=1});")
# design 4 brings the door forward: the ramp starts at the bay's sill
p.rep(F.SRC['ramp_old'], F.SRC['ramp_old'].replace("new THREE.Vector2(.49,.042),new THREE.Vector2(.57,.042),new THREE.Vector2(.49,.07)",
      "new THREE.Vector2(.49+((window.__SF||{}).v===4?.1:0),.042),new THREE.Vector2(.57+((window.__SF||{}).v===4?.1:0),.042),new THREE.Vector2(.49+((window.__SF||{}).v===4?.1:0),.07)"))
p.rep("renderSaved();setMode('one');\n}\n</script>", "renderSaved();setMode('one');\nwindow.__SFCFG=" + json.dumps(CFG, ensure_ascii=False) + ";\n" + R('panel.js') + "\n}\n</script>")
open(D + 'stationfront.html', 'w', encoding='utf-8').write(p.t)
print('stationfront.html', len(p.t))
