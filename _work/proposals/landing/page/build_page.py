#!/usr/bin/env python3
"""Build the private test page: v0.html (main as it is), v1.html, v2.html (main + fix_landing.py --variant N), each a viewer that
builds the town named in its hash and looks at that house's wall steps, plus index.html with the cards.
Viewer hooks only; every replacement matches exactly once."""
import pathlib, subprocess, sys, hashlib
D = pathlib.Path(__file__).parent
ORIG = D.parent / 'index_orig.html'
src = ORIG.read_text()
print('main md5', hashlib.md5(src.encode()).hexdigest())
# the houses: town name, birth month, season (none: the month's own), the lot (i, j)
H = {'h1': ('井郎', '2000-01-01', '秋', 4, 1), 'h2': ('三真', '2000-12-01', '秋', 2, 6), 'h3': ('直桜', '2000-11-01', '', 4, 2),
     'a1': ('奈一', '2000-12-01', '秋', 1, 6), 'f1': ('郎平', '2000-11-01', '', 4, 8), 'f2': ('葵井', '2000-07-01', '', 1, 6)}
JS = ("const HS=" + repr({k: list(v) for k, v in H.items()}).replace("'", '"') + ";"
      "const ldGo=()=>{const k=HS[location.hash.slice(1)]?location.hash.slice(1):'h1',[n,bd,se,i,j]=HS[k];window.__FL=[];"
      "town=makeTown('one',n,bd);if(se)town.season=se;town.time='昼';town.lay=layout(town);apply(town);R3.build(town);"
      "const wait=()=>{if(R3.busy)return setTimeout(wait,200);R3.rvStop();const f=window.__FL.find(f=>f.i===i&&f.j===j);if(!f)return;window.__lv(f)};wait()};"
      "{const o=$('opw');if(o)o.remove();const F=$('fig');F.classList.remove('pre');F.appendChild($('stage'))}"
      "addEventListener('hashchange',ldGo);setTimeout(ldGo,50);")
LOOK = ("window.__lv=f=>{const tx=f.b?1:0,tz=f.a?1:0,um=(f.uTop+f.uF)/2,L=(w,u,y)=>world.localToWorld(new THREE.Vector3(f.x0+f.a*w+tx*u,y,f.z0+f.b*w+tz*u));"
        "world.updateMatrixWorld(true);window.__noLift=1;controls.autoRotate=false;rotLeft=0;zoomTo=null;controls.minDistance=.3;"
        "controls.target.copy(L(.4,um,f.ty+.02));camera.position.copy(L(1.75,um-.55*f.sg,f.ty+.85));controls.update()};")
CSS = ("<style>.wrap>:not(#fig):not(.foot){display:none!important}"
       "#fig{position:fixed!important;inset:0 0 30px 0!important;width:auto!important;height:auto!important;max-width:none!important;border-radius:0!important;margin:0!important}"
       "#fig>:not(#stage){display:none!important}#stage{position:absolute!important;inset:0!important}"
       ".foot{position:fixed;left:0;right:0;bottom:0;height:30px;margin:0!important;display:flex;align-items:center;justify-content:center;font-size:12px}</style></head>")


def page(t):
    def rep(a, b):
        nonlocal t
        if t.count(a) != 1:
            sys.exit('anchor x%d: %s' % (t.count(a), a[:60]))
        t = t.replace(a, b)
    rep("st=Lr/ns;if(skip)return;", "st=Lr/ns;if(skip)return;if(SR.mid)(window.__FL=window.__FL||[]).push({i:c.i,j:c.j,a,b,sg,uTop,uF,x0,z0,ty});")
    rep("/* when zoomed in, look at the town rather than the rock below it */\n    {", "/* when zoomed in, look at the town rather than the rock below it */\n    if(!window.__noLift){")
    rep("  R3.spin=v=>{controls.autoRotate=v};", "  R3.spin=v=>{controls.autoRotate=v};" + LOOK)
    rep("renderSaved();setMode('one');", "renderSaved();setMode('one');" + JS)
    rep("}else play()};introPlay(IH);", "}else play()};")
    rep("\nintroDemo();\n", "\n")
    rep("</head>", CSS)
    return t


for v in (0, 1, 2):
    if v:
        tmp = D / '_fix.html'
        subprocess.run([sys.executable, str(D.parent / 'fix_landing.py'), '--variant', str(v), '--src', str(ORIG), '-o', str(tmp)], check=True, capture_output=True)
        t = tmp.read_text()
        tmp.unlink()
    else:
        t = src
    (D / f'v{v}.html').write_text(page(t))
    print('v%d' % v, len(t))
