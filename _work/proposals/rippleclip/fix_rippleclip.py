#!/usr/bin/env python3
"""fix_rippleclip: a tap's effects stay over the island (島の外にまで効果を出さない).

Cause: the tap reactions draw their own marks (the rings that spread round a boat or on a pond, the bursts of drops, petals,
leaves and sparks, the soft glows, the snow off a tree, the steam, the window light ...) with plain materials that ignore the
island's bounds. A boat's rings grow to .875 across (R0 .5 x 1.75) and a boat may lie .3 from the island's outer edge, so the
outer rings overhang the edge of the sea and are drawn over the island's dark side wall, in the air beyond the block.

Fix: every material a tap reaction makes takes the island's own clipping planes (CLIP: the four sides of the island's square,
at N/2, the planes the cars, the lamp pools and the trees already use), so nothing of it is drawn past the edge; inside the
island it looks exactly as before. A clipped point (a drop, a spark) is kept or dropped whole, so the aerial shell a barge
fires on a tap (rxShell) opens far enough in from the edge (.5, its sparks' reach) that its whole flower stays over the island.

Order: after fix_boatgap.py (花火の船を沖へ) or on the plain app; the two touch different lines.

  python3 fix_rippleclip.py --check [--src IN.html]
  python3 fix_rippleclip.py --src IN.html -o OUT.html     (refuses to write into /home/user/name-town/)

Every replacement is exact-once.
"""
import argparse, hashlib, os, sys

MAIN = '/home/user/name-town/index.html'
FORBID = os.path.realpath('/home/user/name-town')
C = 'clippingPlanes:CLIP'

EDITS = [
    # 船: the three rings round a tapped boat
    ("new THREE.MeshBasicMaterial({color:'#ffffff',transparent:true,opacity:0,depthWrite:false}));m.position.set(c.x,c.y+.008",
     "new THREE.MeshBasicMaterial({color:'#ffffff',transparent:true,opacity:0,depthWrite:false," + C + "}));m.position.set(c.x,c.y+.008"),
    # rings on the water at a point (the koi pond)
    ("new THREE.MeshBasicMaterial({color:'#ffffff',transparent:true,opacity:0,depthWrite:false}));m.position.set(c.x,c.y+.006",
     "new THREE.MeshBasicMaterial({color:'#ffffff',transparent:true,opacity:0,depthWrite:false," + C + "}));m.position.set(c.x,c.y+.006"),
    # a burst of small soft dots (drops, spray, petals, leaves, sparks)
    ("sizeAttenuation:true}),pts=new THREE.Points(geo,m)",
     "sizeAttenuation:true," + C + "}),pts=new THREE.Points(geo,m)"),
    # a soft glow at a point of a thing (lamps, a window)
    ("new THREE.SpriteMaterial({map:rxGlowT(),color:col,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,opacity:0})",
     "new THREE.SpriteMaterial({map:rxGlowT(),color:col,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,opacity:0," + C + "})"),
    # the lighthouse's flash by day
    ("new THREE.SpriteMaterial({map:rxGlowT(),color:'#ffe9b0',transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,opacity:0})",
     "new THREE.SpriteMaterial({map:rxGlowT(),color:'#ffe9b0',transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,opacity:0," + C + "})"),
    # the lighthouse's flash after dark
    ("new THREE.SpriteMaterial({map:rxGlowT(),transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,opacity:0}));s.visible=false;s.renderOrder=4;s.position.copy(pv.position)",
     "new THREE.SpriteMaterial({map:rxGlowT(),transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,opacity:0," + C + "}));s.visible=false;s.renderOrder=4;s.position.copy(pv.position)"),
    # motes and paper birds
    ("const m=new THREE.MeshBasicMaterial({color:cols[k%cols.length],transparent:true,opacity:0,side:THREE.DoubleSide,depthWrite:false})",
     "const m=new THREE.MeshBasicMaterial({color:cols[k%cols.length],transparent:true,opacity:0,side:THREE.DoubleSide,depthWrite:false," + C + "})"),
    # 雪の木: the clump of snow and its puff
    ("sm2=new THREE.MeshStandardMaterial({color:'#f6f9fc',roughness:.9,flatShading:true})",
     "sm2=new THREE.MeshStandardMaterial({color:'#f6f9fc',roughness:.9,flatShading:true," + C + "})"),
    ("new THREE.MeshBasicMaterial({color:'#eef4fa',transparent:true,depthWrite:false}),n)",
     "new THREE.MeshBasicMaterial({color:'#eef4fa',transparent:true,depthWrite:false," + C + "}),n)"),
    # a bell's rings of sound
    ("new THREE.MeshBasicMaterial({color:'#fff3d6',transparent:true,opacity:0,depthWrite:false,side:THREE.DoubleSide})",
     "new THREE.MeshBasicMaterial({color:'#fff3d6',transparent:true,opacity:0,depthWrite:false,side:THREE.DoubleSide," + C + "})"),
    # 家の明かり: the lit window
    ("polygonOffsetUnits:-2,side:THREE.DoubleSide}),me=new THREE.Mesh(g,mt)",
     "polygonOffsetUnits:-2,side:THREE.DoubleSide," + C + "}),me=new THREE.Mesh(g,mt)"),
    # 湯けむり: the steam's puffs (a clone copies the planes by value: give it the live ones)
    ("const s=new THREE.Sprite(sp0.material.clone());",
     "const s=new THREE.Sprite(Object.assign(sp0.material.clone(),{" + C + "}));"),
    # 噴水: the tall jet
    ("new THREE.MeshStandardMaterial({color:'#f2f9fc',transparent:true,opacity:.62,roughness:.05,depthWrite:false})",
     "new THREE.MeshStandardMaterial({color:'#f2f9fc',transparent:true,opacity:.62,roughness:.05,depthWrite:false," + C + "})"),
    # 本の像: the riffled pages
    ("const RXPM=new THREE.MeshStandardMaterial({color:'#ffffff',emissive:'#ffffff',emissiveIntensity:.5,roughness:.8,side:THREE.DoubleSide})",
     "const RXPM=new THREE.MeshStandardMaterial({color:'#ffffff',emissive:'#ffffff',emissiveIntensity:.5,roughness:.8,side:THREE.DoubleSide," + C + "})"),
    # a barge's shell on a tap: it opens at least .5 (its sparks' reach) in from the island's edge, so its flower is whole
    ("const p=rxWP(b),top=new THREE.Vector3(p.x+(Math.random()-.5)*.4,p.y+1.7+Math.random()*.3,p.z+(Math.random()-.5)*.4)",
     "const p=rxWP(b),e=CLIP[0].constant-.5,cl=v=>Math.max(-e,Math.min(e,v)),top=new THREE.Vector3(cl(p.x+(Math.random()-.5)*.4),p.y+1.7+Math.random()*.3,cl(p.z+(Math.random()-.5)*.4))"),
]


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--check', action='store_true', help='only verify the anchors')
    ap.add_argument('--src', default=MAIN)
    ap.add_argument('-o', '--out')
    a = ap.parse_args()
    src = open(a.src, encoding='utf8').read()
    print('md5 src', hashlib.md5(src.encode('utf8')).hexdigest())
    bad = [o for o, _ in EDITS if src.count(o) != 1]
    for o in bad:
        print('anchor x%d: %r' % (src.count(o), o[:90]))
    if bad:
        sys.exit(1)
    if a.check:
        print(len(EDITS), 'anchors OK')
        return
    if not a.out:
        sys.exit('-o OUT is required')
    out = os.path.realpath(a.out)
    if out == FORBID or out.startswith(FORBID + os.sep):
        sys.exit('refusing to write under ' + FORBID)
    for o, n in EDITS:
        src = src.replace(o, n)
    open(out, 'w', encoding='utf8').write(src)
    print('wrote', out, hashlib.md5(src.encode('utf8')).hexdigest())


if __name__ == '__main__':
    main()
