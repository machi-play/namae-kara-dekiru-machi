#!/usr/bin/env python3
"""[fuji] 藤棚 (wisteria trellis), rebased onto main after Merge14 (plots v5) and the 桃 redesign. Main md5 at rebase: 19dc9ccb2f3d6775565aba169a4ab23f.

  python3 fix_fuji_v2.py --src index.html -o OUT.html   write the patched app to OUT (never into the main app's folder)
  python3 fix_fuji_v2.py --check [--src index.html]     only verify that every anchor is found exactly once; writes nothing

What it does (the design the user approved: fix_fuji.py variant 4's trellis and colours, variant 6's plain-lawn plots):
  - a 藤 town's 一面 field becomes the wooden 藤棚 of fix_fuji.py v4: posts, beams, a bamboo lattice .3 high, one twisted trunk a plot spreading four
    branches over the lattice, racemes hanging through its holes and sprays of fresh leaves on top;
  - colours as v4: of the town's field plots one in five white 白藤, as many pale pink うす紅藤, the rest purple ノダフジ, scattered by a hash of their place
    (under four plots all purple);
  - the flower plots outside the field: nothing to do. Since plots v5 (Merge14) every plot outside the 3x3 field is lawn in every town, which is what
    v6 asked for, so v6's plot edits (PLOTB, the thinning list) are gone, as is the flowerK wisteria sapling they removed;
  - FLC.fuji (the old lilac stars) goes: the field was its only user.
A 藤 town is always spring (FSEA fuji:'春'; a name that names another season gets that season's flower instead), so the trellis has no other season.
The JavaScript is fuji_body.py's, unchanged (fjk(4), RAC, SPRAY, TRELLIS, FIELD); the old script fix_fuji.py is kept for reference.
Nothing new draws from the town's random stream, so every town lays out as before. Independent of the 桃 field (momoField): each has its own branch.
"""
import argparse, hashlib, os, sys

D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
import fuji_body as J

MAIN = os.path.realpath('/home/user/name-town/index.html')

A_FIELD = "    function fieldRows(x0,ty,z0,fk,sd,cc){"
A_COL = "fuji:['#a98be6','#c3a8f2'],"


def edits():
    return [(A_COL, ''),
            (A_FIELD, J.fjk(4) + J.RAC + J.SPRAY + J.trellis('v4') + A_FIELD + J.FIELD.format(G=""))]


def apply(src, reps):
    for a, b in reps:
        n = src.count(a)
        if n != 1:
            raise SystemExit(f'anchor found {n} times (must be exactly once): {a[:90]!r}')
        src = src.replace(a, b)
    return src


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--src', default=MAIN)
    ap.add_argument('-o', '--out')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    print('source', a.src, 'md5', hashlib.md5(src.encode('utf-8')).hexdigest())
    if a.check:
        apply(src, edits())
        print('check ok: every anchor found exactly once')
        return
    if not a.out:
        raise SystemExit('give -o OUT (or --check)')
    o = os.path.realpath(a.out)
    if o == MAIN or o.startswith(os.path.dirname(MAIN) + os.sep):
        raise SystemExit('refusing to write into the main app folder: ' + a.out)
    out = apply(src, edits())
    open(a.out, 'w', encoding='utf-8').write(out)
    print('written to', a.out, 'md5', hashlib.md5(out.encode('utf-8')).hexdigest())


if __name__ == '__main__':
    main()
