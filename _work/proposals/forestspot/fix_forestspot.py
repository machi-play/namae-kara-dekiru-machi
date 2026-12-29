#!/usr/bin/env python3
"""深い森 in the reveal 「ぽよん」: no bare forest ground while the town comes down (later_list: 「森が出てくる前の時間で少し空き地が目立つ」).
In the reveal the buildings drop in from the middle outward (0 to 2 s); every plant (trees, bushes, flowers) waits until all of it has landed (T1, 2 s)
and only then grows, the middle first, over .8 s more. The woods of a forest town (fix_forestside: one side of the island, the outer third) are among the
last plants to grow, so for about 2.3 s, and alone for the last .5 s, the forest side is wide open ground in the forest floor's colour: an empty lot.
Each variant changes only when the woods' own plants (the instances standing on a woods plot, c.fw 1) grow; every other plant, and the end state, are as before:
  1 森が先に: the woods grow first, while the town is still coming down (from .3 s, all up by about 1.1 s), the middle first
  2 町といっしょに: each woods plant grows as the buildings at its distance from the middle touch down, so the woods fill in with the town's own wave
  3 苗木から: every woods tree stands from the start as a sapling a third of its height and grows up with the town's wave (as 2); the low plants under
     the trees and along the woods' edge are there from the start at full size
Apply after the chosen forest chain (any fix_forest.py variant): main -> fix_forest.py --variant N -> fix_forest2.py -> fix_forestside.py --variant 2 -> fix_forestspot.py
usage: fix_forestspot.py --variant 1|2|3 --src IN -o OUT  |  --check --src IN"""
import argparse, os, sys
MAIN = '/home/user/name-town/index.html'

NEED = "c.fw===1"   # fix_forestside.py has marked the woods plots

# --- which instanced plants stand on a woods plot (and, 3, which of them are the low plants) ---
A_IU = ("iu.forEach(u=>{const im=u.grp?u.grp[0].im:u.im,w=u.grp?null:u.wm.elements;u.plant=!!(im.userData.fl||im.userData.plant)&&(!w||onG({x:w[12],y:w[13],z:w[14]}));"
        "if(u.plant&&w)u.PB=new THREE.Vector3(w[12],w[13],w[14])});")
WD = ("\n    /* [forestspot] a plant standing on a woods plot of a forest town (fix_forestside's c.fw 1) is the woods' own: it grows on the woods' clock (pose), not after the town has landed */\n"
      "    iu.forEach(u=>{if(!u.PB)return;const c=rvL.C[Math.floor(u.PB.x+N/2)]?.[Math.floor(u.PB.z+N/2)];u.wd=!!c&&c.fw===1&&c.o?.k==='t'")
WS = (";\n      /* 3: its low plants (the bush models: under the trees and the 林縁) are there from the start */"
      "if(u.wd)u.ws=['bush','bushL'].some(k=>MODELS[k]?.parts.some(pt=>pt.g===u.im.geometry))")
def b_iu(v):
    return A_IU + WD + (WS if v == 3 else '') + "});"

# --- the woods' clock ---
A_POSE = "if(u.plant){const q=cl((t-T1-u.k*.35)/.45);if(q<=0)return false;if(q>=1)return 2;const e=Math.max(.002,oc(q)),B=u.PB||P;"
B_POSE = {
 1: ("if(u.plant){/* [forestspot] 1: the woods grow first, while the town comes down (from .3 s at the middle side, all up by about 1.1 s) */"
     "const q=cl((t-(u.wd?u.k*.6:T1+u.k*.35))/.45);if(q<=0)return false;if(q>=1)return 2;const e=Math.max(.002,oc(q)),B=u.PB||P;"),
 2: ("if(u.plant){/* [forestspot] 2: a woods plant grows as the buildings at its distance from the middle touch down (u.k*S+.4), so the woods fill in with the town */"
     "const q=cl((t-(u.wd?u.k*S+.4:T1+u.k*.35))/.45);if(q<=0)return false;if(q>=1)return 2;const e=Math.max(.002,oc(q)),B=u.PB||P;"),
 3: ("if(u.plant){/* [forestspot] 3: the woods' low plants are there from the start; each woods tree stands from the start as a sapling a third of its height\n"
     "      and grows up as the buildings at its distance from the middle touch down (u.k*S+.4) */if(u.ws)return 2;"
     "const q=cl((t-(u.wd?u.k*S+.4:T1+u.k*.35))/.45);if(q<=0&&!u.wd)return false;if(q>=1)return 2;const e=Math.max(.002,u.wd?.33+.67*oc(q):oc(q)),B=u.PB||P;"),
}
# --- the reveal's own description ---
A_DOC = "     once the town has come down they grow in place from their own base, the middle first."
B_DOC = {
 1: A_DOC + " The woods of a forest town grow first, while the town comes down ([forestspot]).",
 2: A_DOC + " The woods of a forest town grow with the town, as the buildings near them touch down ([forestspot]).",
 3: A_DOC + " The woods of a forest town stand from the start as saplings over their low plants and grow up with the town ([forestspot]).",
}

def apply(t, v):
    if NEED not in t:
        sys.exit('refusing: apply fix_forestside.py first (c.fw not found)')
    R = [(A_IU, b_iu(v)), (A_POSE, B_POSE[v]), (A_DOC, B_DOC[v])]
    for a, _ in R:
        n = t.count(a)
        if n != 1:
            sys.exit('anchor x%d: %s' % (n, a[:70]))
    for a, b in R:
        t = t.replace(a, b)
    return t, len(R)

p = argparse.ArgumentParser()
p.add_argument('--variant', type=int, choices=(1, 2, 3))
p.add_argument('--src', default=MAIN)
p.add_argument('-o')
p.add_argument('--check', action='store_true')
a = p.parse_args()
t = open(a.src, encoding='utf8').read()
if a.check:
    for v in (1, 2, 3):
        _, n = apply(t, v)
        print('check ok: variant %d (%d anchors)' % (v, n))
    sys.exit()
if not a.variant:
    sys.exit('refusing: give --variant 1|2|3')
if not a.o:
    sys.exit('refusing: give -o OUT')
if os.path.realpath(a.o).startswith('/home/user/name-town/'):
    sys.exit('refusing: never write into the main app folder')
out, n = apply(t, a.variant)
open(a.o, 'w', encoding='utf8').write(out)
print('wrote', a.o, '(variant %d, %d anchors)' % (a.variant, n))
