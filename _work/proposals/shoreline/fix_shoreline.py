#!/usr/bin/env python3
"""[shoreline] the seaside town's waterline steps in at a right angle where the sea's edge moves over by one cell (later_list 313).

Cause: the sea is laid out cell by cell (i + noise*1.6 > N*.8), so its edge is a staircase; the beach is the ring of cells
next to the sea, so the sand/lawn line steps with it, and the shelf, swash and breaker (all measured from the cells' edges)
follow the same right-angle jog.

  python3 fix_shoreline.py --variant N [-o OUT] [--src index.html]   write the patched app (OUT must not be the main app)
  python3 fix_shoreline.py --check [--src index.html]                 only verify that every anchor is found exactly once

  --variant 0  the app unchanged (現在)
  --variant 1  まっすぐな海岸: the seaside town's sea starts at one column along the whole coast (as many sea cells as before,
               on average), so the waterline, the beach and the sand/lawn line are each one straight run, like a long sandy
               beach such as 九十九里浜 or 七里ヶ浜 seen close up

The layout is changed only for 海辺 towns, and only which cells are sea: nothing new is drawn from the town's random stream,
but a seaside town whose coast moves by a cell lays out its lots afresh from there (other terrains are untouched).
"""
import argparse, os, sys

MAIN = '/home/user/name-town/index.html'

# right after the terrain is classified (sea, hills, mountains), before the river and the beach ring
A_SEA = "  /* the mountains climb all the way to the island's corner"
V1_SEA = ("  /* [shoreline] the sea's edge is one straight line along the whole coast: the column where it starts is the one that keeps\n"
          "     as many sea cells as the noisy edge had, so the waterline, the beach and the line between sand and lawn each run straight */\n"
          "  if(T.ter==='海辺'){const ic=N-Math.round(all.filter(c=>c.t==='sea').length/N);all.forEach(c=>{c.t=c.i>=ic?'sea':'grass'})}\n"
          + A_SEA)

VARIANTS = [0, 1]


def edits(variant):
    return [(A_SEA, V1_SEA)] if variant == 1 else []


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
        n = src.count(A_SEA)
        print('sea    ', n)
        sys.exit(0 if n == 1 else 1)
    if a.variant is None:
        ap.error('--variant or --check')
    out = a.out or a.src
    if os.path.realpath(out) == os.path.realpath(MAIN):
        sys.exit('refusing to write the main app (%s): give -o elsewhere' % MAIN)
    open(out, 'w', encoding='utf-8').write(apply(src, edits(a.variant)))
    print('variant', a.variant, '->', out)


if __name__ == '__main__':
    main()
