#!/usr/bin/env python3
"""fix_lampdisc.py - the street lamp's light floats beside its head (later_list 263 / 267, user 503).

The street lamp (MODELS.lamp: a post with an arm, its lens in the underside of the head at the arm's end) is placed by
inst('lamp',lx,ty,lz,3pi/4,hs), but its lit bulb, its glow and its pool on the ground are put at a fixed (lx+.12, ty+.56, lz+.12).
The model is centred on its own box, so with the turn and the scale (hs ~ .65) its lens is at (lx+.046, ty+.583, lz+.046) and the
post at (lx-.046, lz-.046): the bulb and the glow sit about .1 out past the lens, beyond the end of the head and a little below it.
At dusk and night a round ball of light hangs in the air on its own, nearly twice as far from the post as the head.
Here the bulb, the glow and the pool go to the model's own lens (read from the model, so it holds if the model changes): the bulb is
a small sphere the width of the lens, half inside the head, and the glow is centred in it. The glow keeps its size, and eyeGlow
(fix_lampglow.py) still moves it toward the eye.
One place in the code; it fixes every street lamp in every town. Apply after fix_lampglow.py.

usage: fix_lampdisc.py [--src index.html] [-o out.html] [--check]
"""
import argparse, hashlib, pathlib, sys
MAIN = pathlib.Path('/home/user/name-town/index.html').resolve()
REPS = [
    ("const hx=lx+.12,hz=lz+.12,hy=ty+.58;",
     "/* [lampdisc] the light sits in the model's own lens (the lit part, in the underside of the head at the arm's end), turned and scaled as the lamp is; "
     "a fixed (.12,.56,.12) put it about .1 out past the head, a ball of light hanging in the air on its own */"
     "const hp=(MODELS.lamp.lens||(MODELS.lamp.lens=(p=>{p.g.computeBoundingBox();const b=p.g.boundingBox.clone().applyMatrix4(p.mx);return b.getCenter(new THREE.Vector3()).setY(b.min.y)})"
     "(MODELS.lamp.parts.find(p=>p.m.emissive&&p.m.emissive.getHex())))).clone().applyAxisAngle(new THREE.Vector3(0,1,0),3*Math.PI/4).multiplyScalar(hs),"
     "hx=lx+hp.x,hz=lz+hp.z,hy=ty+hp.y;"),
    ("rvAs(RVLB,()=>put(TR(SPH(.035,16,10),hx,hy-.02,hz),winLit,Object.assign({},emis,{flatShading:false})));eyeGlow(glow(hx,hy-.02,hz,.7));",
     "rvAs(RVLB,()=>put(TR(SPH(.02,16,10),hx,hy,hz),winLit,Object.assign({},emis,{flatShading:false})));eyeGlow(glow(hx,hy,hz,.7));"),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', default=str(MAIN))
    ap.add_argument('-o', '--out')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    src = pathlib.Path(a.src).read_text(encoding='utf8')
    print('src', a.src, 'md5', hashlib.md5(src.encode()).hexdigest())
    ok = True
    for old, _ in REPS:
        n = src.count(old)
        if n != 1:
            print(f'anchor x{n}: {old[:80]!r}')
            ok = False
    if '[lampdisc]' in src:
        print('already applied')
        ok = False
    if not ok:
        sys.exit(1)
    if a.check:
        print('check ok', len(REPS), 'anchors')
        return
    if not a.out:
        sys.exit('need -o')
    out = pathlib.Path(a.out).resolve()
    if out == MAIN or MAIN.parent == out.parent or MAIN.parent in out.parents:
        sys.exit('refusing to write into /home/user/name-town')
    for old, new in REPS:
        src = src.replace(old, new)
    out.write_text(src, encoding='utf8')
    print('wrote', out, 'md5', hashlib.md5(src.encode()).hexdigest())


main()
