#!/usr/bin/env python3
"""Fix two pre-existing floating parts in the app (main), exact-once replacements.

  1. Bus-stop bench in the station forecourt: the seat floated at y=.10 with nothing under it and stuck
     half off the forecourt slab (slab x -.45..+.45, seat x .42..+.54). It moves onto the slab (x .24..+.36,
     clear of the bus-stop pole at x .40 whether or not merge 52 has moved that pole) and gets two legs
     standing on the slab top (y .042) up to the seat (y .10).
  2. Level-crossing signal head: the four striped post blocks end at y=.20 but the black lamp housing
     started at y=.21 (1 cm gap). The housing now sits on the post (y .20..+.23) and its two red lamps
     move down with it (centre .225 -> .215).

Same change as the 電車まわり test page (#C1..#C3; there the crossing is rebuilt and the bench uses the same x).
Usage:  python3 main_fix_bench_signal.py [path/to/index.html] [--check]
  --check  only report whether each replacement would apply; writes nothing.
Each old string must occur exactly once and its replacement not at all, otherwise nothing is written.
"""
import sys

REPS = [
    ("bus-stop bench on the slab, with legs",
     "B(.12,.01,.04,'#7d858f',.48,.1,.8)}",
     "B(.12,.01,.04,'#7d858f',.3,.1,.8);[.255,.345].forEach(x=>B(.01,.058,.03,'#7d858f',x,.042,.8))}"),
    ("crossing signal head on its post",
     "B(.09,.03,.014,'#1d1f24',px,.21,pz+f*.012,{},false);",
     "B(.09,.03,.014,'#1d1f24',px,.2,pz+f*.012,{},false);"),
    ("crossing lamps follow the head",
     "px+m*.028,.225,pz+f*.022,{},false);",
     "px+m*.028,.215,pz+f*.022,{},false);"),
]

args = [a for a in sys.argv[1:] if not a.startswith('--')]
check = '--check' in sys.argv
path = args[0] if args else '/home/user/name-town/index.html'
t = open(path, encoding='utf-8').read()
bad = []
for name, old, new in REPS:
    a, b = t.count(old), t.count(new)
    print(f'{name}: old x{a}, new x{b}')
    if not (a == 1 and b == 0):
        bad.append(name)
if bad:
    print('NOT APPLIED (each old string must be there exactly once and the new one not yet):', ', '.join(bad))
    sys.exit(1)
if check:
    print('check ok, nothing written')
    sys.exit(0)
for name, old, new in REPS:
    t = t.replace(old, new)
open(path, 'w', encoding='utf-8').write(t)
print('applied', len(REPS), 'replacements to', path)
