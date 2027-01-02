#!/usr/bin/env python3
"""fix_lampglow.py - the street lamp's light hangs under its own head.

The street lamp (MODELS.lamp, an arm reaching out from the post) is placed by inst('lamp',lx,ty,lz,3pi/4,hs),
but its lit globe, glow and pool were put at a fixed (lx+.12, ty+.56, lz+.12): about 10 cm (scene units) past
the end of the scaled arm and below it, so at dusk/night a round ball floats beside every street lamp.
This puts the light where the model's head is (.1 along the arm from the model's centre, lens underside at
.893 of its height, turned 3pi/4, scaled by hs) and drops the loose ball: the model's own lens (flush in the head's underside) is lit instead, with a smaller glow centred in it.
One place in the code; it fixes every street lamp in every town.

usage: fix_lampglow.py [--src index.html] [-o out.html] [--check]
"""
import argparse, hashlib, pathlib, sys
MAIN = pathlib.Path('/home/user/name-town/index.html').resolve()
REPS = [(
"const hx=lx+.12,hz=lz+.12,hy=ty+.58;\n        if(lit){put(TR(SPH(.035,16,10),hx,hy-.02,hz),winLit,Object.assign({},emis,{flatShading:false}));glow(hx,hy-.02,hz,.7);pool(hx,ty,hz,1.5)}}",
"/* the lamp head: the model's head sits .1 out from its centre along the arm (-x); its lens spans .893-.903 of the model's height, the housing's underside .9 (the lens is let 2 mm up into it). Turned 3pi/4 and scaled by hs, the light is the model's own lens, lit at dusk and night (its material is the street lamp's alone), and the glow sits in it */const ha=.1*hs*Math.SQRT1_2,hx=lx+ha,hz=lz+ha,hy=ty+.898*hs;MODELS.lamp.parts.forEach(p=>{if(p.m.emissive.getHex())p.m.emissiveIntensity=lit?(night?2.4:1.6):.4});\n        if(lit){glow(hx,hy,hz,.5);pool(hx,ty,hz,1.5)}}"),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', default=str(MAIN))
    ap.add_argument('-o', '--out')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    src = pathlib.Path(a.src).read_text()
    print('src', a.src, 'md5', hashlib.md5(src.encode()).hexdigest())
    ok = True
    for old, _ in REPS:
        n = src.count(old)
        if n != 1:
            print(f'anchor x{n}: {old[:70]!r}')
            ok = False
    if not ok:
        sys.exit(1)
    if a.check:
        print('check ok')
        return
    if not a.out:
        sys.exit('need -o')
    out = pathlib.Path(a.out).resolve()
    if out == MAIN or MAIN.parent == out.parent or MAIN.parent in out.parents:
        sys.exit('refusing to write into /home/user/name-town')
    for old, new in REPS:
        src = src.replace(old, new)
    out.write_text(src)
    print('wrote', out, 'md5', hashlib.md5(src.encode()).hexdigest())


main()
