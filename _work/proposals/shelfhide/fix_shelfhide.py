#!/usr/bin/env python3
"""[shelfhide] the edge of the sandy shelf under the sea shows through the water as a long straight beige band along the coast
(the user's screenshot 440, 港町, and later_list 312).

Cause: the sea floor under the water is drawn in plain sand colours (the shelf '#dcc394', the floor of the open sea '#d9c08e'),
and the sea surface over it is only partly opaque near the shore (.62, rising to .94 two cells out). So the bare sand shows
through. The shelf is a flat sand plate 6 cm above the floor, one cell wide along the beach; where it stops (the cells' edge,
ruler-straight) a sand face drops to the floor. Through the water the shelf reads as a pale sand strip with a hard outer edge,
and the face and the change in how far the sand lies under the surface make a line along it: a straight beige band.

  python3 fix_shelfhide.py --variant N [-o OUT] [--src index.html]   write the patched app (OUT must not be the main app)
  python3 fix_shelfhide.py --check [--src index.html]                 only verify that every anchor is found exactly once

  --variant 0  the app unchanged (現在)
  --variant 1  段をなくして、深さで色 (main proposal): the shelf has no step (fix_seaslab.py --variant 2: it runs down smoothly to
               the floor), and everything under the sea (the shelf, its slope, the face at the island's edge and the floor) takes
               the colour of the water by its depth: the sand shows only where it is shallow, right at the beach, and fades
               smoothly into the water's colour by 10 cm down. So neither a step, nor an edge, nor the grey slope band shows.
  --variant 2  深さで色をそろえる: the step stays (with its face turned to the open water, fix_seaslab.py --variant 1), and the same
               depth colour hides it: the shelf's top, its face and the floor below all lie deeper than the fade, so they are one colour.

The colour under the water is the sea's own shallow colour for that town and time (day, evening, night, winter), mixed with a
little sand, so the open sea keeps a light turquoise look. Only the upward-facing parts take it (the sides of the island's
sand layer, seen through the island's cut-away water face, stay sand), and only for the sea (the river is unchanged).
Nothing draws from the town's random stream; no geometry is added (the colour is mixed in the floor's own shader).
"""
import argparse, os, sys

sys.path.insert(0, '/home/user/proposals/seaslab')
import fix_seaslab  # noqa: E402

MAIN = '/home/user/name-town/index.html'

# the material maker: an option sb (a colour) gives the material the depth colour of the sea floor
A_MAT = "const {gnd:gk,...oo}=o||{};m=new THREE.MeshStandardMaterial(Object.assign({color:c,flatShading:true,roughness:.85,metalness:0},oo));if(gk)gnd(m,gk);"
V_MAT = ("const {gnd:gk,sb:sbk,...oo}=o||{};m=new THREE.MeshStandardMaterial(Object.assign({color:c,flatShading:true,roughness:.85,metalness:0},oo));if(gk)gnd(m,gk);if(sbk)seaBed(m,sbk);")
# defined right before the material maker
A_MATDEF = "  const mat=(c,o={})=>{"
V_MATDEF = ("  /* [shelfhide] the sea floor seen through the water takes the water's colour by its depth (the sea surface is .2): the sand shows only where it lies shallow,\n"
            "     near the beach, and from the waterline to 10 cm down it fades smoothly into the colour k, so the shelf, its slope or step and the floor of the open sea are one colour\n"
            "     under the water and no edge of the shelf shows. Only faces looking up take it: the island's sand layer seen through its cut-away water face stays sand */\n"
            "  const seaBed=(m,k)=>{const q=new THREE.Color(k),V='vec3('+[q.r,q.g,q.b].map(x=>x.toFixed(4)).join(',')+')',ob=m.onBeforeCompile;\n"
            "    m.onBeforeCompile=(sh,r)=>{ob.call(m,sh,r);\n"
            "      sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\\nvarying vec3 vSbP;varying float vSbN;').replace('#include <begin_vertex>','#include <begin_vertex>\\nvSbP=transformed;vSbN=normal.y;');\n"
            "      sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\\nvarying vec3 vSbP;varying float vSbN;').replace('#include <color_fragment>','#include <color_fragment>\\n'+\n"
            "        'diffuseColor.rgb=mix(diffuseColor.rgb,'+V+',smoothstep(0.,.1,.2-vSbP.y)*smoothstep(.3,.7,vSbN));')};\n"
            "    m.customProgramCacheKey=()=>'seaBed'+k};\n"
            + A_MATDEF)
# the colour under the water: the sea's shallow colour of this town and time with a little sand (the sea's palette is chosen in the same way further on)
A_WAT = "const WAT={sea:{top:[],side:[]},river:{top:[],side:[]},foam:[]},SHELF=[];"
V_WAT = (A_WAT + "const SBK='#'+new THREE.Color(night?'#2f6f9a':winter?'#8fd0e0':'#3fc6c9').lerp(new THREE.Color(night?'#14306e':'#155f9e'),.25).lerp(new THREE.Color('#d9c08e'),.22).getHexString();"
         "/* [shelfhide] the sea floor's colour under the water */")
# the floor of each sea cell
A_FLOOR = "box(1,.12,1,x0,-.3,z0,c.t==='sea'?'#d9c08e':'#8f8a6a');"
V_FLOOR = "box(1,.12,1,x0,-.3,z0,c.t==='sea'?'#d9c08e':'#8f8a6a',c.t==='sea'?{sb:SBK}:undefined);"
# the shelf's surface
A_SHELF = "put(g.clone(),'#dcc394',{side:THREE.DoubleSide},false,true);"
V_SHELF = "put(g.clone(),'#dcc394',{side:THREE.DoubleSide,sb:SBK},false,true);"
# the face closing the shelf (after fix_seaslab 1 or 2 it is front-side only)
A_FACE = fix_seaslab.V1_PUT
V_FACE = "put(gs,'#dcc394',{flatShading:false,sb:SBK},false,true)"

VARIANTS = [0, 1, 2]


def edits(variant):
    if variant == 0:
        return []
    base = fix_seaslab.edits(2 if variant == 1 else 1)
    return base + [(A_MATDEF, V_MATDEF), (A_MAT, V_MAT), (A_WAT, V_WAT), (A_FLOOR, V_FLOOR), (A_SHELF, V_SHELF), (A_FACE, V_FACE)]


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
    ap.add_argument('--src', default=MAIN)
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    if a.check:
        ok = True
        for name, anc in (('matdef', A_MATDEF), ('mat', A_MAT), ('wat', A_WAT), ('floor', A_FLOOR), ('shelf', A_SHELF),
                          ('s.height', fix_seaslab.A_H), ('s.ly', fix_seaslab.A_LY), ('s.run', fix_seaslab.A_RUN),
                          ('s.skirt', fix_seaslab.A_SK), ('s.put', fix_seaslab.A_PUT), ('s.seg', fix_seaslab.V1_SEG)):
            n = src.count(anc)
            print('%-9s %d' % (name, n))
            ok &= n == 1
        for v in VARIANTS[1:]:
            try:
                apply(src, edits(v))
                print('variant %d applies' % v)
            except SystemExit as e:
                print('variant %d FAILS: %s' % (v, e))
                ok = False
        sys.exit(0 if ok else 1)
    if a.variant is None:
        ap.error('--variant or --check')
    out = a.out or a.src
    if os.path.realpath(out).startswith('/home/user/name-town/'):
        sys.exit('refusing to write under /home/user/name-town (%s): give -o elsewhere' % out)
    open(out, 'w', encoding='utf-8').write(apply(src, edits(a.variant)))
    print('variant', a.variant, '->', out)


if __name__ == '__main__':
    main()
