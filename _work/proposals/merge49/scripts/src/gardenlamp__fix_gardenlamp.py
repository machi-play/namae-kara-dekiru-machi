#!/usr/bin/env python3
"""fix_gardenlamp.py - the lamps along the 温泉街 (onsen) footbath path.

Now: a thin wooden post with a large white egg (a sphere stretched 1.3x upward) stuck straight on its top.
There is no fitting between them, so it reads as an egg on a stick.
  --variant 1  園路灯: a smaller round frosted globe on a dark collar (口金) at the post top, with a small dark cap
               and knob (after the globe post lights on Japanese spa-town promenades and park paths)
  --variant 2  行灯: a square paper lantern in a dark wooden frame on a base plate, under a low hipped roof with a
               knob (after the andon lights along 銀山温泉 / 城崎温泉 streets)
Each head sits centred on the post and joined to it with no gap; the glow stays centred in the light.
usage: fix_gardenlamp.py --variant N [--src index.html] [-o out.html] [--check]
"""
import argparse, hashlib, pathlib, sys
MAIN = pathlib.Path('/home/user/name-town/index.html').resolve()
OLD = "CY(.01,.01,.22,6,wd,px,.03,pz);const m=add(SPH(.035,10,8).scale(1,1.3,1),lit?winLit:'#fff1d6',px,.27,pz,lit?emis:{});if(lit){const sp=new THREE.Sprite(glowMat);sp.position.set(px,.27,pz);sp.scale.setScalar(.35);g.add(sp)}"
NEW = {
    1: "/* a path light: a frosted globe on a dark collar at the post's top, a small cap and knob over it */CY(.01,.01,.2,6,wd,px,.03,pz);CY(.016,.012,.014,12,'#3b3f46',px,.226,pz,{flatShading:false});add(SPH(.03,16,12),lit?winLit:'#fff6e4',px,.266,pz,lit?emis:{flatShading:false});CY(.011,.015,.008,12,'#3b3f46',px,.292,pz,{flatShading:false});add(SPH(.005,10,8),'#3b3f46',px,.302,pz,{flatShading:false});if(lit){const sp=new THREE.Sprite(glowMat);sp.position.set(px,.266,pz);sp.scale.setScalar(.3);g.add(sp)}",
    2: "/* an andon: a paper box in a dark wooden frame on a base plate, a low hipped roof and knob over it (the paper is a lamp, never switched off with the windows) */CY(.01,.01,.2,6,wd,px,.03,pz);B(.056,.01,.056,wd,px,.226,pz);B(.044,.06,.044,lit?winLit:'#fff6e4',px,.234,pz,lit?Object.assign({},emis,{name:'lamp'}):{});[[-1,-1],[-1,1],[1,-1],[1,1]].forEach(([a,b])=>B(.006,.06,.006,wd,px+a*.022,.234,pz+b*.022));B(.056,.008,.056,wd,px,.292,pz);add(new THREE.CylinderGeometry(.006,.044,.022,4).rotateY(Math.PI/4),wd,px,.299+.011,pz);add(SPH(.006,10,8),wd,px,.323,pz,{flatShading:false});if(lit){const sp=new THREE.Sprite(glowMat);sp.position.set(px,.264,pz);sp.scale.setScalar(.3);g.add(sp)}",
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', default=str(MAIN))
    ap.add_argument('-o', '--out')
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--variant', type=int, default=1, choices=sorted(NEW))
    a = ap.parse_args()
    src = pathlib.Path(a.src).read_text()
    print('src', a.src, 'md5', hashlib.md5(src.encode()).hexdigest())
    n = src.count(OLD)
    if n != 1:
        sys.exit(f'anchor x{n}: {OLD[:70]!r}')
    if a.check:
        print('check ok')
        return
    if not a.out:
        sys.exit('need -o')
    out = pathlib.Path(a.out).resolve()
    if out == MAIN or MAIN.parent == out.parent or MAIN.parent in out.parents:
        sys.exit('refusing to write into /home/user/name-town')
    src = src.replace(OLD, NEW[a.variant])
    out.write_text(src)
    print('wrote', out, 'variant', a.variant, 'md5', hashlib.md5(src.encode()).hexdigest())


main()
