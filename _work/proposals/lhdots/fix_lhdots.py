#!/usr/bin/env python3
"""[lhdots] the lighthouse's halo should wash the night sky's stars out, not show them through it (tinted teal).

What the user saw: at night, close to the lighthouse, the lamp's big halo sprite (glow(x,gy+.2,z,2.2), additive, warm) turns the navy sky
pink-violet behind the lamp room after the bloom composer's ACES tone mapping, and the night stars (Points on the sky dome, drawn first with
depthTest off, additive) still show inside it. Their added light is compressed in red (the pink is near the tone curve's shoulder in R) and not
in green/blue, so on the pink they read as small teal/cyan dots clustered round the lamp. A real lamp's glare hides faint stars round it.

The fix: every sky-dome material (stars, the Dipper and its lines, the comet, the Milky Way) already gets the horizon cut (HZ); it now also
fades by the lighthouse halo's own profile at that direction (the same radial stops as glowTex, times glowMat.opacity). The halo's place and
size are read from the sprite every frame (dome.onBeforeRender), so a moving or scaled world is followed. No halo (day, no lighthouse) -> no change.

  python3 fix_lhdots.py --variant N [-o OUT] [--src index.html]   write the patched app (default OUT: the source, in place)
  python3 fix_lhdots.py --check [--src index.html]                 only verify that every anchor is found exactly once; writes nothing

  --variant 0  the app unchanged (現在)
  --variant 1  光に溶ける: stars are gone in the halo's bright part and fade back in toward its rim (long-exposure night photos of lighthouses)
  --variant 2  うすれる: stars dim with the halo's brightness; only the inner halo is empty, the bright ones show faintly further out (the naked eye beside a lamp)

Every replacement is exact-once. Nothing draws from the town's random stream, so every town lays out as before.
"""
import argparse, os, sys

# the shared glow helper: hand the sprite back so the lighthouse can keep it
A_GLOW = "const sp=new THREE.Sprite(glowMat);sp.position.set(x,y,z);sp.scale.set(s,s,s);world.add(sp)};"
B_GLOW = "const sp=new THREE.Sprite(glowMat);sp.position.set(x,y,z);sp.scale.set(s,s,s);world.add(sp);return sp};"
# the lighthouse's halo
A_LH = "m.userData.nosnow=1;world.add(m)}glow(x,gy+.2,z,2.2);"
B_LH = "m.userData.nosnow=1;world.add(m)}/* the halo is kept: the sky's stars fade behind it (the sky dome's shader, below) */world.userData.glare=glow(x,gy+.2,z,2.2);"
# the sky dome's shared uniforms
A_HU = "const HU={uN:{value:new THREE.Vector3(0,1,0)},uH:{value:-2}};dm.userData.hu=HU;"
# the dome's shader: world direction in the vertex shader, the halo's fade in the fragment shader
A_HZV = "sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\\nvarying vec3 vSP;').replace('#include <begin_vertex>','#include <begin_vertex>\\nvSP=position;');"
B_HZV = "sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\\nvarying vec3 vSP,vSW;').replace('#include <begin_vertex>','#include <begin_vertex>\\nvSP=position;vSW=(modelMatrix*vec4(position,0.)).xyz;');"
A_HZF = ("sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\\nvarying vec3 vSP;uniform vec3 uN;uniform float uH;')"
         ".replace('#include <opaque_fragment>','outgoingLight*=smoothstep(uH-.02,uH+.08,dot(normalize(vSP),uN));\\n#include <opaque_fragment>')};")
# strength k per variant: the sky's light is multiplied by 1 - k * (the halo's alpha there)
K = {1: 9.0, 2: 3.2}
VARIANTS = [0] + sorted(K)


def edits(variant, page=False):
    """(anchor, replacement) pairs. page=True: every variant in one file, chosen at build time by window.__LHV (0 = the app as it is)."""
    if not page and variant == 0:
        return []
    k = "({1:%s,2:%s}[window.__LHV]||0)" % (K[1], K[2]) if page else repr(K[variant])
    b_hu = (A_HU + "\n        /* the lighthouse's halo (world.userData.glare) washes the sky out behind it: its place and half-size in the world (w 0: no halo) and its strength,"
            " read every frame before the dome is drawn (the stars and the rest of the sky come after it) */\n"
            "        HU.uGl={value:new THREE.Vector4()};HU.uGk={value:0};{const p=new THREE.Vector3(),s=new THREE.Vector3();dm.onBeforeRender=()=>{const g=world.userData.glare;"
            "if(g&&g.visible&&g.parent){g.getWorldPosition(p);g.getWorldScale(s);HU.uGl.value.set(p.x,p.y,p.z,s.x/2);HU.uGk.value=" + k + "*glowMat.opacity}else HU.uGl.value.w=0}}")
    b_hzf = ("sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\\nvarying vec3 vSP,vSW;uniform vec3 uN;uniform float uH;uniform vec4 uGl;uniform float uGk;')"
             ".replace('#include <opaque_fragment>','outgoingLight*=smoothstep(uH-.02,uH+.08,dot(normalize(vSP),uN));\\n"
             # r: how far out from the halo's centre this direction passes, in halo radii (on the sprite's plane); a: glowTex's alpha there (stops 1, .45 at .35, 0 at 1)
             "if(uGl.w>0.){vec3 gd=uGl.xyz-cameraPosition;float L=length(gd),c=dot(normalize(vSW),gd/L);if(c>0.){float r=L*sqrt(max(0.,1.-c*c))/c/uGl.w,"
             "a=r<.35?mix(1.,.45,r/.35):mix(.45,0.,clamp((r-.35)/.65,0.,1.));outgoingLight*=clamp(1.-uGk*a,0.,1.);}}\\n"
             "#include <opaque_fragment>')};")
    return [(A_GLOW, B_GLOW), (A_LH, B_LH), (A_HU, b_hu), (A_HZV, B_HZV), (A_HZF, b_hzf)]


ANCHORS = (('glow', A_GLOW), ('lighthouse', A_LH), ('HU', A_HU), ('HZ vert', A_HZV), ('HZ frag', A_HZF))


def apply(src, reps):
    for a, b in reps:
        n = src.count(a)
        if n != 1:
            raise SystemExit('anchor found %d times (need exactly 1): %r' % (n, a[:100]))
        src = src.replace(a, b)
    return src


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--variant', type=int, choices=VARIANTS)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('-o', dest='out')
    ap.add_argument('--src', default='/home/user/name-town/index.html')
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    if a.check:
        bad = 0
        for name, anc in ANCHORS:
            n = src.count(anc)
            print('%-10s %d' % (name, n))
            bad |= n != 1
        if bad:
            sys.exit(1)
        print('ok: all anchors exact-once in', a.src)
        return
    if a.variant is None:
        ap.error('--variant N or --check')
    out = apply(src, edits(a.variant))
    dst = a.out or a.src
    open(dst, 'w', encoding='utf-8').write(out)
    print('variant', a.variant, '->', dst, len(out))


if __name__ == '__main__':
    main()
