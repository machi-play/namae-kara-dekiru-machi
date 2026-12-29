#!/usr/bin/env python3
"""[sheep] cute sheep for the petting farm (ふれあい牧場) — 「羊がちょっとリアルすぎて可愛くないのでかわいい羊を作って」

  python3 fix_sheep.py --variant N --src IN -o OUT    write IN with variant N to OUT (never under /home/user/name-town/)
  python3 fix_sheep.py --check [--src IN]             only verify that every anchor is found exactly once; writes nothing

  --variant 1  ぬいぐるみの子羊: a fleece of big round puffs, short stubby legs, a big round beige face, small dark eyes, a pink nose and cheeks
  --variant 2  毛玉: almost a ball of wool, the face peeking out of a hood of wool, tiny ears sticking out sideways, legs only stubs
  --variant 3  サフォークの子羊: white puffy fleece, black face, black legs and long black ears drooping sideways, a white woolly cap

The whole realistic sheep block (SV, its helpers, the trough, the sheep builder and the herd) is replaced by one new builder (src2/sheep_cute.js) with the
variant's numbers; the trough and the hay are kept as they were. The farm's tap test now finds a sheep by its userData.sheep (the realistic sheep's merged
meshes had no SphereGeometry left, so a tap on a sheep showed the farm instead of ヒツジ).
"""
import argparse, json, os, sys

D = os.path.dirname(os.path.abspath(__file__))
OLD = open(os.path.join(D, 'src2', 'old_block.js'), encoding='utf-8').read()
TPL = open(os.path.join(D, 'src2', 'sheep_cute.js'), encoding='utf-8').read()
TROUGH_S = "          const sTr={x:.54"
TAP_OLD = "n.SphereGeometry>=8?['an_sheep',A]:null}"
TAP_NEW = "A.userData.sheep?['an_sheep',A]:null}"

CFG = {
  1: dict(ref='ぬいぐるみの子羊', SV={
    "b": [.064, .04, .03, .044, .048], "p": [34, .024], "l": [.033, -.035, .019, .0085], "n": [.042, .058, .029, .014, .8],
    "h": {"A": -.5, "f": [.013, -.002], "r": [.0185, .0165, .0165],
          "w": [[.003, .0125, 0, .0095], [-.003, .009, .009, .008], [.009, .0135, .0065, .0068], [-.006, .0, .0, .0105]],
          "y": [.2, .62, .0026], "s": [[-.32, 0, .0034, .55, '#c98a80'], [-.12, .9, .0034, .3, '#f2b2a6']], "eb": [.002, .005, .012], "g": .65},
    "e": [.018, .009, [-.1, -.3, 1]], "k": {"f": '#ecd7c0', "l": '#e3cbb2', "k": '#8c7262', "e": '#e3c7ae'},
    "c": ['#fbf8f1', '#f8f4ec', '#fcfaf4', '#f6f1e7', '#faf6ee']}),
  2: dict(ref='毛玉のような絵本の羊', SV={
    "b": [.058, .046, .04, .047, .047], "p": [42, .022], "l": [.027, -.028, .02, .0085], "n": [.042, .057, .031, .015, .7],
    "h": {"A": -.35, "f": [.012, -.003], "r": [.0175, .016, .016],
          "w": [[.004, .0165, 0, .0095], [.006, .0125, .0105, .0085], [.005, .0015, .0155, .0085], [.006, -.0105, .0115, .0078], [-.006, .004, 0, .013]],
          "y": [.18, .55, .0027], "s": [[-.34, 0, .0032, .55, '#b98479']], "eb": [.004, .003, .018], "g": .65},
    "e": [.014, .0075, [0, .05, 1]], "k": {"f": '#ead2bb', "l": '#5e514a', "k": '#3b332f', "e": '#e2c4aa'},
    "c": ['#fdfaf3', '#faf6ee', '#fefcf7', '#f8f3e9', '#fcf9f2']}),
  3: dict(ref='サフォーク種の子羊', SV={
    "b": [.064, .038, .03, .043, .051], "p": [44, .02], "l": [.035, -.037, .019, .0072], "n": [.043, .059, .029, .013, .8],
    "h": {"A": -.55, "f": [.014, -.002], "r": [.0195, .0145, .0145],
          "w": [[.002, .0115, 0, .0095], [-.003, .008, .008, .0078], [.008, .0125, .006, .0065], [-.007, -.001, 0, .0105]],
          "y": [.22, .58, .003], "s": [[-.3, 0, .0032, .5, '#1a1514']], "eb": [.004, .004, .0115], "g": .65},
    "e": [.023, .0095, [.15, -.55, 1]], "k": {"f": '#2f2927', "l": '#2b2523', "k": '#1c1816', "e": '#2f2927'},
    "c": ['#f8f4ec', '#f5f0e6', '#faf7f0', '#f3ede2', '#f7f2ea']}),
}

def build(v):
    c = CFG[v]
    i = OLD.index(TROUGH_S); j = OLD.index('\n', OLD.index('sMesh(tr,[bd(', i)); j = OLD.index('\n', j + 1)
    trough = OLD[i:j]
    return (TPL.replace('__SV__', json.dumps(c['SV'], separators=(',', ':'), ensure_ascii=False))
               .replace('__REF__', c['ref']).replace('__TROUGH__', trough))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true'); ap.add_argument('--variant', type=int, choices=[1, 2, 3])
    ap.add_argument('--src', default='/home/user/name-town/index.html'); ap.add_argument('-o')
    a = ap.parse_args()
    t = open(a.src, encoding='utf-8').read()
    bad = [(n, t.count(s)) for n, s in (('sheep block', OLD), ('tap test', TAP_OLD)) if t.count(s) != 1]
    if bad: sys.exit('anchor not found exactly once: ' + ', '.join(f'{n} x{k}' for n, k in bad))
    if a.check:
        for v in CFG: assert not any(k in build(v) for k in ('__SV__', '__REF__', '__TROUGH__')), v
        print('ok: anchors found once in', a.src); return
    if not a.variant or not a.o: sys.exit('need --variant and -o (or --check)')
    out = os.path.realpath(a.o)
    if out.startswith('/home/user/name-town/') or out == os.path.realpath('/home/user/name-town'): sys.exit('refusing to write under /home/user/name-town/')
    t = t.replace(OLD, build(a.variant)).replace(TAP_OLD, TAP_NEW)
    open(out, 'w', encoding='utf-8').write(t); print('wrote', out, 'variant', a.variant)

if __name__ == '__main__':
    main()
