#!/usr/bin/env python3
"""benchsnow: 「ベンチに雪を積もらせないで」 -- in winter no snow settles on the town's benches.

How snow works: applySnow() gives every mesh whose own userData, or any parent's, has nosnow a clean, unpatched copy
of its material (NOSN). Since the lhsnow fix this also holds for cached mat() materials that a snowed part has already
patched (SNP), so it works for shared materials and for the 2nd and later towns of a session. A marked mesh still
stands in the top-down height map, so a bench still shelters the paving under it as before.

The fix: one shared helper, benchG(p,x,y,z,ry), makes a bench's group (placed and turned in p) and marks it nosnow.
Every bench builder puts its whole bench (seat, back, legs) in one:
  - park (wooden slatted benches), observation tower plaza, lookout / view benches (iron ends), the lookout's rest-house
    bench (東屋), fountain square (plain thick backless benches on the stone ring), heart plaza (park benches with
    sitters), zoo entrance, station platform, bus stops and station square (benchZ), library ring bench (木陰の丸ベンチ:
    seat ring and its stone base), city hall, hospital garden, stadium plaza, the lake shore's two benches.
  - the lake shore's benches went into the world's colour batches (shared with the pier); they are now meshes of their
    own (same geometry, same cached materials) in a benchG group.
  - parts that were made by B()/add() straight into the landmark group are moved into the bench's group (the group
    sits at the parent's origin unturned, so nothing moves).
Sitters on a bench were already kept clear of snow (userData.person) and are unchanged. The ground, paving, lamps,
hedges, roofs and everything else keep their snow. The snow comment that listed benches is updated.

  --check      only verify that every anchor occurs exactly once (nothing written)
  --src SRC    the app file to read (required)
  -o DST       where to write (required unless --check; never into the main app's folder)
  --variant 1  accepted (the only variant)

usage: python3 fix_benchsnow.py --src SRC -o DST   |   python3 fix_benchsnow.py --src SRC --check
Every replacement must match exactly once or nothing is written.
"""
import sys, os

MAIN_DIR = '/home/user/name-town'
REPS = [
    # the snow comment: benches no longer among what the snow lies on
    ("hoods, awnings, benches, car roofs,",
     "hoods, awnings, car roofs,"),
    ("not on water, people, lit glass or the cleared roads */",
     "not on water, people, benches, lit glass or the cleared roads */"),
    # the shared helper
    ("&&!(m.roughness<.12)/* glossy still water (a hot spring, a pool, a basin) melts it or takes it in */;",
     "&&!(m.roughness<.12)/* glossy still water (a hot spring, a pool, a basin) melts it or takes it in */;"
     "/* a bench (seat, back, legs) is built in a group of its own that keeps no snow: benches are swept to be sat on. benchG(p) alone: at p's origin, unturned, for parts made in p and moved into it */"
     "const benchG=(p,x=0,y=0,z=0,ry=0)=>{const b=new THREE.Group();b.position.set(x,y,z);b.rotation.y=ry;b.userData.nosnow=1;p.add(b);return b};"),
    # lake shore: meshes of their own instead of the world's colour batches
    ("box(.15,.012,.05,x,gy+.04,z,'#a47e54',{},ry2);box(.15,.04,.01,x-Math.cos(a)*.025,gy+.055,z-Math.sin(a)*.025,'#a47e54',{},ry2);[-1,1].forEach(e=>box(.012,.04,.045,x-Math.sin(a)*e*.06,gy,z+Math.cos(a)*e*.06,'#5b4a3c',{},ry2))",
     "/* meshes of their own (not the world's colour batches) so the bench can keep no snow */const b=benchG(world),bx=(w,h,d,px,py,pz,c)=>{const m=new THREE.Mesh(TR(new THREE.BoxGeometry(w,h,d),px,py+h/2,pz,ry2),mat(c));m.castShadow=m.receiveShadow=true;b.add(m)};"
     "bx(.15,.012,.05,x,gy+.04,z,'#a47e54');bx(.15,.04,.01,x-Math.cos(a)*.025,gy+.055,z-Math.sin(a)*.025,'#a47e54');[-1,1].forEach(e=>bx(.012,.04,.045,x-Math.sin(a)*e*.06,gy,z+Math.cos(a)*e*.06,'#5b4a3c'))"),
    # park
    ("const bench=(x,z,ry,y0)=>{const bg=new THREE.Group();bg.position.set(x,y0,z);bg.rotation.y=ry;g.add(bg);",
     "const bench=(x,z,ry,y0)=>{const bg=benchG(g,x,y0,z,ry);"),
    # stadium plaza
    ("B(.12,.012,.04,SC.bench,px,Y0+.03,pz,{},false);[-1,1].forEach(s=>B(.012,.03,.032,'#7a6a58',px+s*.045,Y0,pz,{},false))",
     "benchG(g).add(B(.12,.012,.04,SC.bench,px,Y0+.03,pz,{},false),...[-1,1].map(s=>B(.012,.03,.032,'#7a6a58',px+s*.045,Y0,pz,{},false)))"),
    # observation tower plaza
    ("const b=new THREE.Group();b.position.set(px,.064,pz);b.rotation.y=ry;g.add(b);",
     "const b=benchG(g,px,.064,pz,ry);"),
    # lookout / view benches
    ("const b=new THREE.Group();b.position.set(px,py,pz);b.rotation.y=ry;vg.add(b);",
     "const b=benchG(vg,px,py,pz,ry);"),
    # the lookout's rest-house bench (the low table stays as it is)
    ("B(.3,.02,.08,wood,sx,.08,sz-.12);[-1,1].forEach(e=>B(.02,.048,.06,woodD,sx+e*.12,.032,sz-.12));",
     "benchG(g).add(B(.3,.02,.08,wood,sx,.08,sz-.12),...[-1,1].map(e=>B(.02,.048,.06,woodD,sx+e*.12,.032,sz-.12)));"),
    # fountain square
    ("b=new THREE.Group();b.position.set(px,0,pz);b.rotation.y=-a+Math.PI/2;g.add(b);",
     "b=benchG(g,px,0,pz,-a+Math.PI/2);"),
    # heart plaza (the sitters are added to the bench and stay as they were)
    ("const b=new THREE.Group();b.position.set(px,Y0,pz);b.rotation.y=ry;g.add(b);",
     "const b=benchG(g,px,Y0,pz,ry);"),
    # zoo entrance
    ("const h=new THREE.Group();h.position.set(bx,.03,bz);h.rotation.y=ry;g.add(h);",
     "const h=benchG(g,bx,.03,bz,ry);"),
    # station platform
    ("[-.42,.16].forEach(x=>{B(.16,.012,.045,'#7aa6d8',x,.19,PZ+.05);B(.16,.04,.008,'#7aa6d8',x,.2,PZ+.074);[-1,1].forEach(s=>B(.01,.05,.04,stl,x+s*.07,.14,PZ+.05))});",
     "[-.42,.16].forEach(x=>benchG(g).add(B(.16,.012,.045,'#7aa6d8',x,.19,PZ+.05),B(.16,.04,.008,'#7aa6d8',x,.2,PZ+.074),...[-1,1].map(s=>B(.01,.05,.04,stl,x+s*.07,.14,PZ+.05))));"),
    # bus stop and station square benches
    ("bench=(bx,bz,yp)=>{B(.12,.01,.04,'#7d858f',bx,yp+.058,bz);[-.045,.045].forEach(o=>B(.01,.058,.03,'#7d858f',bx+o,yp,bz))},",
     "bench=(bx,bz,yp)=>benchG(g).add(B(.12,.01,.04,'#7d858f',bx,yp+.058,bz),...[-.045,.045].map(o=>B(.01,.058,.03,'#7d858f',bx+o,yp,bz))),"),
    ("benchZ=(bx,bz,yp)=>{B(.04,.01,.12,'#7d858f',bx,yp+.058,bz);[-.045,.045].forEach(o=>B(.03,.058,.01,'#7d858f',bx,yp,bz+o))},",
     "benchZ=(bx,bz,yp)=>benchG(g).add(B(.04,.01,.12,'#7d858f',bx,yp+.058,bz),...[-.045,.045].map(o=>B(.03,.058,.01,'#7d858f',bx,yp,bz+o))),"),
    # library ring bench: the stone base and the timber seat ring
    ("add(RG(.136,.2,.047,ST-.016),sb,PX,0,PZ,E(sb,.1));add(RG(.128,.214,ST-.016,ST),'#b07a4c',PX,0,PZ);",
     "benchG(g).add(add(RG(.136,.2,.047,ST-.016),sb,PX,0,PZ,E(sb,.1)),add(RG(.128,.214,ST-.016,ST),'#b07a4c',PX,0,PZ));"),
    # city hall
    ("const b=new THREE.Group();b.position.set(px,py,pz);b.rotation.y=ry;g.add(b);",
     "const b=benchG(g,px,py,pz,ry);"),
    # hospital garden
    ("const b=new THREE.Group();b.position.set(px,0,pz);b.rotation.y=ry;g.add(b);",
     "const b=benchG(g,px,0,pz,ry);"),
]


def main(a):
    src = dst = None
    check = False
    i = 0
    while i < len(a):
        x = a[i]
        if x == '--src': src = a[i + 1]; i += 2
        elif x == '-o': dst = a[i + 1]; i += 2
        elif x == '--variant':
            if a[i + 1] != '1': sys.exit('--variant: only 1 exists')
            i += 2
        elif x == '--check': check = True; i += 1
        else: sys.exit('unknown argument: ' + x)
    if not src:
        sys.exit('--src is required')
    t0 = open(src, encoding='utf-8').read()
    t, bad = t0, []
    for o, n in REPS:
        c = t.count(o)
        if c != 1:
            bad.append((c, o))
            continue
        t = t.replace(o, n)
    if bad:
        for c, o in bad:
            print('anchor x%d: %s' % (c, o[:90]))
        sys.exit(1)
    if check:
        print('check ok: %d anchors, each exactly once' % len(REPS))
        return
    if not dst:
        sys.exit('-o is required')
    rd = os.path.realpath(dst)
    md = os.path.realpath(MAIN_DIR)
    if rd == md or rd.startswith(md + os.sep):
        sys.exit('refusing to write into the main app folder ' + MAIN_DIR)
    assert t.count('\n') == t0.count('\n')
    open(dst, 'w', encoding='utf-8').write(t)
    print('wrote', dst)


if __name__ == '__main__':
    main(sys.argv[1:])
