#!/usr/bin/env python3
"""[aptdoor] flicker right above an apartment's front door (アパート, 大通りぞい): 「個々の部分がちらついている」.

Cause (found with a nudged-camera flicker scan and a coplanar scan round the door):
  1. the door's light surround (trim) is .02 deep, .006 out from the wall, up to .38 above the plinth; an apartment's floor band between
     storeys is .02 deep, .006 out too, from fh-.02 (.34) to .375. Their fronts are one plane and overlap for 3.5 cm right above the door,
     the trim's pale colour and the band's grey fighting there.
  2. the door light's glazing bars end exactly where the glass ends (sides, top and bottom share planes: glass blue / door colour), and the
     brass knob's underside lies in the plane of the rail's underside and its side 1.5 mm from the rail's end.
Fix: on an apartment of more than one storey the trim stops where the floor band begins (fh-.02), so the two only meet along an edge;
the glazing bars reach 3 mm past the glass at each end, into the leaf; the knob sits 3 mm higher and 2 mm further out. Houses (no floor band) keep their .38 trim.

  python3 fix_aptdoor.py -o OUT [--src index.html]   write the patched app (never under the main app folder)
  python3 fix_aptdoor.py --check [--src index.html]  only verify that every anchor is found exactly once; writes nothing
"""
import argparse, hashlib, os, sys

MAIN_DIR = os.path.realpath('/home/user/name-town')
D = os.path.dirname(os.path.abspath(__file__))

REPS = [
    ("B(.26,Math.min(.38,h-.008),.02,u,.006,y0,trim);",
     "B(.26,Math.min(o.apt&&o.fl>1?fh-.02:.38,h-.008),.02,u,.006,y0,trim);/* on a flat the surround stops where the floor band begins (their fronts are one plane) */"),
    ("B(.11,.008,.016,u,.024,y0+.2,dc);B(.008,.075,.016,u,.024,y0+.165,dc);",
     "B(.116,.008,.016,u,.024,y0+.2,dc);B(.008,.081,.016,u,.024,y0+.162,dc);"),
    ("B(.016,.016,.02,u+.058,.03,y0+.13,'#d8b45a'",
     "B(.016,.016,.02,u+.06,.03,y0+.133,'#d8b45a'"),
]


def apply(h):
    for a, b in REPS:
        n = h.count(a)
        if n != 1:
            sys.exit(f'anchor x{n}: {a[:90]!r}')
        h = h.replace(a, b)
    return h


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--src', default=os.path.join(D, 'index_orig.html'))
    ap.add_argument('-o', '--out')
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    print('src md5', hashlib.md5(src.encode()).hexdigest())
    if a.check:
        apply(src)
        print('check ok: every anchor found exactly once')
        return
    if not a.out:
        sys.exit('need -o OUT (or --check)')
    out = os.path.realpath(a.out)
    if out == MAIN_DIR or out.startswith(MAIN_DIR + os.sep):
        sys.exit('refusing to write under the main app folder')
    h = apply(src)
    open(a.out, 'w', encoding='utf-8').write(h)
    print('->', a.out, hashlib.md5(h.encode()).hexdigest())


if __name__ == '__main__':
    main()
