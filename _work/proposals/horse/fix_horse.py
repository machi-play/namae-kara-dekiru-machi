#!/usr/bin/env python3
"""[horse] the petting farm's horses after real conformation (later_list 272: 「馬をもうちょっとリアルに 何案か作って」).

  python3 fix_horse.py --variant N --src IN -o OUT    write IN with variant N to OUT (never the main file)
  python3 fix_horse.py --check [--src IN]             only verify that the anchor is found exactly once; writes nothing

  --variant 1  サラブレッド: long legs, deep chest, refined head; 鹿毛 (black points, star, hind socks), 黒鹿毛, 芦毛
  --variant 2  道産子（北海道和種）: short sturdy legs, deep wide barrel, thick neck, big head, long mane and full tail; 鹿毛, 栗毛 (flaxen mane, blaze), 月毛
  --variant 3  ペイントホース（トビアノ）: stock-horse build with white patches across the back and white legs; 鹿毛, 黒, 栗毛 with blazes

The horse is one body-and-legs mesh, a neck (with mane) that pivots inside the chest, a head (ears, eyes, forelock) that flexes at the poll inside
its jowl, and a tail, coloured per vertex. The mane, ears, eyes, forelock and tail are thinner than a texel of the town's shadow map and cast no shadow
(later_list 348 「馬の影がちらつく」: their shadows popped in and out as the tail swung and the head moved). The horses eat hay from wooden troughs
(飼い葉桶; later_list 349 「下に草も何もないのに何を食べているのか」): the two horses that face each other share one, the third has its own, placed under
where each muzzle comes down; hay, not grass, so it reads the same in winter (the troughs keep no snow). gn/gh are set so the muzzle stops 3 mm above the hay.
Each horse breathes (its barrel widens by up to 0.8%), so winter's snow pass does not take the still body for a roof: the snow lies under it, as under the sheep.
Every replacement is exact-once; nothing draws from the town's random stream, so every town lays out as before.
"""
import argparse, json, os, sys

D = os.path.dirname(os.path.abspath(__file__))
MAIN = '/home/user/name-town/index.html'
NEW = open(os.path.join(D, 'src', 'horse_new.js'), encoding='utf-8').read()

A_DEF = (
"        const horse=(px,pz,ry,c,ph)=>{const h=new THREE.Group();h.userData.nosnow=1;h.position.set(px,.034,pz);h.rotation.y=ry;g.add(h);\n"
"          part(h,new THREE.CapsuleGeometry(.032,.09,4,8).rotateZ(Math.PI/2),c,0,.11,0);legs(h,c,[-.05,.05],[-.018,.018],.09,.008);\n"
"          const nk=new THREE.Group();nk.position.set(.06,.12,0);h.add(nk);part(nk,new THREE.CylinderGeometry(.015,.022,.09,6).rotateZ(-.6),c,.025,.035,0);\n"
"          part(nk,new THREE.CapsuleGeometry(.014,.04,3,6).rotateZ(Math.PI/2+.4),c,.065,.065,0);part(nk,new THREE.BoxGeometry(.05,.02,.006),'#3a2a20',.02,.06,0);\n"
"          const tl=part(h,new THREE.CylinderGeometry(.004,.008,.07,5),'#3a2a20',-.085,.1,0);tl.rotation.z=-.5;\n"
"          anim.push(t=>{const s=Math.sin(t*.0012+ph);nk.rotation.z=-.7+.7*Math.max(0,s);tl.rotation.x=Math.sin(t*.004+ph)*.4})};\n")
A_CALL = "        const hq=rng(T.seed^0x40e);horse(-.68,-.66,.4,'#8a5a3a',0);horse(-.34,-.62,2.6,'#5a3a2a',2);horse(-.52,-.34,0,'#d9c3a0',4);\n"
A = A_DEF + A_CALL
HQ = "        const hq=rng(T.seed^0x40e);"
CALLS = "feed(HV.coats.map((c,i)=>horse(...[[-.68,-.66,.4],[-.34,-.62,2.6],[-.52,-.34,0]][i],c,i*2)));\n"

# coat: b body, m mane/tail, l lower legs (bay points) or null, k hoof, s white socks [fore, hind] heights, f face (0, 1 star, 2 blaze), t tobiano phase
CFG = {
  1: {"kl": 1, "kd": 1, "kw": 1, "kx": 1, "lt": 1, "nk": 1, "hs": 1, "mn": [.006, .0028], "tl": 1, "tn": 1, "gn": 1.315, "gh": .8,
      "coats": [{"b": "#7e4424", "m": "#1c1512", "l": "#1c1512", "k": "#2a2420", "s": [0, .028], "f": 1},
                {"b": "#4a2a1c", "m": "#15100d", "l": "#15100d", "k": "#262120", "s": [0, 0], "f": 0},
                {"b": "#cdc8bf", "m": "#9c958c", "l": None, "k": "#3a3632", "s": [0, 0], "f": 0}]},
  2: {"kl": .82, "kd": 1.06, "kw": 1.2, "kx": 1.05, "lt": 1.25, "nk": 1.3, "hs": 1.12, "mn": [.02, .0042], "tl": 1.45, "tn": 1.1, "gn": 1.115, "gh": .8,
      "coats": [{"b": "#7a4a2c", "m": "#1d1613", "l": "#1d1613", "k": "#2b2522", "s": [0, 0], "f": 0},
                {"b": "#8f532c", "m": "#d6bf98", "l": None, "k": "#3a302a", "s": [0, 0], "f": 2},
                {"b": "#d9c3a0", "m": "#f1e9d8", "l": None, "k": "#4a3f36", "s": [0, 0], "f": 0}]},
  3: {"kl": .95, "kd": 1.03, "kw": 1.12, "kx": 1, "lt": 1.12, "nk": 1.15, "hs": .97, "mn": [.005, .0026], "tl": 1.1, "tn": 1, "gn": 1.306, "gh": .8,
      "coats": [{"b": "#7e4424", "m": "#1c1512", "l": None, "k": "#6b625a", "s": [0, 0], "f": 2, "t": .5},
                {"b": "#2b2421", "m": "#1a1512", "l": None, "k": "#6b625a", "s": [0, 0], "f": 1, "t": 2.3},
                {"b": "#a3582a", "m": "#8a4a24", "l": None, "k": "#6b625a", "s": [0, 0], "f": 2, "t": 4.1}]},
}
VARIANTS = sorted(CFG)


def js(o):
    return json.dumps(o, separators=(',', ':'))


def edits(variant, page=False):
    """(anchor, replacement) pairs. page=True: the app's horses and every variant in one file, chosen at build time by window.__HSV (0 = as it is)."""
    if page:
        return [(A, "        const HV=window.__HSV?" + js({str(k): v for k, v in CFG.items()}) + "[window.__HSV]:null;\n" + HQ + "\n"
                    "        if(!HV){\n" + A_DEF + A_CALL[len(HQ):] + "        }else{\n" + NEW + "        " + CALLS + "        }\n")]
    return [(A, "        const HV=" + js(CFG[variant]) + ";\n" + NEW + HQ + CALLS)]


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
        n = src.count(A)
        print('horse anchor x%d' % n)
        return 0 if n == 1 else 1
    if a.variant is None:
        ap.error('give --variant N (or --check)')
    if not a.out or os.path.realpath(a.out) == os.path.realpath(MAIN):
        sys.exit('refusing: give -o OUT, never the main file')
    open(a.out, 'w', encoding='utf-8').write(apply(src, edits(a.variant)))
    print('wrote', a.out, '(variant %d)' % a.variant)
    return 0


if __name__ == '__main__':
    sys.exit(main())
