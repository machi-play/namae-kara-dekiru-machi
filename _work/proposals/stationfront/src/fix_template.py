#!/usr/bin/env python3
"""駅舎の入口と駅名看板 (stationfront) for 名前からできるまち.

APPLY ORDER: main  ->  fix_station.py --variant A  ->  this script.
  python3 ../station_access/fix_station.py index.html --variant A -o step1.html
  python3 fix_stationfront.py step1.html --variant 1 -o out.html

Usage:
  python3 fix_stationfront.py <app.html> --variant N [--check] [-o OUT]
    --variant 0  no change (the app as it is after fix_station A)
    --variant 1  駅名看板（地方駅の駅舎看板）: white internally lit box sign, kanji + reading + romaji + line-colour band; flat canopy on two posts
    --variant 2  木造駅舎: hanging wooden name board in a brush hand, tiled hisashi on wooden brackets, wooden sliding doors (needs the Yuji Syuku web font link, added in <head>)
    --variant 3  現代の小駅: raised channel letters on a metal fascia (halo-lit at night), glass canopy with tie rods, framed automatic doors
    --variant 4  妻入りの駅舎: entrance bay under its own gable with the name board and clock in the gable, porch roof on two posts (moves the front ramp 0.1 forward to the bay's door)
    --variant 5  庇の鼻先に駅名＋袖看板: the name on the canopy's deep fascia at eye level, a projecting blade sign at the corner
    --check      only verify that every anchor occurs exactly once (nothing is written)
    -o OUT       write the result to OUT (default: in place)
Every anchor must occur exactly once in the target, otherwise the script aborts and writes nothing.
Nothing added draws from the town's random streams (layout, buildings, trees, people are unchanged); the three lit panes that the
night pass may switch off are kept at three, in the same order, so the station's own night draw is unchanged as well.
"""
import sys, hashlib

SRC = None  # filled in by mkfix.py

HEAD_OLD = "<!-- the city hall's cut letters 市役所 -->"
HEAD_NEW = HEAD_OLD + "\n<link href=\"https://fonts.googleapis.com/css2?family=Yuji+Syuku&display=swap\" rel=\"stylesheet\"><!-- the wooden station board's brush hand (drawn again once it arrives) -->"
GLOBAL_OLD = "const KANJI_N=2999;"
HOUSE_HEAD = "/* the station house */{const SZ=.3,W=.78,D=.36;"


def house_new(v):
    return HOUSE_HEAD + "\n" + SRC['common'] + SRC['v'][str(v)].rstrip('\n')


def ramp_new():
    return SRC['ramp_old'].replace("new THREE.Vector2(.49,.042),new THREE.Vector2(.57,.042),new THREE.Vector2(.49,.07)",
                                   "new THREE.Vector2(.59,.042),new THREE.Vector2(.67,.042),new THREE.Vector2(.59,.07)") + \
        "/* [stationfront 4] the ramp starts at the bay's sill, 0.1 further out */"


def edits(v):
    if v == 0:
        return []
    E = [('G readings and romaji for the name boards', GLOBAL_OLD, GLOBAL_OLD + "\n" + SRC['global'].rstrip('\n')),
         ('H station house front (variant %d)' % v, SRC['house_old'], house_new(v))]
    if v == 2:
        E.append(('F brush web font link', HEAD_OLD, HEAD_NEW))
    if v == 4:
        E.append(('R front ramp to the bay', SRC['ramp_old'], ramp_new()))
    return E


def main():
    a = sys.argv[1:]
    if not a or a[0].startswith('-'):
        print(__doc__); sys.exit(1)
    path = a[0]; check = '--check' in a; out = path; v = None
    if '--variant' in a: v = int(a[a.index('--variant') + 1])
    if '-o' in a: out = a[a.index('-o') + 1]
    if v is None or v not in range(0, 6):
        print('--variant 0..5 is required'); sys.exit(1)
    t = open(path, encoding='utf-8').read()
    print('source md5', hashlib.md5(t.encode('utf-8')).hexdigest(), 'variant', v)
    if "if(sq&&!false){/* the forecourt cell becomes a small station square" not in t:
        print('WARNING: the target does not look like main + fix_station.py --variant A (apply that first)')
    bad = 0
    for name, old, new in edits(v):
        n = t.count(old)
        print(('ok   ' if n == 1 else 'FAIL ') + name + ('' if n == 1 else '  (found %d)' % n))
        bad += n != 1
    if bad:
        print('aborted: %d anchor(s) not found exactly once; nothing written' % bad); sys.exit(2)
    if check:
        print('check only: all anchors found once'); return
    for name, old, new in edits(v):
        t = t.replace(old, new, 1)
    for name, old, new in edits(v):
        assert t.count(new) == 1, name
    open(out, 'w', encoding='utf-8').write(t)
    print('written', out, 'md5', hashlib.md5(t.encode('utf-8')).hexdigest())


if __name__ == '__main__':
    main()
