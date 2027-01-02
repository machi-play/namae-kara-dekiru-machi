#!/usr/bin/env python3
"""snowedge: the edge where winter snow stops under a roof, an eave or a canopy is smooth instead of a pixel staircase.

Why it is jagged now (and why an open lattice leaves stepped bare bands below it): whether a spot is sheltered is read from a top-down height map of the town (snowRT, 2048 x 2048
over the whole town, NearestFilter). Each snowy fragment takes 9 nearest-texel samples 1.6 texels apart and each sample
is a hard yes/no, so the snow boundary can only move in whole texels (about 8 mm of town for a 13-cell town, the width
of a gallery rail post) and the boundary under the lighthouse lantern's roof, or any eave, shows as a dark blocky
staircase. A thin lattice bar or brace is one to three texels wide in the map and counts as a solid roof, so
the floor below an open lattice gets stepped bare bands.

The fix (the map's size, its camera and every mesh stay as they are):
the yes/no answers are taken on a 4 x 4 grid of map texels around the fragment and blended with bilinear weights
(the usual filtered "PCF" of shadow maps), so the amount of snow changes continuously across the edge.
  variant 1  "なめらか":   grid step 1 texel -> a clean, soft edge about three texels wide, in the same place as now
  variant 2  "吹き込み":   grid step 2 texels and a gentler curve -> snow thins out gradually a little way in under
                          the eaves, as wind-blown snow does under a balcony roof
Both: 16 texture reads per snowy fragment instead of 9; no noise, no grain. Both also drop thin open members (lattice
bars, braces, a bare tree's branches, posts, poles) out of the map, so the deck under the observation tower's open lattice
and the ground under a bare tree are evenly snowed instead of showing in stepped bare bands (four quick extra passes over
the map, once per town built).

  --variant N  0 leaves the file unchanged; 1 (default) or 2
  --check      only verify that every anchor occurs exactly once (nothing written)
  --src SRC    the app file to read (required)
  -o DST       where to write (required; never into the main app's folder)

usage: python3 fix_snowedge.py --src SRC -o DST [--variant 1]   |   python3 fix_snowedge.py --src SRC --check
Every replacement must match exactly once or nothing is written.
"""
import sys, os

MAIN_DIR = '/home/user/name-town'

OLD = ("if(sn>0.){vec2 su=vec2((vSnW.x-uSnB.x)/uSnB.z,(uSnB.y-vSnW.z)/uSnB.w),d=vec2(1.6/2048.);float o=0.;\n"
       "          for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++){float top=texture2D(uSnT,su+vec2(float(i),float(j))*d).r-50.;o+=smoothstep(top-.06,top-.025,vSnW.y);}\n"
       "          sn*=smoothstep(.3,.9,o/9.);}")


def new(step, lo, hi):
    # the shelter test is made at the centres of a 4 x 4 block of map texels (every `step` texels) around the fragment and
    # blended with bilinear weights, so the snow's edge moves smoothly between texels instead of in whole-texel steps
    return ("if(sn>0.){/* sheltered or open: the yes/no of the height map at a 4 x 4 block of its texels around this spot, blended with bilinear weights, so the snow's edge under a roof or an eave is smooth, not a staircase of the map's texels */"
            "vec2 tp=(vec2((vSnW.x-uSnB.x)/uSnB.z,(uSnB.y-vSnW.z)/uSnB.w)*2048.-.5)/%s,b=floor(tp),f=tp-b;float o=0.;\n"
            "          for(int i=-1;i<=2;i++){float wx=i<0?1.-f.x:i>1?f.x:1.;for(int j=-1;j<=2;j++){float wy=j<0?1.-f.y:j>1?f.y:1.,top=texture2D(uSnT,((b+vec2(float(i),float(j)))*%s+.5)/2048.).r-50.;o+=wx*wy*smoothstep(top-.06,top-.025,vSnW.y);}}\n"
            "          sn*=smoothstep(%s,%s,o/9.);}") % (step, step, lo, hi)


# thin open members (lattice bars and braces, a bare tree's branches, rail posts, poles, sign boards seen edge-on) leave the
# height map: once the map is drawn it is "opened" (a 7 x 7 minimum, then a 7 x 7 maximum, four quick 7-tap passes once per
# town), which wipes out anything narrower than about seven texels (some 4-5 cm of town) and gives every wider roof back its own outline
OLD_RT = "renderer.setRenderTarget(snowRT);renderer.setClearColor(0x000000,0);renderer.clear();renderer.render(scene,snowCam);"
NEW_RT = (OLD_RT + "/* an open lattice (thin bars, braces, posts) or a bare crown's branches shelter nothing below them: the map is opened (a 7 x 7 minimum, then a 7 x 7 maximum, each done along x then along z), so whatever is narrower than about seven texels drops out of it and every wider roof keeps its outline */"
          "if(!snowOp){const T2=new THREE.WebGLRenderTarget(2048,2048,{type:THREE.HalfFloatType,minFilter:THREE.NearestFilter,magFilter:THREE.NearestFilter,depthBuffer:false}),"
          "mk=mx=>new THREE.ShaderMaterial({depthTest:false,depthWrite:false,uniforms:{T:{value:null},D:{value:new THREE.Vector2()}},vertexShader:'varying vec2 vU;void main(){vU=uv;gl_Position=vec4(position.xy,0.,1.);}',"
          "fragmentShader:'uniform sampler2D T;uniform vec2 D;varying vec2 vU;void main(){float h=texture2D(T,vU).r;for(int i=-3;i<=3;i++)h='+(mx?'max':'min')+'(h,texture2D(T,vU+D*float(i)).r);gl_FragColor=vec4(h,0.,0.,1.);}'}),"
          "q=new THREE.Mesh(new THREE.PlaneGeometry(2,2)),s=new THREE.Scene();q.frustumCulled=false;s.add(q);snowOp={T2,q,s,c:new THREE.OrthographicCamera(-1,1,1,-1,0,1),e:mk(0),d:mk(1)}}"
          "[[snowOp.e,snowRT,snowOp.T2,1,0],[snowOp.e,snowOp.T2,snowRT,0,1],[snowOp.d,snowRT,snowOp.T2,1,0],[snowOp.d,snowOp.T2,snowRT,0,1]].forEach(([m,a,b,x,z])=>{m.uniforms.T.value=a.texture;m.uniforms.D.value.set(x/2048,z/2048);snowOp.q.material=m;renderer.setRenderTarget(b);renderer.render(snowOp.s,snowOp.c)});")
OLD_DECL = "let snowRT=null,snowCam=null,snowMat=null;"
NEW_DECL = "let snowRT=null,snowCam=null,snowMat=null,snowOp=null;"
VARIANTS = {
    1: [(OLD, new('1.', '.15', '.85')), (OLD_DECL, NEW_DECL), (OLD_RT, NEW_RT)],
    2: [(OLD, new('2.', '0.', '.9')), (OLD_DECL, NEW_DECL), (OLD_RT, NEW_RT)],
}
REPS = VARIANTS[1]


def main(a):
    src = dst = None
    var = 1
    check = False
    i = 0
    while i < len(a):
        x = a[i]
        if x == '--src': src = a[i + 1]; i += 2
        elif x == '-o': dst = a[i + 1]; i += 2
        elif x == '--variant': var = int(a[i + 1]); i += 2
        elif x == '--check': check = True; i += 1
        else: sys.exit('unknown argument: ' + x)
    if not src:
        sys.exit('--src is required')
    if var not in (0, 1, 2):
        sys.exit('--variant must be 0, 1 or 2')
    t0 = open(src, encoding='utf-8').read()
    reps = VARIANTS.get(var, VARIANTS[1])
    bad = [(o[:70], t0.count(o)) for o, _ in reps if t0.count(o) != 1]
    if bad:
        for o, c in bad:
            print('anchor x%d: %s' % (c, o))
        sys.exit(1)
    if check:
        print('check ok: %d anchor(s), each exactly once' % len(reps))
        return
    if not dst:
        sys.exit('-o is required')
    rd = os.path.realpath(dst)
    if rd == os.path.realpath(MAIN_DIR) or rd.startswith(os.path.realpath(MAIN_DIR) + os.sep):
        sys.exit('refusing to write into the main app folder ' + MAIN_DIR)
    t = t0
    if var:
        for o, n in reps:
            t = t.replace(o, n)
    assert t.count('\n') == t0.count('\n')
    open(dst, 'w', encoding='utf-8').write(t)
    print('wrote', dst, 'variant', var)


if __name__ == '__main__':
    main(sys.argv[1:])
