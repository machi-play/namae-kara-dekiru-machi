#!/usr/bin/env python3
"""[acaciasnow] the zoo's acacia in winter (giraffe enclosure). In main its winter crown is the summer crown recoloured
near-white: two smooth flattened spheres, then whitened all over again by the snow shader, so it reads as a pale plate
or a mushroom on dark sticks rather than a tree under snow. Summer/spring/autumn are untouched.

  python3 fix_acaciasnow.py --variant N [--src FILE] [-o OUT]   write the patched app (OUT required unless --src is not main)
  python3 fix_acaciasnow.py --check [--src FILE]                verify every anchor occurs exactly once; writes nothing

  --variant 0  the app unchanged (現在)
  --variant 1  常緑のまま: the same two-tier crown and size as in summer, but kept evergreen (winter olive) and faceted like the
               town's winter camphor / chinquapin crowns; the app's own snow lies only on its upward faces, rims and undersides stay green
  --variant 2  落葉の枝: bare, as the ニセアカシア (Robinia, the tree Japan calls アカシア) stands in winter: the crooked trunk and limbs
               carry on into secondaries and fans of fine twigs, the snow lying along their upper sides (like the town's winter keyaki)
  --variant 3  段になった傘: the umbrella thorn's layered crown: three flat evergreen pads at stepped heights, each limb running up
               into its own pad; each pad carries its own snow cap, the dark green under each tier shows between them.
               The middle pad keeps clear of the feeding hut's roof (x < .86 in the zoo frame; the roof starts at .88), so the top-down
               snow map no longer counts that roof corner as sheltered and it is snowed all over

Every replacement is exact-once. The crown footprint stays inside the summer crown's (so the giraffe's head and the
underCrown tuft rule [.66,-1.02,.26] are unaffected; tufts are not drawn in winter anyway). No town random stream is used.
"""
import argparse, hashlib, os, sys

MAIN = '/home/user/name-town/index.html'
D = os.path.dirname(os.path.abspath(__file__))

A_ACACIA = (
    "        {/* acacia: a crooked trunk splitting into limbs under a broad flat crown */const ax=.66,az=-1.02,tc='#7a5a3c',lc=winter?'#e9eef2':'#6fb24e';CY(.02,.03,.42,7,tc,ax,.03,az);\n"
    "          [[-.6,.4],[.7,-.3],[0,.9],[.4,.6]].forEach(([a,b])=>rod(ax,.42,az,ax+a*.15,.58,az+b*.12,.013,tc));\n"
    "          add(SPH(.26,16,10).scale(1,.24,.8),lc,ax,.62,az,{flatShading:true});add(SPH(.17,12,8).scale(1,.3,.9),lc,ax+.06,.67,az+.02,{flatShading:true})}\n")

# the town's lumpy faceted crown (winter evergreens), made reachable from the landmarks for variants 1 and 3
A_LUMP = "    const lump=(r,sx,sy,sz,x,y,z,q)=>{const g=new THREE.IcosahedronGeometry(r,1),"
R_LUMP = "    const lump=WT.lump=(r,sx,sy,sz,x,y,z,q)=>{const g=new THREE.IcosahedronGeometry(r,1),"

HEAD = ("        {/* acacia: a crooked trunk splitting into limbs under a broad flat crown */const ax=.66,az=-1.02,tc='#7a5a3c';CY(.02,.03,.42,7,tc,ax,.03,az);\n"
        "          [[-.6,.4],[.7,-.3],[0,.9],[.4,.6]].forEach(([a,b])=>rod(ax,.42,az,ax+a*.15,.58,az+b*.12,.013,tc));\n"
        "          if(!winter){add(SPH(.26,16,10).scale(1,.24,.8),'#6fb24e',ax,.62,az,{flatShading:true});add(SPH(.17,12,8).scale(1,.3,.9),'#6fb24e',ax+.06,.67,az+.02,{flatShading:true})}\n")

# a clump: the town's lump (corners jittered, faces closed), its normals per face so the snow lies on the upward facets only
CLUMP = "const q=rng(0xacac),clump=(r,sx,sy,sz,x,y,z)=>{const ge=WT.lump(r,sx,sy,sz,0,0,0,q);ge.computeVertexNormals();return add(ge,'#557f45',ax+x,y,az+z,{flatShading:true})};"

V = {
  1: HEAD +
     "          else{/* winter: the same two-tier crown, but evergreen (winter olive) and faceted; the app's snow lies on its upward faces only, the rims and undersides stay green */" + CLUMP + "\n"
     "            clump(.26,1,.28,.8,0,.62,0);clump(.17,1,.32,.9,.06,.67,.02)}}\n",
  2: HEAD +
     "          else{/* winter: bare, as the ニセアカシア (the tree Japan calls アカシア) stands in winter: each limb (and a fifth toward the back) carries on into crooked secondaries and fans of fine twigs; the app's snow lies along their upper sides */\n"
     "            const q=rng(0xacac),fan=(x,y,z,h,n,L)=>{for(let k=0;k<n;k++){const b=h+(k-(n-1)/2)*.6+(q()-.5)*.3,l=L*(.8+q()*.4);rod(x,y,z,x+Math.cos(b)*l,y+l*(.15+q()*.3),z+Math.sin(b)*l,.0035,tc)}};\n"
     "            rod(ax,.4,az,ax-.04,.57,az-.11,.011,tc);[[-.6,.4],[.7,-.3],[0,.9],[.4,.6],[-.27,-.92]].forEach(([a,b])=>{const ex=ax+a*.15,ez=az+b*.12,h=Math.atan2(b*.12,a*.15),\n"
     "              h2=h+(q()-.5)*.5,fx=ex+Math.cos(h2)*.07,fy=.6+q()*.03,fz=ez+Math.sin(h2)*.07;rod(ex,.58,ez,fx,fy,fz,.009,tc);fan(fx,fy,fz,h2,3,.04);\n"
     "              [-1,1].forEach(s=>{const t=.3+q()*.4,sx=ex+(fx-ex)*t,sy=.58+(fy-.58)*t,sz=ez+(fz-ez)*t,h3=h2+s*(.7+q()*.3),gx=sx+Math.cos(h3)*.055,gy=sy+.02+q()*.02,gz=sz+Math.sin(h3)*.055;\n"
     "                rod(sx,sy,sz,gx,gy,gz,.006,tc);fan(gx,gy,gz,h3,2,.035)})})}}\n",
  3: HEAD +
     "          else{/* winter: the umbrella thorn's layered crown: three flat evergreen pads at stepped heights, each limb running up into a pad (the middle one drawn back toward the trunk, clear of the feeding hut's roof, so the roof is not left sheltered from the snow); the snow lies on each tier, the dark green under it shows between them */" + CLUMP + "\n"
     "            rod(ax+.105,.58,az-.036,ax+.06,.635,az-.09,.011,tc);rod(ax+.06,.58,az+.072,ax+.03,.69,az+.06,.011,tc);\n"
     "            [[.11,1.3,.32,1.1,-.1,.575,.05],[.1,1.25,.34,1.1,.06,.635,-.09],[.1,1.3,.34,1.1,.03,.7,.06]].forEach(([r,sx,sy,sz,x,y,z])=>clump(r,sx,sy,sz,x,y,z))}}\n",
}
VARIANTS = [0] + sorted(V)


def edits(v):
    if v == 0:
        return []
    out = [(A_ACACIA, V[v])]
    if 'WT.lump' in V[v]:
        out.append((A_LUMP, R_LUMP))
    return out


def check(src):
    ok = True
    for a in (A_ACACIA, A_LUMP):
        n = src.count(a)
        print(('ok ' if n == 1 else 'BAD') + f' x{n}: {a.strip()[:70]}')
        ok &= n == 1
    return ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=VARIANTS)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--src', default=MAIN)
    ap.add_argument('-o', '--out')
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    print('src', a.src, hashlib.md5(src.encode()).hexdigest())
    if a.check:
        sys.exit(0 if check(src) else 1)
    if a.variant is None:
        ap.error('--variant N or --check')
    out = a.out or a.src
    if os.path.realpath(out) == os.path.realpath(MAIN) or os.path.realpath(out).startswith('/home/user/name-town/'):
        sys.exit('refusing to write the main app (/home/user/name-town/); give -o OUT elsewhere')
    if not check(src):
        sys.exit('anchors do not match')
    for x, y in edits(a.variant):
        src = src.replace(x, y)
    open(out, 'w', encoding='utf-8').write(src)
    print('wrote', out, 'variant', a.variant, hashlib.md5(src.encode()).hexdigest())


if __name__ == '__main__':
    main()
