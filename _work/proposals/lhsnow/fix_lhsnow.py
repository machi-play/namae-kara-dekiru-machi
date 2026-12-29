#!/usr/bin/env python3
"""lhsnow: the lighthouse's lantern roof (and every other part marked to keep no snow) stays bare in winter, in every town made, not only the first.

Why it was snowed: the lantern roof is marked userData.nosnow, so applySnow() gives it an unpatched copy of its material
(NOSN). But mat() hands out one cached material per colour for the whole session, and the roof shares '#e04848' with the
tower's red bands, which do take snow. Once a band has been patched (patchSnow sets an own onBeforeCompile on the shared
material) snowOK() rejects that material ("it has a shader of its own"), so for every later mesh with that material, the
marked roof included, applySnow() returned the patched, snowed material as it was. This happened in every town after the
first one of a session (the first only by traversal luck), and to any marked part whose colour a snowed part shares.

The fix: a material that patchSnow itself patched (SNP) still counts as snow-capable, so a marked mesh gets its clean
copy again. Nothing else changes: the roof still stands in the top-down height map, so it keeps sheltering the inner
gallery floor below it from snow; the glass's walls are vertical and never took snow; the gallery floor's outer ring,
the plinth and the vestibule roof keep their snow.

  --variant N  0 leaves the file unchanged; 1 (default) the fix
  --check      only verify that every anchor occurs exactly once (nothing written)
  --src SRC    the app file to read (required)
  -o DST       where to write (required; never into the main app's folder)

usage: python3 fix_lhsnow.py --src SRC -o DST [--variant 1]   |   python3 fix_lhsnow.py --src SRC --check
Every replacement must match exactly once or nothing is written.
"""
import sys, os

MAIN_DIR = '/home/user/name-town'
REPS = [
    ("const one=m=>{if(!snowOK(m))return m;if(ns){",
     "const one=m=>{/* a material patched here for snow (SNP) has an onBeforeCompile of its own but is still one of ours: a part marked to keep no snow still gets its clean copy (cached materials are shared between parts and across towns) */if(!SNP.has(m)&&!snowOK(m))return m;if(ns){"),
]


def main(a):
    src = dst = None
    var = 1
    check = False
    i = 0
    while i < len(a):
        x = a[i]
        if x == '--src': src = a[i + 1]; i += 2
        elif x == '-o': dst = a[i + 1]; i += 2
        elif x == '--variant': var = int(a[i + 1]); i += 2
        elif x == '--check': check = True; i += 1
        else: sys.exit('unknown argument: ' + x)
    if not src:
        sys.exit('--src is required')
    if var not in (0, 1):
        sys.exit('--variant must be 0 or 1')
    t0 = open(src, encoding='utf-8').read()
    bad = [(o[:70], t0.count(o)) for o, _ in REPS if t0.count(o) != 1]
    if bad:
        for o, c in bad:
            print('anchor x%d: %s' % (c, o))
        sys.exit(1)
    if check:
        print('check ok: %d anchor(s), each exactly once' % len(REPS))
        return
    if not dst:
        sys.exit('-o is required')
    rd = os.path.realpath(dst)
    if rd == os.path.realpath(MAIN_DIR) or rd.startswith(os.path.realpath(MAIN_DIR) + os.sep):
        sys.exit('refusing to write into the main app folder ' + MAIN_DIR)
    t = t0
    if var == 1:
        for o, n in REPS:
            t = t.replace(o, n)
    assert t.count('\n') == t0.count('\n')
    open(dst, 'w', encoding='utf-8').write(t)
    print('wrote', dst, 'variant', var)


if __name__ == '__main__':
    main(sys.argv[1:])
