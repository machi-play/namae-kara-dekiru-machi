#!/usr/bin/env python3
"""[parktrunk] winter trees of the 公園 landmark (and the library's garden): the trunk runs up into the crown.

  python3 fix_parktrunk.py --variant N -o OUT [--src index.html]   write the patched app to OUT (never the main app)
  python3 fix_parktrunk.py --check [--src index.html]              only verify that every anchor is found exactly once; writes nothing

  --variant 0  the app unchanged (現在)
  --variant 1  the winter evergreen (クスノキ・シイ) template's trunk goes on up into the crown (it stopped at .24 under a crown whose
               lowest point is about .27-.30, so a gap showed under the crown). This is the one evergreen template every winter tree uses.
               With it, the sliding beds of the slides (the 公園's double chute, the 児童公園 lot's chute) keep no snow
  --variant 2  as 1, and the park's and the library's round trees (pink in spring, green in summer, orange in autumn: cherries) stand bare
               in winter in the cherry's own form, like the other cherries of the town (the turn-taking of the other landmarks' trees is kept)

Every replacement is exact-once. No random draw changes (the template's own draws are the same, in the same order), so every town lays out as before.
"""
import argparse, os, sys

MAIN = '/home/user/name-town/index.html'

A_TRUNK = "add('#6b5446',{},seg(new V3(),new V3(0,.24,0),.042,.032,6));"
B_TRUNK = "add('#6b5446',{},seg(new V3(),new V3(0,.35,0),.042,.026,6))/* [parktrunk] up into the crown, whose lowest point is about .27-.30 */;"
A_PARK = "if(winter){const tm=WT.grp(null,Math.abs(Math.round(x*97+z*31)),h*1.2,.35,'park');"
B_PARK = "if(winter){/* [parktrunk] the park's cherries stand bare in winter (the other landmarks' trees keep their turns) */WT.yc++;const tm=WT.grp('#f38db3',Math.abs(Math.round(x*97+z*31)),h*1.2,.35,'park');"
A_LIB = "if(winter){const H=h*.45+r*1.75,tm=WT.grp(null,Math.abs(Math.round(x*97+z*31)),H,r/H,'park');"
B_LIB = "if(winter){/* [parktrunk] the library garden's cherries stand bare in winter (the cherry's first form, as the park's: turned apart, not two of its other forms whose twigs share a face) */WT.yc++;const H=h*.45+r*1.75,tm=WT.grp('#f38db3',4*Math.abs(Math.round(x*97+z*31)),H,r/H,'park');"

# the slides' sliding beds keep no snow (people slide on them; rails, ladder, deck keep theirs): the 公園's yellow double chute ...
A_PSL = "const bt=add(new THREE.BoxGeometry(.19,.016,L+.008),PC.yel,sx,cy,cz,{},true);bt.rotation.x=th;"
B_PSL = "const bt=add(new THREE.BoxGeometry(.19,.016,L+.008),PC.yel,sx,cy,cz,{},true);bt.rotation.x=th;/* [parktrunk] the bed keeps no snow */bt.userData.nosnow=1;"
# ... and the 児童公園 lot's chute: its bed leaves the town's colour batches for a mesh of its own in a no-snow group (as benches, benchG)
A_LSL = "ch(.06,.008,0,.004,'#f2c230');"
B_LSL = "{/* [parktrunk] the bed keeps no snow: a mesh of its own (benchG) */const m=new THREE.Mesh(at(new THREE.BoxGeometry(.06,.008,L).rotateX(a).translate(0,.004,0),S,(.13+g)/2,T+.035+.11),mat('#f2c230'));m.receiveShadow=true;benchG(world).add(m)}"

ANCHORS = (('trunk', A_TRUNK, B_TRUNK), ('park', A_PARK, B_PARK), ('library', A_LIB, B_LIB), ('pslide', A_PSL, B_PSL), ('lslide', A_LSL, B_LSL))
VARIANTS = (0, 1, 2)


def edits(v):
    if v == 0:
        return []
    out = [(A_TRUNK, B_TRUNK), (A_PSL, B_PSL), (A_LSL, B_LSL)]
    if v == 2:
        out += [(A_PARK, B_PARK), (A_LIB, B_LIB)]
    return out


def apply(src, reps):
    for a, b in reps:
        n = src.count(a)
        if n != 1:
            raise SystemExit('anchor found %d times (need exactly 1): %r' % (n, a[:100]))
        src = src.replace(a, b)
    return src


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=VARIANTS)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('-o', dest='out')
    ap.add_argument('--src', default=MAIN)
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    if a.check:
        bad = 0
        for name, anc, _ in ANCHORS:
            n = src.count(anc)
            print('%-8s %d' % (name, n))
            bad |= n != 1
        if bad:
            sys.exit(1)
        print('ok: all anchors exact-once in', a.src)
        return
    if a.variant is None:
        ap.error('--variant N or --check')
    if not a.out:
        ap.error('-o OUT is required')
    if os.path.realpath(a.out).startswith('/home/user/name-town/'):
        raise SystemExit('refusing to write the main app: ' + a.out)
    out = apply(src, edits(a.variant))
    if out.count('\n') != src.count('\n'):
        raise SystemExit('line count changed')
    open(a.out, 'w', encoding='utf-8').write(out)
    print('variant', a.variant, '->', a.out, len(out))


if __name__ == '__main__':
    main()
