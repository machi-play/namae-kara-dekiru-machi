#!/usr/bin/env python3
"""ハートの広場の芝生の段をなくす (the heart square's lawn no longer stands higher than the ground round it).

Before: the heart square laid a lawn slab of its own (lawnSlab, 1.92 x 1.92, .03 high, in the ground's colour) on the plot's ground, and a second one
across the forecourt where there is one. Both stood .03 above the ground round them, with dark side faces all round: a step in the lawn. The kerb
(.03 to .10), the flagstones (top .104), the way in's two steps and the two cherry trees stood on that slab; the paved way to the street was .034 thick.

  --variant 1  the square keeps the height it has now above the street (flagstones .104 over the ground, everything on them untouched): the two slabs
               are left out, the ground itself is the lawn; the kerb goes down to the ground (a stone face of .10 instead of .07), the way in has three
               steps instead of two (rises .033, .033, .0335; the treads .05 deep) down to a way let 4 mm over the ground as the other landmarks' paths,
               and the cherry trees stand on the ground.
  --variant 2  the square keeps the height it has now above its lawn (kerb face .07, two steps, as it looks today): the two slabs are left out and the
               whole square comes down by their .03, so the kerb's foot and the trees stand on the ground and the paved way shows 4 mm over it.

No random draw is added, removed or moved (lawnSlab draws none). The plot's own terrain is not touched.

usage: fix_heartlawn.py --src IN (--check | [--variant 1|2] -o OUT)    (never writes into /home/user/name-town/)"""
import argparse, os, sys

HEAD = ("The way in is at the point of the heart, toward the street, stepping down two steps off the plinth\n"
        "           onto a paved way as wide as the steps that runs on across the forecourt (where there is one) to the pavement, the rest of the forecourt the plinth's lawn carried on.")
WAYC = ("(its top a hair under the flagstones' where the two overlap), then two steps down off the plinth:\n"
        "           a tread, and the foot onto a way as wide as the steps that runs to the lot's edge, or on across the forecourt cells in front (when they are level with the site) to the street's pavement,\n"
        "           the rest of the forecourt the plinth's lawn (snow in winter) carried on to the pavement, its top flush with the plinth's so the two read as one surface.")
SLAB = "        lawnSlab(x,y,z,face,-.96,.96,-.96,.96,.03);\n"
KERB = "ext(new THREE.Shape(K),.07,'#f4f1ec',.03,SM)}"
STEP = ("m.position.set(0,.03+h/2,z0+d/2);m.receiveShadow=true;g.add(m)};\n"
        "          box(.12,.0735,.74);box(.072,.037,.858);")
WAY = ("const z1=fore?1.998:1,W=.16,y1=OZ-.928,y2=OZ-.96,y3=OZ-z1,D=z1-.928;\n"
       "          if(fore)lawnSlab(x,y,z,face,-.998,.998,.96,1.998,.03);\n")
PAVE = "const pv=ext(sh,.034,PM,0);"
TREE = ("          /* the two cherry trees out on the grass beyond the kerb, in the corners either side of the way in (on the slab, not in it) */\n"
        "          {const t0=g.children.length;tree(-.76,.76,.46,winter?'#f38db3':undefined);tree(.76,.76,.44,winter?'#f38db3':undefined);g.children.slice(t0).forEach(o=>{o.position.y=.03})}}}")

V1 = [
    (HEAD, "The way in is at the point of the heart, toward the street, stepping down three steps\n"
           "           onto a paved way as wide as the steps that runs on across the forecourt (where there is one) to the pavement.\n"
           "           [heartlawn] The square lays no lawn of its own: the ground round it is the lawn, level with the plots next to it; the kerb stands in it, .10 high."),
    (WAYC, "(its top a hair under the flagstones' where the two overlap), then three steps down:\n"
           "           two treads, and the foot onto a way as wide as the steps that runs to the lot's edge, or on across the forecourt cells in front (when they are level with the site) to the street's pavement,\n"
           "           [heartlawn] the way 4 mm over the ground (as the other landmarks' paths); the steps stand on the ground."),
    (SLAB, ""),
    (KERB, "ext(new THREE.Shape(K),.1,'#f4f1ec',0,SM)}"),
    (STEP, "m.position.set(0,h/2,z0+d/2);m.receiveShadow=true;g.add(m)};\n"
           "          box(.12,.1035,.74);box(.05,.07,.858);box(.05,.037,.906);"),
    (WAY, "const z1=fore?1.998:1,W=.16,y1=OZ-.954,y2=OZ-.96,y3=OZ-z1,D=z1-.954;\n"),
    (PAVE, "const pv=ext(sh,.004,PM,0);"),
    (TREE, "          /* the two cherry trees out on the grass beyond the kerb, in the corners either side of the way in */\n"
           "          tree(-.76,.76,.46,winter?'#f38db3':undefined);tree(.76,.76,.44,winter?'#f38db3':undefined)}}"),
]
V2 = [
    (HEAD, "The way in is at the point of the heart, toward the street, stepping down two steps\n"
           "           onto a paved way as wide as the steps that runs on across the forecourt (where there is one) to the pavement.\n"
           "           [heartlawn] The square lays no lawn of its own: the ground round it is the lawn, level with the plots next to it. Every height below was measured from under\n"
           "           a lawn slab of .03 that is no longer laid, so the square is set down by that .03: what stood on the slab (kerb, steps, trees) stands on the ground."),
    (WAYC, "(its top a hair under the flagstones' where the two overlap), then two steps down:\n"
           "           a tread, and the foot onto a way as wide as the steps that runs to the lot's edge, or on across the forecourt cells in front (when they are level with the site) to the street's pavement,\n"
           "           [heartlawn] the way let into the ground, its top 4 mm over it (as the other landmarks' paths)."),
    (SLAB, "        g.position.y-=.03;\n"),
    (WAY, "const z1=fore?1.998:1,W=.16,y1=OZ-.928,y2=OZ-.96,y3=OZ-z1,D=z1-.928;\n"),
    (TREE, TREE.replace("(on the slab, not in it)", "(.03: on the ground)")),
]
ALL = [HEAD, WAYC, SLAB, KERB, STEP, WAY, PAVE, TREE]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--variant', type=int, choices=[1, 2], default=1)
    ap.add_argument('-o')
    a = ap.parse_args()
    t = open(a.src, encoding='utf8').read()
    bad = [(s[:60], t.count(s)) for s in ALL if t.count(s) != 1]
    if bad or '[heartlawn]' in t:
        sys.exit('anchors not exactly once (or already applied): %r' % bad)
    if a.check:
        print('ok: %d anchors, each exactly once' % len(ALL))
        return
    if not a.o:
        sys.exit('-o OUT or --check')
    out = os.path.realpath(a.o)
    if out.startswith('/home/user/name-town/') or out == os.path.realpath(a.src):
        sys.exit('refusing to write there')
    for old, new in (V1 if a.variant == 1 else V2):
        t = t.replace(old, new)
    open(out, 'w', encoding='utf8').write(t)
    print('wrote', out, 'variant', a.variant)


if __name__ == '__main__':
    main()
