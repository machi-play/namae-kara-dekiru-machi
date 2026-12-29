#!/usr/bin/env python3
"""[bridge2] later_list 18 + 56: the road bridge reads as a bridge (its own deck, kerb, railing, newel posts and body after a real Japanese type), and the railing's posts stand on the kerb instead of being sunk into the deck.

  python3 fix_bridge.py --variant N --profile P [-o OUT] [--src index.html]   write the patched app (default OUT: the source, i.e. in place)
  python3 fix_bridge.py --check [--src index.html]                            only verify that every anchor is found exactly once; writes nothing

  --variant 0  the app unchanged (現在)
  --variant 1  石橋: light granite deck, stone arch barrels with an arch ring, stone balustrade, stone newels with lanterns (日本橋, 長崎の眼鏡橋)
  --variant 2  木の太鼓橋: brown plank deck, wooden girders on timber pile bents, two-rail wooden railing, newels with 擬宝珠 (錦帯橋, 渡月橋の高欄)
  --variant 3  鋼の桁橋: green steel plate girder with stiffeners, green steel railing, darker fresh asphalt with expansion joints, lamp posts on the newels (隅田川の両国橋)
  --variant 4  コンクリート橋: concrete girder, white 地覆 band, dark brown steel railing, concrete newels with name plates (各地の県道・市道のPC桁橋)

  --profile 0  the deck's raised-cosine bump as now (dips at the ends, bulges in the middle; up to 25 %)
  --profile 1  one gentle convex crest, a road vertical curve: level at the banks, 8 % at most (rise .02 on one cell, .04 on two)
  --profile 2  nearly flat, a slight camber: 3 % at most (rise .0075 / .015)
  --profile 3  a 7 % crest that begins on the approach roads (each bank road climbs over the third of its cell next to the bridge where that cell is a plain
               straight street); rise .029 / .047 over the bank road, the bridge's ends .017 / .018 above it

Anchors (each replaced exactly once): the bridge cell's drawing (--variant), and with --profile the deck profile (brRun/brH) and the cars' height on the deck.
Nothing draws from the town's random stream, so every town lays out as before.
"""
import argparse, json, os, sys

D = os.path.dirname(os.path.abspath(__file__))
NEW = open(os.path.join(D, 'bridge_new.js'), encoding='utf-8').read().rstrip('\n')

A_BRIDGE = open(os.path.join(D, 'anchor_bridge.txt'), encoding='utf-8').read()
# the deck profile: brRun / brH (with its comment), and the cars' height over a bridge
A_RUN = open(os.path.join(D, 'anchor_run.txt'), encoding='utf-8').read()
PROFILE = open(os.path.join(D, 'profile_new.js'), encoding='utf-8').read()
A_CAR = "return q&&q.t==='bridge'?cy0(q)+brH(q,x,z):null}"
B_CAR = "return q&&q.t==='bridge'?cy0(q)+brH(q,x,z):q&&q._ap?cy0(q)+rampH(q,x,z):null}"
PROFILES = [0, 1, 2, 3]
ANCHORS = (('bridge', A_BRIDGE), ('profile', A_RUN), ('car', A_CAR))

ST = [-.4, -.2, 0, .2, .4]
Q4 = [-.375, -.125, .125, .375]
CFG = {
  1: {'deck': '#c8c1b2', 'walk': '#ddd6c8', 'gw': .06, 'gh': .05, 'kerb': '#cbc3b4', 'body': 'arch', 'body1': '#c2b9a7', 'body2': '#a99f8d',
      'rail': {'posts': ST, 'pw': .04, 'pc': '#d3ccbe', 'rails': [[.112, .135, .055]], 'rc': '#c9c1b2', 'top': .135, 'bal': {'n': 20, 'w': .016, 'h': .112, 'c': '#d9d2c4'}},
      'newel': {'h': .2, 'c': '#cfc7b8', 'cap': '#bdb4a4', 'lamp': .12}},
  2: {'deck': '#9b7550', 'plank': '#7a5a3c', 'walk': '#a8835f', 'gw': .05, 'gh': .03, 'kerb': '#6b4a30', 'body': 'girder', 'dep': .06, 'body1': '#5f4330', 'pier': 'wood', 'pierC': '#5a3f2c',
      'rail': {'posts': Q4, 'pw': .04, 'pc': '#7a5232', 'rails': [[.07, .088, .026], [.128, .15, .034]], 'rc': '#8a5e3a', 'top': .15},
      'newel': {'h': .19, 'c': '#7a5232', 'giboshi': '#6f8a6e'}},
  3: {'deck': '#5e6167', 'line': 1, 'joint': 1, 'walk': '#c9b9a2', 'gw': .06, 'gh': .045, 'kerb': '#d7d4cc', 'body': 'steel', 'dep': .075, 'body1': '#5d8a6b', 'body2': '#4f7a5d', 'pier': 'cap', 'pierC': '#aaa69d',
      'rail': {'posts': Q4, 'pw': .026, 'pc': '#2f7a55', 'rails': [[.118, .14, .034], [.052, .062, .014]], 'rc': '#2f7a55', 'top': .14, 'bal': {'n': 24, 'w': .007, 'h': .118}},
      'newel': {'h': .15, 'c': '#d3cfc6', 'cap': '#bdb8ae', 'lamp': .26}},
  4: {'deck': '#66696f', 'line': 1, 'joint': 1, 'walk': '#d4d0c7', 'gw': .07, 'gh': .06, 'kerb': '#f1efe9', 'body': 'girder', 'dep': .065, 'body1': '#b3afa6', 'pier': 'cap', 'pierC': '#a8a49b',
      'rail': {'posts': Q4, 'pw': .024, 'pc': '#4a3a2e', 'rails': [[.12, .14, .03]], 'rc': '#4a3a2e', 'top': .14, 'bal': {'n': 25, 'w': .008, 'h': .12}},
      'newel': {'h': .17, 'c': '#cbc7be', 'plate': '#5b4a3a'}},
}
VARIANTS = [0] + sorted(CFG)


def js(o):
    return json.dumps(o, separators=(',', ':'))


def edits(variant, profile=0, page=False):
    """(anchor, replacement) pairs. page=True: every variant and profile in one file, chosen at build time by window.__BRV / window.__BRP (0, 0 = the app as it is)."""
    if page:
        cv = "const CV=window.__BRV?" + js({str(k): v for k, v in CFG.items()}) + "[window.__BRV]:null;"
        return [(A_BRIDGE, "        " + cv + "if(c.t==='bridge'&&!CV){" + A_BRIDGE[len("        if(c.t==='bridge'){"):] + "        if(c.t==='bridge'&&CV){" + NEW + "\n"),
                (A_RUN, "    const BP=window.__BRP||0;\n" + PROFILE), (A_CAR, B_CAR)]
    out = []
    if variant:
        out.append((A_BRIDGE, "        if(c.t==='bridge'){const CV=" + js(CFG[variant]) + ";" + NEW + "\n"))
    if profile:
        out += [(A_RUN, "    const BP=%d;\n" % profile + PROFILE), (A_CAR, B_CAR)]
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
    ap.add_argument('--variant', type=int, choices=VARIANTS, default=0)
    ap.add_argument('--profile', type=int, choices=PROFILES, default=0)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('-o', dest='out')
    ap.add_argument('--src', default='/home/user/name-town/index.html')
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    if a.check:
        bad = 0
        for name, anc in ANCHORS:
            n = src.count(anc)
            print('%-8s anchor: %d' % (name, n))
            bad |= n != 1
        sys.exit(1 if bad else 0)
    out = apply(src, edits(a.variant, a.profile))
    open(a.out or a.src, 'w', encoding='utf-8').write(out)
    print('variant %d, profile %d written to %s' % (a.variant, a.profile, a.out or a.src))


if __name__ == '__main__':
    main()
