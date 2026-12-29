#!/usr/bin/env python3
"""[barn2] the petting farm's barn at the animals' scale (later_list 382: 「納屋は動物たちと縮尺がおかしいかも。あと、もう少し丁寧に」).

  python3 fix_barn2.py --variant N --src IN -o OUT    write IN with variant N to OUT (never into /home/user/name-town/)
  python3 fix_barn2.py --check [--src IN]             only verify that every anchor is found exactly once; writes nothing

Scale. The 道産子 stand 130 cm at the withers, .138 above their pen: 1 m is about .106 (1 unit about 9.4 m). The barn was a .3 x .22 box .2 high with a
roof cap to about .33: walls 1.9 m, ridge about 3.1 m, a door 1.2 m high (lower than a horse's back) on a 2.8 x 2.1 m footprint, a shed for rabbits.
Now: a door 2.5 m high and 1.7-2.3 m wide that a horse walks through, eaves 3.2-3.4 m, the ridge 5.2-5.9 m. The farm's whole lot is only about 18 m
across (the horses' paddock is 6.8 x 6.2 m), so the footprint is the most it can take: about 4.9 x 6.2 m (案1) or 5.2 x 6.2 m with the lean-to (案2),
the whole front-left quarter; the pasture becomes the strip between the barn and the path, fenced in one run from the barn's corner
round to its other corner (no post twice), its sheep grazing in the open middle of it; the tree in that corner goes.

  --variant 1  腰折れ屋根 (gambrel), red with white trim after the Hokkaido red barns (札幌農学校第2農場 模範家畜房): board and batten, X-braced sliding
               doors on both gables (shut at the front, slid open onto the path at the back), a hayloft door with a hoist beam, pulley and hook, a louvred
               vent, three cased windows a side, a louvred cupola with a weathervane that points into the town's wind, a seamed metal roof, a concrete footing
  --variant 2  切妻 (gable) in dark weathered clapboard under a red tin roof, with a 越屋根 (ventilating monitor) on the ridge and an open 下屋 (lean-to)
               for the animals on the pasture side: posts on stone pads, knee braces, straw, a manger and a door into the barn; plank sliding doors,
               hayloft door and hoist, louvred vent, windows

Both: the roof is one plate whose underside sits 1 mm into the wall tops, over the eaves and both gables; trim and siding stop under it. Windows glow only a
little at night (.2) and at dusk (.08). The roofs keep their snow through applySnow. Nothing draws from the town's random stream.
"""
import argparse, os, sys

D = os.path.dirname(os.path.abspath(__file__))
S = os.path.join(D, 'src')
APP = '/home/user/name-town'
rd = lambda n: open(os.path.join(S, n), encoding='utf-8').read().rstrip('\n')

# 1 the pasture: was a .72 x .62 paddock fenced on four sides with the barn inside it
A1 = "pen(-.52,.5,.72,.62,winter?'#eef2f6':'#7fbf5a');"
# 2 the barn: was a red box with a squashed three-sided cylinder floating above it for a roof and a grey slab with two rods for a door
A2 = ("/* petting farm: a small red barn in the pasture, sheep and goats in the sandy pen */const bx=-.66,bz=.6;B(.3,.2,.22,'#b8322a',bx,.034,bz);\n"
      "          {const rf=new THREE.CylinderGeometry(.13,.13,.34,3,1);rf.rotateZ(Math.PI/2);rf.rotateX(Math.PI/6);rf.scale(.94,.5,.95);add(rf,'#f2efe6',bx,.3,bz)}"
      "B(.1,.13,.008,'#f2efe6',bx,.034,bz-.114);[-1,1].forEach(e=>rod(bx-.05,.04+(e>0?0:.12),bz-.118,bx+.05,.04+(e>0?.12:0),bz-.118,.004,'#f2efe6'));\n")
# 3 the tree in the front-left corner stood where the barn now is
A3 = "tree(-.85,.85,.4);tree(.85,.88,.38);"
# 4 the fence: a run of fence along a corner can leave out its first post (the one the run before it ended on), so no post stands twice
A4 = "const fence=(x0,z0,x1,z1)=>{const L=Math.hypot(x1-x0,z1-z0),n=Math.max(2,Math.round(L/.14));for(let q=0;q<=n;q++)"
# 5 the sheep in the pasture: it grazed at (-.27,.36) facing the path, its body back under the lean-to (案2) or against the barn wall (案1);
#   now it grazes in the open middle of the strip, along it, its head toward the gate (and its winter hay there with it)
A5 = "[[-.27,.36,winter?.0135:0],.15,4]"
A6 = "hp.position.set(-.27,.034,.36)"

CFG = {1: dict(bn="{x:-.66,z:.54,W:.52,D:.66}", what="案1: a red gambrel barn with white trim."),
       2: dict(bn="{x:-.71,z:.54,W:.42,D:.66}", what="案2: a dark clapboard gable barn under a red tin roof, with a lean-to on the pasture side.")}


def edits(v):
    c = CFG[v]
    barn = (rd('common.js').replace('/*@WHAT@*/', c['what']).replace('/*@CONSTS@*/', rd(f'v{v}_consts.js'))
            .replace('/*@PARTS@*/\n', rd(f'v{v}_parts.js') + '\n'))
    return [(A1, rd('pasture.js').replace('/*@BN@*/', c['bn'])),
            (A2, "/* petting farm: a barn by the pasture, sheep and goats in the sandy pen */\n          " + barn + "\n"),
            (A3, "tree(.85,.88,.38);"),
            (A4, "const fence=(x0,z0,x1,z1,s=0)=>{const L=Math.hypot(x1-x0,z1-z0),n=Math.max(2,Math.round(L/.14));for(let q=s;q<=n;q++)"),
            (A5, "[[-.26,.6,winter?.0135:0],-Math.PI/2+.12,4]"),
            (A6, "hp.position.set(-.26,.034,.6)")]


def apply(src, v):
    for a, b in edits(v):
        n = src.count(a)
        if n != 1:
            sys.exit(f"barn2 anchor found {n}x (need exactly 1): {a[:60]}")
        src = src.replace(a, b)
    return src


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=sorted(CFG))
    ap.add_argument('--src', default=os.path.join(APP, 'index.html'))
    ap.add_argument('-o')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    if a.check:
        ns = [src.count(x) for x in (A1, A2, A3, A4, A5, A6)]
        print('barn2 anchors', ' '.join(f'x{n}' for n in ns))
        sys.exit(0 if ns == [1] * 6 else 1)
    if not a.variant or not a.o:
        ap.error('--variant and -o are needed (or --check)')
    out = os.path.realpath(a.o)
    if out == os.path.realpath(APP) or out.startswith(os.path.realpath(APP) + os.sep):
        sys.exit('refusing to write inside ' + APP)
    open(out, 'w', encoding='utf-8').write(apply(src, a.variant))
    print(f'wrote {out} (variant {a.variant})')


if __name__ == '__main__':
    main()
