#!/usr/bin/env python3
"""花畑の重さ・案6「全部表示＋遠くは簡単な花」（名前からできるまち）— merge patch.

User complaint: the summer sunflower / autumn cosmos fields thinned out a lot when the camera came down low.
Chosen fix (案6 of the comparison page /home/user/proposals/fieldweight/index.html), with the agreed rule:
  * a flower set (one FLI template) is DENSE when it has >= 60 stems per cell it occupies
    (the summer/autumn field has 480 a cell, the spring/winter field 120); anything sparser is SPARSE.
  1. thick summer/autumn field: every blossom is shown at every distance and angle (was 77% near -> 33% far,
     the rest shrinking away). The look (short stems, stem colour, heads x1.4) still blends with distance as before.
  2. sparse plants (single flowers on lawns, small clumps): main's low-and-far fade (e.lod) never thins them;
     dense e.lod sets (the spring/winter field) keep it as it is (only their stems thin there, every blossom stays).
  3. far flowers: while a thick-field template is more than 10 units from the eye (nearest point of its box,
     +-0.5 hysteresis), it is drawn with a simpler blossom (petal star of tips and valleys only, octahedron centre,
     open 3-sided stem: about 30 triangles a flower instead of 80). Both meshes share the instance matrices
     (so the reveal animates both) and the aF attribute and materials (so the look is the same shader).
No random number is drawn (the town's random stream and every layout are unchanged).

Usage:
  python3 fix_fieldweight.py [IN] -o OUT     apply to IN (default: the app's index.html), write OUT
  python3 fix_fieldweight.py [IN] --check    check every anchor occurs exactly once in IN; writes nothing
Nothing is written unless every anchor is found exactly once.
"""
import sys, hashlib

MAIN = '/home/user/name-town/index.html'
TAG = '[花畑の重さ 案6]'

R = []  # (name, old, new)

# 0. the field comment: what is shown now
R.append(('comment',
"""       their own colour; and 77% → 33% of the flowers shown. Each flower carries aF = (height of its head above the ground, a fixed hash) on its head, centre and stem
       alike; a flower whose hash is past the shown share shrinks away down its stem over a small band, so zooming never pops. Field flowers cast no shadows */""",
"""       their own colour. Every flower is shown at every distance and angle (""" + TAG + """: it was 77% → 33%, and a low view over the field showed the lawn through it;
       far away the field is drawn with a simpler blossom instead, see FARB). Each flower carries aF = (height of its head above the ground, a fixed hash) on its head,
       centre and stem alike. Field flowers cast no shadows */"""))

# 1. the thick field: no blossom shrinks away any more (the hash is in [0,1), so the old share 1.03 gave f = 1 exactly)
R.append(('share',
"float f=clamp((mix(.77,.33,vT)-aF.y)/.04+.5,0.,1.),L=mix(.45,.3,vT)*f;",
"float f=1.,L=mix(.45,.3,vT);"))

# 2. density of every flower set, by the cells its blossoms stand on
R.append(('density',
"    yield;FLI.forEach(e=>{\n",
"""    /* """ + TAG + """ the density rule: a flower set is dense with 60 or more stems a cell it stands on (the summer/autumn field has 480, the spring/winter field 120);
       sparser sets (single plants on lawns, small clumps) are never thinned. FARB: the simpler blossom a thick field is drawn with while it is far from the eye
       (the same star of petals with only its tips and valleys, a smaller octahedron centre, an open three-sided stem: about 30 triangles a flower instead of 80) */
    const FARD=10,FARB=(g,stem)=>{if(stem)return new THREE.CylinderGeometry(.0021,.0027,1,3,1,true).translate(0,-.5,0);
      if(g.type==='IcosahedronGeometry')return new THREE.OctahedronGeometry(.0115,0).scale(1,.6,1).translate(0,.004,0);
      const np=Math.round((g.attributes.position.count-2)/6),Rr=.034,seg=np*2,pos=[0,0,0],idx=[];
      /* the valleys sit further out than the round petal's waist, so the star covers the same area */
      for(let k=0;k<=seg;k++){const t=k/seg*Math.PI*2,r=Rr*(k%2?.8:1);pos.push(Math.cos(t)*r,(r/Rr)*(r/Rr)*.012,Math.sin(t)*r);if(k)idx.push(0,k+1,k)}
      const pg=new THREE.BufferGeometry();pg.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));pg.setIndex(idx);pg.computeVertexNormals();return pg};
    yield;FLI.forEach(e=>{
      const dense=e.list.length>0&&e.list.length/new Set(e.list.map(m=>Math.floor(m.elements[12]+.5)+','+Math.floor(m.elements[14]+.5))).size>=60;
"""))

# 3. main's low-and-far fade only for dense sets
R.append(('keep-sparse',
"if(e.lod&&e.list.length){const c=new THREE.Vector3();",
"if(e.lod&&e.list.length&&dense){const c=new THREE.Vector3();"))

# 4. the far blossoms of a thick field, switched per template by the distance to its box
R.append(('far',
"im.computeBoundingSphere();world.add(im);return im});",
"""im.computeBoundingSphere();world.add(im);return im});
      /* """ + TAG + """ far flowers: a twin of each part with the simpler blossom, sharing the instance matrices (so the reveal moves both), aF and the materials;
         drawn instead of the full flower while the field's box is more than FARD from the eye (with a little give, so it never flickers at the edge) */
      if(e.fa&&dense){const far=e.parts.map((pt,i)=>{const im=ims[i],l=new THREE.InstancedMesh(FARB(pt.g,pt.stem),pt.m,im.count);l.instanceMatrix=im.instanceMatrix;
          l.geometry.setAttribute('aF',im.geometry.attributes.aF);l.receiveShadow=true;l.userData.fl=1;l.computeBoundingSphere();l.visible=false;world.add(l);return l});
        const bx=new THREE.Box3(),v=new THREE.Vector3(),wb=new THREE.Box3();e.list.forEach(m=>bx.expandByPoint(v.setFromMatrixPosition(m)));bx.min.y-=.15;bx.max.y+=.05;let on=false;
        fade.push(()=>{const d=wb.copy(bx).applyMatrix4(ims[0].matrixWorld).distanceToPoint(camera.position),f=on?d>FARD-.5:d>FARD+.5;if(f===on)return;on=f;ims.forEach((im,i)=>{im.visible=!on;far[i].visible=on})})}"""))


def apply(src):
    bad = [(n, src.count(a)) for n, a, b in R if src.count(a) != 1]
    if bad:
        raise SystemExit('anchor not found exactly once: ' + ', '.join(f'{n} x{c}' for n, c in bad))
    for n, a, b in R:
        src = src.replace(a, b, 1)
    for n, a, b in R:  # every new text present once (no anchor swallowed another)
        assert src.count(b) == 1, n
    return src


def main(argv):
    args, out, check = [], None, False
    it = iter(argv)
    for a in it:
        if a == '--check': check = True
        elif a == '-o': out = next(it, None)
        elif a in ('-h', '--help'): print(__doc__); return 0
        else: args.append(a)
    inp = args[0] if args else MAIN
    src = open(inp, encoding='utf-8').read()
    print('in ', inp, hashlib.md5(src.encode('utf-8')).hexdigest())
    if TAG in src:
        raise SystemExit('already patched (' + TAG + ' found)')
    res = apply(src)
    if check:
        print('check ok: %d anchors, each exactly once' % len(R)); return 0
    if not out:
        raise SystemExit('give -o OUT (or --check)')
    open(out, 'w', encoding='utf-8').write(res)
    print('out', out, hashlib.md5(res.encode('utf-8')).hexdigest(), len(src), '->', len(res))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
