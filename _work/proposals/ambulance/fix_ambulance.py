#!/usr/bin/env python3
"""[ambulance] patch for the hospital landmark: the ambulance parked at the 救急入口, in one of four designs after real Japanese ambulances.

  python3 fix_ambulance.py --variant N --src IN.html -o OUT.html   write the patched app to OUT (OUT must not be the main app)
  python3 fix_ambulance.py --check [--src IN.html]                  only verify that the anchor is found exactly once; writes nothing

  --variant 1  高規格救急車（トヨタ ハイメディック型）: high roof, red light bar, red band + orange line, sliding door, rear double doors
  --variant 2  2B型救急車（標準ルーフのハイエース救急車）: lower roof, two red rotating beacons, red band, 救急 on frosted windows, tailgate
  --variant 3  新しい高規格救急車: slim LED bar, bumper flashers, star of life on the sides and roof, red-and-white rear chevrons
  --variant 4  昭和の救急車（クラウン／セドリック救急車）: low wagon, long bonnet, one rotating beacon, fender mirrors, chrome bumpers

Only the ambulance's model changes: its group (amb, where it stands) is outside the anchor, so this stacks on the hospital-layout patch
(hospnoloop), which edits the group's line before the anchor. Every variant keeps the model inside its old footprint (x ±.08, z -.135..+.17,
under .19 high); its back stays 6 mm clear of the 救急入口's glass (the current one reaches 12 mm into the door frame).
Nothing here draws from the town's random stream, so every town lays out as before.
"""
import argparse, os, sys

D = os.path.dirname(os.path.abspath(__file__))
MAIN = '/home/user/name-town/index.html'
# the ambulance's model: from its box helper to the night flash of its light bar (the group line before it is left alone)
A_AMB = open(os.path.join(D, 'src', 'anchor_amb.txt'), encoding='utf-8').read()
VARIANTS = [1, 2, 3, 4]


def new_code(v):
    r = lambda f: open(os.path.join(D, 'src', f), encoding='utf-8').read()
    return r('common.js') + r('v%d.js' % v) + r('end.js')


def edits(v):
    return [(A_AMB, new_code(v))]


def apply(src, v):
    for a, b in edits(v):
        n = src.count(a)
        if n != 1:
            raise SystemExit('anchor found %d times (need exactly 1): %r' % (n, a[:100]))
        src = src.replace(a, b)
    return src


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=VARIANTS)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--src', default=MAIN)
    ap.add_argument('-o', dest='out')
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    n = src.count(A_AMB)
    if a.check:
        print('ambulance anchor: %d' % n)
        for v in VARIANTS:  # every variant must apply cleanly
            apply(src, v)
        print('ok' if n == 1 else 'FAIL')
        sys.exit(0 if n == 1 else 1)
    if a.variant is None or not a.out:
        ap.error('--variant N and -o OUT are required (or --check)')
    if os.path.realpath(a.out) == os.path.realpath(MAIN) or os.path.realpath(a.out).startswith(os.path.dirname(MAIN) + os.sep):
        sys.exit('refusing to write into the main app folder: ' + a.out)
    out = apply(src, a.variant)
    open(a.out, 'w', encoding='utf-8').write(out)
    print('variant %d written to %s (%d bytes)' % (a.variant, a.out, len(out)))


if __name__ == '__main__':
    main()
