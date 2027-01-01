#!/usr/bin/env python3
"""[landnight] At night nobody goes up to the temple, the castle or the fountain square either. Goes on top of [parknight] (already in the body).

What was wrong: [parknight] shut only the park's footpath at night. The walkers still turned up the footpaths of the temple (お寺と五重塔), the castle (お城)
and the fountain square (噴水広場) at night and strolled about their grounds, and one "visitor" started on such a footpath when the town was made.

What the fix does, at night only (T.time 夜; morning, day and dusk are as they were): those three landmarks' footpaths are shut too, by the same mark
[parknight] reads. So, exactly as at the park: a walker at the foot of a shut footpath walks on along the pavement or over a crossing (its draw for
"turn up the footpath?" is still taken first), and the visitor that would have started on it is made with the same draws but starts out of sight and comes
into the streets at a front door or a corner. The town has as many people as before. No draw is added, removed or reordered.
The zoo (動物園, and the small village's ふれあい牧場) needs nothing: it has a driveway, not a footpath of the walkers' net, so no walker goes into it at any hour.
Left open at night: stadium, onsen inn, clock tower, lighthouse, library, shopping arcade, observation tower, new-town building site (their footpaths are as they were).
The people placed inside a landmark (the temple's monk at the bell, ...) are not touched.
The anchor must be found exactly once, or the script stops and names it.
usage: fix_landnight.py --check --src IN  |  fix_landnight.py --src IN -o OUT   (OUT never under /home/user/name-town)"""
import argparse, os, sys
MAIN = '/home/user/name-town'
REPL = [
    ("/* [parknight] shut: nobody goes into a park at night */shut:night&&a.R.lm==='park'})});",
     "/* [parknight] shut: nobody goes into a park at night; [landnight] nor up to the temple, the castle or the fountain square */shut:night&&['park','temple','castle','fountain'].includes(a.R.lm)})});"),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('-o')
    a = ap.parse_args()
    t = open(a.src, encoding='utf8').read()
    for old, new in REPL:
        n = t.count(old)
        if n != 1:
            sys.exit('anchor found %d times (need 1): %s' % (n, old[:90]))
        t = t.replace(old, new)
    if a.check:
        print('ok: %d anchor, found once' % len(REPL))
        return
    if not a.o:
        sys.exit('give --check or -o OUT')
    if os.path.realpath(a.o).startswith(MAIN + '/') or os.path.realpath(a.o) == MAIN:
        sys.exit('refusing to write under ' + MAIN)
    open(a.o, 'w', encoding='utf8').write(t)
    print('wrote', a.o)


if __name__ == '__main__':
    main()
