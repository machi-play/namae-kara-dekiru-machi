#!/usr/bin/env python3
"""fix_lampcap.py - the cap on the 展望タワー plaza's lantern lamps.

Now: a 4-sided cone (CylinderGeometry with 4 segments) on the square top plate. A 4-segment cylinder has its
corners on the axes, so the pyramid stands turned 45 deg to the square lantern: seen obliquely its corners stick
out past the plate's edges and its ridges cross the plate's sides.
  --variant 1  宝形 cap: a low square hipped cap lined up with the lantern, with a small eave past the plate and a
               宝珠 knob on top (after Japanese 行灯型/灯籠型 street lights on shrine approaches and old-town streets)
  --variant 2  flat cap: a broad thin square lid with a rim over the plate, a low square crown and a ball finial
               (after European square post-top lanterns with a flat lid)
usage: fix_lampcap.py --variant N [--src index.html] [-o out.html] [--check]
"""
import argparse, hashlib, pathlib, sys
MAIN = pathlib.Path('/home/user/name-town/index.html').resolve()
OLD = "B(.056,.012,.056,'#33373d',px,.46,pz);CY(0,.03,.025,4,'#33373d',px,.472,pz);"
NEW = {
    1: "B(.056,.012,.056,'#33373d',px,.46,pz);/* a 宝形 cap lined up with the square lantern (a 4-segment cylinder turned 45 deg), a small eave past the plate, a 宝珠 on top */add(new THREE.CylinderGeometry(.007,.047,.024,4).rotateY(Math.PI/4),'#33373d',px,.471+.012,pz);add(new THREE.SphereGeometry(.008,12,8),'#33373d',px,.5,pz,{flatShading:false});",
    2: "B(.056,.012,.056,'#33373d',px,.46,pz);/* a flat lid with a rim past the plate, a low square crown and a ball finial */B(.07,.008,.07,'#33373d',px,.468,pz);B(.036,.012,.036,'#33373d',px,.475,pz);add(new THREE.SphereGeometry(.007,12,8),'#33373d',px,.492,pz,{flatShading:false});",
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
