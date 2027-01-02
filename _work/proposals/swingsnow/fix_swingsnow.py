#!/usr/bin/env python3
"""swingsnow: 「雪の積もり方が変かも」 -- in winter the ground snow had bare "snow shadows" under thin things:
a long strip under a swing frame's top bar and seats, a ladder-shaped patch under a slide's ladder, strips under
fence rails, rings round poles and bollards, and so on.

Cause: applySnow() renders a top-down height map of the town (layer 5: every opaque, still mesh) and leaves bare
any surface that lies under something in it. Every part counts as a roof there, however thin: a 1 cm bar, a chain,
a ladder rung or a swing seat. (The ground under the swings is the park's ordinary soil, snowed like the rest; it is
not a sand patch or an excluded material.)

The fix: after the height map is drawn, it is "opened" (a min filter, then a max filter, each over a square about
4 to 5 cm of the model across, run as four separable passes into a second render target and back). An opening
removes every part of the map narrower than the square and keeps the shape of everything wider: roofs, eaves,
canopies, awnings, the bike port's roof and tree crowns shelter exactly as before. Thin parts (poles, rails, chains,
seats, ladders, fence pipes, bollards, lamp and signal posts, sign boards on edge, bike racks, bare twigs) no longer
shelter anything; snow falls past them. A solid, wider part such as a slide's bed (6 cm) still keeps a small soft dry
patch under it. The square is set in world units (radius ~2 cm), so it is the same for every town size.

  --check      only verify that every anchor occurs exactly once (nothing written)
  --src SRC    the app file to read (required)
  -o DST       where to write (required unless --check; never into the main app's folder)
  --variant 1  accepted (the only variant)

usage: python3 fix_swingsnow.py --src SRC -o DST   |   python3 fix_swingsnow.py --src SRC --check
Every replacement must match exactly once or nothing is written.
"""
import sys, os

MAIN_DIR = '/home/user/name-town'
REPS = [
    # the snow comment: thin parts are no roof
    ("not under roofs, eaves, canopies or trees (a top-down height map of the town says what is sheltered),",
     "not under roofs, eaves, canopies or trees (a top-down height map of the town says what is sheltered; snow falls past thin parts: poles, rails, chains, swing seats, ladders, twigs),"),
    # the second target and the filter's quad
    ("let snowRT=null,snowCam=null,snowMat=null;",
     "let snowRT=null,snowRT2=null,snowCam=null,snowMat=null,snowOp=null,snowQ=null,snowQC=null;"),
    ("snowCam=new THREE.OrthographicCamera(-1,1,1,-1,.5,400);snowCam.up.set(0,0,-1);snowCam.layers.set(5);",
     "snowCam=new THREE.OrthographicCamera(-1,1,1,-1,.5,400);snowCam.up.set(0,0,-1);snowCam.layers.set(5);"
     "snowRT2=new THREE.WebGLRenderTarget(2048,2048,{type:THREE.HalfFloatType,minFilter:THREE.NearestFilter,magFilter:THREE.NearestFilter,depthBuffer:false});"
     "/* one pass of the opening: the min (mx 0) or max (mx 1) of the map along d, r texels each way */"
     "snowOp=new THREE.ShaderMaterial({uniforms:{t:{value:null},d:{value:new THREE.Vector2()},r:{value:1},mx:{value:0}},depthTest:false,depthWrite:false,"
     "vertexShader:'varying vec2 vU;void main(){vU=uv;gl_Position=vec4(position.xy,0.,1.);}',"
     "fragmentShader:'uniform sampler2D t;uniform vec2 d;uniform float r,mx;varying vec2 vU;void main(){float v=texture2D(t,vU).r;"
     "for(int i=-4;i<=4;i++){if(abs(float(i))>r)continue;float s=texture2D(t,vU+d*float(i)).r;v=mx>.5?max(v,s):min(v,s);}gl_FragColor=vec4(v,0.,0.,1.);}'});"
     "snowQ=new THREE.Scene();snowQ.add(new THREE.Mesh(new THREE.PlaneGeometry(2,2),snowOp));snowQC=new THREE.OrthographicCamera(-1,1,1,-1,0,1);"),
    # the opening, right after the height map is drawn
    ("renderer.setRenderTarget(snowRT);renderer.setClearColor(0x000000,0);renderer.clear();renderer.render(scene,snowCam);",
     "renderer.setRenderTarget(snowRT);renderer.setClearColor(0x000000,0);renderer.clear();renderer.render(scene,snowCam);"
     "/* thin parts are no roof: the map is opened (its min, then its max, over a square about 4-5 cm across), which drops whatever is narrower"
     " (poles, rails, chains, swing seats, ladders, fence pipes, twigs) and keeps the shape of every roof, canopy and crown */"
     "{const U=snowOp.uniforms;U.r.value=Math.max(1,Math.round(.02*1024/H));"
     "[[snowRT,snowRT2,1,0,0],[snowRT2,snowRT,0,1,0],[snowRT,snowRT2,1,0,1],[snowRT2,snowRT,0,1,1]].forEach(([a,b,dx,dy,mx])=>{U.t.value=a.texture;U.d.value.set(dx/2048,dy/2048);U.mx.value=mx;renderer.setRenderTarget(b);renderer.render(snowQ,snowQC)})}"),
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
