#!/usr/bin/env python3
"""ふれあい牧場の入口: the petting farm (the small village's zoo) had the zoo's car driveway in front of its gate
(the street's asphalt in a ramp over a dropped kerb). For the farm only (school, zoo, city hall keep theirs):
  --variant 0  unchanged (the driveway ramp)
  --variant 1  a way in on foot: no driveway, the pavement and its kerb run on unbroken past the gate;
               the farm's own path runs on through the gate to the pavement, level with it
  --variant 2  as 1, with a small paved forecourt in the farm's path stone from just inside the gate to the pavement
No lamp post stands in front of the gate in any variant.
usage: fix_farmentry.py [--variant N] --check | [--variant N] [--src IN] -o OUT   (never writes under /home/user/name-town)"""
import sys, os
MAIN = os.path.realpath('/home/user/name-town/index.html')
COMMON = [
    # the farm looks up its own way in (LMG.farm), not the zoo's driveway
    ("sp=LMG[R.lm]||{}", "sp=LMG[R.lm==='zoo'&&T.fx.has('small')?'farm':R.lm]||{}"),
    ("zoo:{r:[-.3,.3],k:.041,top:.006/* chosen: driveway only, no car park */},",
     "zoo:{r:[-.3,.3],k:.041,top:.006/* chosen: driveway only, no car park */},farm:{w:.44,lv:1/* the petting farm (the small village's zoo) is walked into: it lays its own path on to the pavement, whose kerb runs on unbroken; no lamp in front of its gate */},"),
    # a landmark that lays its own way in and has no driveway: nothing drawn for it here
    ("if(!a||a.sp.own||a.sea!==undefined||!a.fo.d)return;", "if(!a||a.sp.own||a.sp.lv&&!a.sp.rs||a.sea!==undefined||!a.fo.d)return;"),
]
PATH = "B(.32,.035,1.9,'#e2d6bd',0,0,0,{},false);"
PE = "const PE=1+(lgWay(curRef)||0)-.002;"
VAR = {
    1: COMMON + [(PATH, "/* [farmentry] a way in on foot: the path runs on through the gate (and over any forecourt, lgWay) to 2 mm short of the street's pavement, level with it */" + PE
                  + "B(.32,.035,PE+.95,'#e2d6bd',0,0,(PE-.95)/2,{},false);")],
    2: COMMON + [(PATH, "/* [farmentry] a way in on foot: the path to just inside the gate, then a small paved forecourt round the gate's posts in the same stone, on (over any forecourt, lgWay) to 2 mm short of the street's pavement, level with it */" + PE
                  + "B(.32,.035,1.775,'#e2d6bd',0,0,-.0625,{},false);B(.64,.035,PE-.825,'#e2d6bd',0,0,(PE+.825)/2,{},false);")],
}
def apply(t, v):
    if v == 0: return t
    for a, b in VAR[v]:
        n = t.count(a)
        assert n == 1, f'anchor found {n} times: {a[:70]}'
        t = t.replace(a, b)
    return t
a = sys.argv[1:]
v = int(a[a.index('--variant')+1]) if '--variant' in a else 1
if v not in (0, *VAR): sys.exit(f'no variant {v}')
src = a[a.index('--src')+1] if '--src' in a else MAIN
t = open(src, encoding='utf-8').read()
if '--check' in a:
    for k in VAR: apply(t, k)
    print('ok'); sys.exit()
if '-o' not in a: sys.exit(__doc__)
out = os.path.realpath(a[a.index('-o')+1])
if out == MAIN or out.startswith('/home/user/name-town/'): sys.exit('refusing to write under /home/user/name-town')
open(out, 'w', encoding='utf-8').write(apply(t, v)); print('wrote', out)
