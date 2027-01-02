#!/usr/bin/env python3
"""fix_lampglow.py - the glow round a lamp on a post is cut by what stands in it.

A lamp's glow is a flat additive sprite facing the eye, centred in the light, drawn with the depth test. Whatever stands within its
reach passes through that flat face and cuts it with a hard line:
  * the lamp's own post: below the globe the post meets the face on a slant, so above the slant the glow is added over the post
    (lighter) and below it the post is in front of the face and gets none (dark): a hard diagonal split across the post;
  * the ground, a terrace or a wall behind: a hard straight edge where the glow stops;
  * a tree behind (a cone): the part of it in front of the face is not lit, so its outline shows as a dark shape in the glow.
Here every lamp on a post gets eyeGlow: just before the glow is drawn it is moved toward the eye by its own radius, so its face lies in
front of everything within its reach, and made smaller by as much as that brings it nearer, so on screen it is the same size and
brightness as before (the stadium floodlights' glow already does the same). The post is then lit softly near the globe, and the glow
fades out evenly; things farther from the lamp and in front of it still hide it.
Applied to: the street lamps, the bridge's newel lamps, the beach lanterns, and the lamps on posts of the landmarks (the shared
globe lamp of the stage / fountain / zoo / lookout / station / shopping street, the park's, the heart garden's, the library's and the
city hall's globe lamps, the tower plaza's lanterns, the temple's stone lanterns, the onsen's garden lamps, the Ferris wheel's plaza lamps).
Not applied to lights under a roof or on a wall (house doors, the lighthouse door, eave lanterns, down-lights, the rest house's lamp,
the tunnel's lamps): moved toward the eye, those would show through the roof or the wall from behind.

usage: fix_lampglow.py [--src index.html] [-o out.html] [--check]
"""
import argparse, hashlib, pathlib, sys
MAIN = pathlib.Path('/home/user/name-town/index.html').resolve()
G = lambda s: (s, s.replace('g.add(sp)', 'g.add(eyeGlow(sp))'))
W = lambda s: (s, 'eyeGlow(' + s + ')')
# each entry: (old, new) or a list of alternatives, exactly one of which is in the file, once
REPS = [
    ("const headMat=glowMat.clone()",
     "/* [lampglow] a lamp's glow is a flat sprite facing the eye, centred in the light. Left there, what stands within its reach passes through its face and cuts it with a hard line: "
     "the lamp's own post (a slant across it, lit above and dark below), the ground or a terrace (a straight edge), a tree behind (its outline dark in the glow). "
     "eyeGlow: just before it is drawn the glow is moved toward the eye by its own radius, so its face lies in front of all within its reach, and made smaller by as much as that brings it nearer, "
     "so it looks the same; what stands farther off in front of the lamp still hides it. Only for lamps on posts: a light under a roof or on a wall would show through it from behind */\n"
     "  const eyeGlow=sp=>{if(!sp)return sp;const P=sp.position.clone(),s=sp.scale.x,E=new THREE.Vector3();sp.onBeforeRender=(r,sc,cam)=>{sp.parent.worldToLocal(E.setFromMatrixPosition(cam.matrixWorld)).sub(P);"
     "const d=E.length(),k=Math.min(s/2,d*.5);sp.position.copy(P).addScaledVector(E,k/d);sp.scale.setScalar(s*(d-k)/d);sp.updateMatrixWorld()};return sp};\n"
     "  const headMat=glowMat.clone()"),
    W("glow(hx,hy-.02,hz,.7)"),                    # the street lamps
    W("glow(x,y+N.lamp+.03,z,.55)"),               # the bridge's newel lamps
    W("glow(x,gy+.1,z,.35)"),                      # the beach lanterns
    G("sp.position.set(px,.43,pz);sp.scale.setScalar(.5);g.add(sp)}};"),       # the landmarks' shared globe lamp
    G("sp.position.set(x,y0+.4,z);sp.scale.setScalar(.5);g.add(sp)}};"),       # the park
    G("sp.position.set(px,.44,pz);sp.scale.setScalar(.4);g.add(sp)}};"),       # the tower plaza's lanterns
    G("sp.position.set(px,Y0+.43,pz);sp.scale.setScalar(.5);g.add(sp)}});"),   # the heart garden
    G("sp.position.set(px,T6+.19,pz);sp.scale.setScalar(.3);g.add(sp)}"),      # the temple's stone lanterns
    [G("sp.position.set(px,.27,pz);sp.scale.setScalar(.35);g.add(sp)}"),       # the onsen's garden lamps (as they are, or after fix_gardenlamp.py 1 / 2)
     G("sp.position.set(px,.266,pz);sp.scale.setScalar(.3);g.add(sp)}"),
     G("sp.position.set(px,.264,pz);sp.scale.setScalar(.3);g.add(sp)}")],
    G("sp.position.set(x,.43,z);sp.scale.setScalar(.5);g.add(sp)}};"),        # the library
    G("sp.position.set(px,py+.38,pz);sp.scale.setScalar(.4);g.add(sp)}};"),    # the city hall
    G("gl2=(px,py,pz,s)=>{const sp=new THREE.Sprite(glowMat);sp.position.set(px,py,pz);sp.scale.setScalar(s);g.add(sp)}"),  # the Ferris wheel's plaza lamps
]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', default=str(MAIN))
    ap.add_argument('-o', '--out')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    src = pathlib.Path(a.src).read_text(encoding='utf8')
    print('src', a.src, 'md5', hashlib.md5(src.encode()).hexdigest())
    picked, bad = [], []
    for r in REPS:
        alts = r if isinstance(r, list) else [r]
        hit = [(o, n) for o, n in alts if src.count(o)]
        if len(hit) == 1 and src.count(hit[0][0]) == 1:
            picked.append(hit[0])
        else:
            bad.append(alts[0][0])
            print(f'anchor x{[src.count(o) for o, _ in alts]}: {alts[0][0][:80]!r}')
    if 'const eyeGlow=' in src:
        print('already applied')
        bad.append('applied')
    if bad:
        sys.exit(1)
    if a.check:
        print('check ok', len(REPS), 'anchors')
        return
    if not a.out:
        sys.exit('need -o')
    out = pathlib.Path(a.out).resolve()
    if out == MAIN or MAIN.parent == out.parent or MAIN.parent in out.parents:
        sys.exit('refusing to write into /home/user/name-town')
    for old, new in picked:
        src = src.replace(old, new)
    out.write_text(src, encoding='utf8')
    print('wrote', out, 'md5', hashlib.md5(src.encode()).hexdigest())


main()
