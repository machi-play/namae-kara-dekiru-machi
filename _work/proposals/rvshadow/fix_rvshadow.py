#!/usr/bin/env python3
"""[rvshadow] The making-of reveal (the town coming down piece by piece) is heavy on some machines. Both sun shadow
maps (the whole island's and the near one, 2048 each) are drawn again every frame, with every piece in them.
  --small   while the reveal runs, small things cast no shadow: the figures, the instanced flowers, and every piece
            lower than .1 (2 m). They cast again the moment the town has landed (land puts castShadow back).
  --skip N  while the reveal runs, the shadow maps are drawn again only every Nth frame (and on its first frame);
            every frame again once the town has landed.
Either or both. No random draw is involved; the finished town is unchanged.
Usage: fix_rvshadow.py --src IN (--check | -o OUT) [--small] [--skip N]"""
import argparse, os, sys
SMALL = [
    ("return {W,kids,wholes,temps,srcs,hid,isave,units,iu,pops,",
     "/* [rvshadow] during the reveal small things cast no shadow (figures, flowers, pieces under .1 high); nosh: those to cast again on landing */"
     "const nosh=[],shOff=o=>o.traverse(m=>{if(m.isMesh&&m.castShadow){m.castShadow=false;nosh.push(m)}}),shB3=new THREE.Box3();"
     "units.forEach(u=>{if(u.pp)shOff(u.pv);else{shB3.setFromObject(u.pv);if(shB3.max.y-shB3.min.y<.1)shOff(u.pv)}});pops.forEach(p=>{if(p.o.userData.person)shOff(p.o)});isave.forEach(([im])=>{if(im.userData.fl)shOff(im)});\n"
     "     return {nosh,W,kids,wholes,temps,srcs,hid,isave,units,iu,pops,"),
    ("M.pops.forEach(p=>p.o.scale.copy(p.s))};", "M.pops.forEach(p=>p.o.scale.copy(p.s));/* [rvshadow] */M.nosh.forEach(m=>{m.castShadow=true})};"),
]
def skip(n):
    return [
        ("R3.rvTick=()=>{if(!RV)return;const now=performance.now()",
         "R3.rvTick=()=>{/* [rvshadow] during the reveal the shadow maps are drawn again every %dth frame only */renderer.shadowMap.autoUpdate=!RV;if(!RV)return;renderer.shadowMap.needsUpdate=(RV.fc=(RV.fc|0)+1)%%%d===1;const now=performance.now()" % (n, n)),
        ("const r=RV;RV=null;land(r.M);upAt=performance.now();r.done&&r.done()};", "const r=RV;RV=null;land(r.M);renderer.shadowMap.autoUpdate=true;upAt=performance.now();r.done&&r.done()};"),
    ]
def main():
    p = argparse.ArgumentParser(); p.add_argument('--src', required=True); p.add_argument('--check', action='store_true'); p.add_argument('-o')
    p.add_argument('--small', action='store_true'); p.add_argument('--skip', type=int, default=0)
    a = p.parse_args(); t = open(a.src, encoding='utf-8').read()
    E = (SMALL if a.small or a.check else []) + (skip(a.skip or 3) if a.skip or a.check else [])
    for o, n in E:
        if t.count(o) != 1: sys.exit('anchor x%d: %s' % (t.count(o), o[:60]))
        t = t.replace(o, n)
    if a.check: print('ok'); return
    if not E: sys.exit('give --small and/or --skip N')
    if os.path.abspath(a.o).startswith('/home/user/name-town'): sys.exit('refuse')
    open(a.o, 'w', encoding='utf-8').write(t); print('ok')
main()
