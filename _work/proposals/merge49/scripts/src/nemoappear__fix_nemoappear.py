#!/usr/bin/env python3
"""How the nemophila hill (春の花のじゅうたんの丘, nemoB) appears in the build reveal.

Main: the hill is one flower instance (FLI 'nemoHill|…') whose geometry is built in town coordinates with an identity
instance matrix, so the reveal's 'each flower grows about its own base' grows it about the town's origin (0,0,0):
it comes up out of the ground and slides in from the island's middle, under blossoms already blooming in place.

  --variant 1  咲きひろがる: the hill is ground (there from the start with its plot); each blossom then opens at its own spot,
               from nothing, with its own small random delay (a flower-field time-lapse).
  --variant 2  ほかの花畑と同じ: the hill is ground; the blossoms all grow in place together, as every other field's flowers do.
  --variant 3  丘の上から: the hill is ground; the blossoms open as a wave from the hill's crest down and out over its slopes
               (the blue spreading over みはらしの丘), with a little randomness.

Usage: fix_nemoappear.py --variant N [--src IN] [-o OUT] | --check
"""
import argparse, pathlib, sys

MAIN = '/home/user/name-town/index.html'

# the hill stays with the ground; the blossoms carry a flag for the reveal (v1, v3)
FLI_RV = ("im.receiveShadow=true;im.userData.fl=1;im.computeBoundingSphere();world.add(im);return im});",
          "im.receiveShadow=true;im.userData.fl=1;if(e.rv)Object.assign(im.userData,e.rv);im.computeBoundingSphere();world.add(im);return im});")
HILL = ("list:[new THREE.Matrix4()]});",
        "list:[new THREE.Matrix4()],rv:{rvStill:1}/* the hill is ground: there from the start of the reveal, with its plot */});")
NEMO = ("e={parts:[{g:NB.geo,m}],list:[],cl:[]};FLI.set('nemo',e)}",
        "e={parts:[{g:NB.geo,m}],list:[],cl:[],rv:{bloom:1}};FLI.set('nemo',e)}")
BL_DECL = ("const iu=[],isave=[],fp=new Map(),OG=new Map();",
           "const iu=[],isave=[],fp=new Map(),OG=new Map(),BL=[];")
BL_PUSH = ("any=1;const P=foot(bb);",
           "any=1;const P=foot(bb);/* a nemophila blossom opens on its own (bl) */if(im.userData.bloom){BL.push({im,i,wm,inv,g:gAt(Math.floor(P.x+N/2),Math.floor(P.z+N/2))});continue}")
ORDER = "const all=units.concat(iu);let mr=1;all.forEach(u=>{u.d=Math.hypot(u.P.x,u.P.z);if(u.d>mr)mr=u.d});all.forEach(u=>{u.k=u.d/mr});"
# blossom start times: the hill (all blossoms on one ground level) begins when the drop reaches its middle (k*S+.6), the blossoms
# open over .4 s each within the next .75 s, so the last is open before the reveal ends (1.05+.6+.75+.4 = 2.8 < DUR)
T0 = {1: "e.t0=b+.75*h(e)",
      3: "e.t0=b+.6*Math.hypot(w[12]-c.x,w[14]-c.z)/c.r+.15*h(e)"}
ORDER_NEW = ORDER + ("\n    /* [nemoappear] the nemophila blossoms: per hill, its middle and reach; each blossom's start (t0) */"
    "{const hg=new Map(),h=e=>{const x=Math.sin(e.i*12.9898+e.wm.elements[12]*78.233)*43758.5453;return x-Math.floor(x)};"
    "BL.forEach(e=>{let c=hg.get(e.g);if(!c)hg.set(e.g,c={x:0,z:0,n:0,r:1e-3,l:[]});const w=e.wm.elements;c.x+=w[12];c.z+=w[14];c.n++;c.l.push(e)});"
    "hg.forEach(c=>{c.x/=c.n;c.z/=c.n;c.l.forEach(e=>{const w=e.wm.elements;c.r=Math.max(c.r,Math.hypot(w[12]-c.x,w[14]-c.z))});const b=Math.min(1,Math.hypot(c.x,c.z)/mr)*S+.6;"
    "c.l.forEach(e=>{const w=e.wm.elements;%s})})}")
RET = ("return {W,kids,wholes,temps,srcs,hid,isave,units,iu,pops,",
       "return {W,kids,wholes,temps,srcs,hid,isave,units,iu,pops,bl:BL,")
MOVE = ("    dirty.forEach(im=>im.instanceMatrix.needsUpdate=true);",
        "    /* [nemoappear] each nemophila blossom opens about its own base from its own start */M.bl.forEach(e=>{if(e.st===2)return;const q=(t-e.t0)/.4,v=q>=1?2:q>0?1:0;if(!v&&e.st===0)return;e.st=v;\n"
        "      if(v===2)M.c.copy(e.inv).multiply(e.wm);else if(v){const w=e.wm.elements,g=Math.max(.002,oc(q));o.makeTranslation(w[12],w[13],w[14]).multiply(M.a.makeScale(g,g,g)).multiply(M.b.makeTranslation(-w[12],-w[13],-w[14]));M.c.copy(e.inv).multiply(o).multiply(e.wm)}\n"
        "      e.im.setMatrixAt(e.i,v?M.c:M.z);dirty.add(e.im)});\n"
        "    dirty.forEach(im=>im.instanceMatrix.needsUpdate=true);")


def reps(v):
    r = [FLI_RV, HILL]
    if v in (1, 3):
        r += [NEMO, BL_DECL, BL_PUSH, (ORDER, ORDER_NEW % T0[v]), RET, MOVE]
    return r


def apply(t, v):
    for a, b in reps(v):
        n = t.count(a)
        if n != 1:
            raise SystemExit('v%d: anchor found %d times: %s' % (v, n, a[:70]))
        t = t.replace(a, b)
    return t


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=[1, 2, 3])
    ap.add_argument('--src', default=MAIN)
    ap.add_argument('-o', '--out')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    t = pathlib.Path(a.src).read_text(encoding='utf8')
    if a.check:
        for v in (1, 2, 3):
            apply(t, v)
            print('variant %d: anchors ok' % v)
        return
    if not a.variant or not a.out:
        ap.error('--variant and -o are needed (or --check)')
    out = pathlib.Path(a.out).resolve()
    if str(out).startswith('/home/user/name-town'):
        sys.exit('refusing to write under /home/user/name-town')
    out.write_text(apply(t, a.variant), encoding='utf8')
    print('wrote', out)


main()
