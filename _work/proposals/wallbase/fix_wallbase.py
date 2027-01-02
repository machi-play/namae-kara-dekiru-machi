#!/usr/bin/env python3
"""[wallbase] the white walls beside the temple gate flicker at their bottom corners (later 185; the user's town 悟, April).

Cause (main, k==='temple', the gate):
    B(.36,.19,.05,wall,s*.48,T6,gz);B(.36,.012,.052,stone2,s*.48,T6,gz);
The grey footing stone is exactly as long as the white wall (.36) and only 1 mm proud of its faces (.052 vs .05), so for the
lowest 12 mm both end faces lie in the same plane and the long faces 1 mm apart: the grey and the white fight at the
wall's foot, worst at the corners (coplanar tool: 24 vertical overlaps at y = T6..T6+.012 on line 'B(.36,.19,.05,wall').

  python3 fix_wallbase.py --check --src IN.html                     verify the anchor (exactly once); writes nothing
  python3 fix_wallbase.py --variant N --src IN.html -o OUT.html     write the patched app (refuses to write into /home/user/name-town/)

  --variant 0  the app unchanged (現在)
  --variant 1  根石を出す: the footing stone 4 mm proud of the wall's outer end and of both faces (.36 x .012 x .058, set 4 mm outwards),
               like the stone kerb under a 築地塀
  --variant 2  石の基壇に載せる: a taller, wider stone base (.37 x .03 x .07, from the gate's stone out) and the white wall standing on it (its top unchanged),
               after temple 土塀 on a dressed stone base (e.g. 京都の寺院の築地塀)
"""
import argparse, hashlib, os, sys

MAIN_DIR = os.path.realpath('/home/user/name-town')
OLD = "B(.36,.19,.05,wall,s*.48,T6,gz);B(.36,.012,.052,stone2,s*.48,T6,gz);"
NEW = {
    1: "/* the footing stone stands 4 mm proud of the wall's outer end and faces (its inner end 4 mm short of the gate's stone), so no faces coincide */B(.36,.19,.05,wall,s*.48,T6,gz);B(.36,.012,.058,stone2,s*.484,T6,gz);",
    2: "/* the wall stands on a low dressed stone base, from the gate's stone out to 1 cm past the wall's end and 1 cm proud of its faces */B(.36,.16,.05,wall,s*.48,T6+.03,gz);B(.37,.03,.07,stone2,s*.485,T6,gz);",
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=[0, 1, 2])
    ap.add_argument('--src', required=True)
    ap.add_argument('-o')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    t = open(a.src, encoding='utf-8').read()
    print('source md5', hashlib.md5(t.encode('utf-8')).hexdigest())
    n = t.count(OLD)
    if n != 1:
        sys.exit('anchor x%d: %s' % (n, OLD))
    if a.check:
        print('check ok: 1 anchor, exactly once')
        return
    if a.variant is None or not a.o:
        ap.error('--variant and -o are required unless --check')
    o = os.path.realpath(a.o)
    if o == MAIN_DIR or o.startswith(MAIN_DIR + os.sep):
        sys.exit('refusing to write into /home/user/name-town/: ' + a.o)
    if a.variant:
        t = t.replace(OLD, NEW[a.variant])
    open(a.o, 'w', encoding='utf-8').write(t)
    print('variant %d written to %s' % (a.variant, a.o))


if __name__ == '__main__':
    main()
