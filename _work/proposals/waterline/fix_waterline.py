#!/usr/bin/env python3
"""[waterline] no line across the river where a bridge meets the bank (later_list 82).

Cause: the river's top is clear (opacity .86) and 38 cm deep (surface .2, bed -.18). At each bank end of a road bridge the arch's body
(.9 wide, its sides 5 cm inside the abutment) meets the abutment in a concave corner that runs from the surface down to the bed. Under the
water the abutment's 5 cm strip in that corner lies in the deck's shadow and is a darker stone (#a8a196) than the body (#c2b9a7), so the
corner's vertical edge shows through the water. Seen from the bank, an edge 38 cm deep projects as a long thin line across the surface,
starting right under the newel post.

  python3 fix_waterline.py --src index.html -o OUT [--variant N]   write the patched app to OUT (--src and -o both required; refuses to write the main app)
  python3 fix_waterline.py --check --src index.html [--variant N]   only verify that every anchor is found exactly once; writes nothing

Variants:
  1 (default) underwater light: the river's own stone (bed, revetments, abutments and wing walls, the arch's body and ring) loses the sun's
    direct light and shadow over its first 8 cm below the surface and is lit only by the soft light from the sky, on one common stone colour,
    so a corner or a shadow under the water never shows as a hard line; nothing above the water changes
  2 less clear water: the river's top a little less clear (opacity .86 -> .94), so what lies under it shows about half as much
"""
import argparse, hashlib, os, sys

MAIN = os.path.realpath('/home/user/name-town/index.html')

V = {1: [], 2: []}

# ---- variant 1: underwater light on the river's own stone ----
V[1].append((
"""  const MC=new Map();""",
"""  const MC=new Map();
  /* 水中: the river's own stone (its bed, the banks' revetment, a bridge's abutments, wing walls and body) is seen through the clear water. Below the surface the sun's light and its shadows give way,
     over the first 8 cm, to the soft light from the sky that reaches down through the water, on one common stone colour: a corner or a shadow under the water never shows as a hard line across the river.
     Above the surface nothing changes (uWY: the water's level, set with the town) */
  const UWU={uWY:{value:0}},under=m=>{m.onBeforeCompile=sh=>{Object.assign(sh.uniforms,UWU);
      sh.vertexShader=sh.vertexShader.replace('#include <common>','#include <common>\\nvarying float vUwY;').replace('#include <begin_vertex>','#include <begin_vertex>\\nvUwY=position.y;');
      sh.fragmentShader=sh.fragmentShader.replace('#include <common>','#include <common>\\nvarying float vUwY;uniform float uWY;').replace('#include <opaque_fragment>',
        `outgoingLight=mix(outgoingLight,reflectedLight.indirectDiffuse/max(diffuseColor.rgb,vec3(.02))*vec3(.52,.5,.4),.9*smoothstep(0.,.08,uWY-vUwY));\\n#include <opaque_fragment>`)};
    m.customProgramCacheKey=()=>'uw'};"""))

V[1].append((
"""const mat=(c,o={})=>{const k=c+JSON.stringify(o);let m=MC.get(k);if(!m){m=new THREE.MeshStandardMaterial(Object.assign({color:c,flatShading:true,roughness:.85,metalness:0},o));MC.set(k,m)}return m};""",
"""const mat=(c,o={})=>{const k=c+JSON.stringify(o);let m=MC.get(k);if(!m){const {uw,...p}=o||{};m=new THREE.MeshStandardMaterial(Object.assign({color:c,flatShading:true,roughness:.85,metalness:0},p));if(uw)under(m);MC.set(k,m)}return m};"""))

V[1].append((
"""WINTER=winter;SEASON=T.season;""",
"""WINTER=winter;SEASON=T.season;UWU.uWY.value=WY;"""))

# the river bed (the sea's sandy bed keeps its own look under the sea)
V[1].append((
"""box(1,.12,1,x0,-.3,z0,c.t==='sea'?'#d9c08e':'#8f8a6a')""",
"""box(1,.12,1,x0,-.3,z0,c.t==='sea'?'#d9c08e':'#8f8a6a',c.t==='sea'?{}:{uw:1})"""))

# the arch's body and ring
V[1].append((
"""...op,[-a*1.12-d,sp-d],[-a,sp-d],[-a,bed],[ua,bed]],.9,0,CV.body1,{},true,24);""",
"""...op,[-a*1.12-d,sp-d],[-a,sp-d],[-a,bed],[ua,bed]],.9,0,CV.body1,{uw:1},true,24);"""))
V[1].append((
"""g.deleteAttribute('uv');put(g,CV.body2)}}""",
"""g.deleteAttribute('uv');put(g,CV.body2,{uw:1})}}"""))

# the abutment (and its pieces up to the kerb), the wing walls, the banks' revetment
V[1].append((
"""box(al?.04:1,top+.174,al?1:.04,x,-.174,z,'#a8a196');""",
"""box(al?.04:1,top+.174,al?1:.04,x,-.174,z,'#a8a196',{uw:1});"""))
V[1].append((
"""box(al?.04:.05,.0055,al?.05:.04,x,top,z,'#a8a196')})});""",
"""box(al?.04:.05,.0055,al?.05:.04,x,top,z,'#a8a196',{uw:1})})});"""))
V[1].append((
"""box(al?.039:.055,RY+.188,al?.055:.039,x,-.174,z,'#a8a196')}}));""",
"""box(al?.039:.055,RY+.188,al?.055:.039,x,-.174,z,'#a8a196',{uw:1})}}));"""))
V[1].append((
"""box(a?.04:len,ty+.18,a?len:.04,x0+a*.52+sx,-.18,z0+b*.52+sz,'#a8a196');""",
"""box(a?.04:len,ty+.18,a?len:.04,x0+a*.52+sx,-.18,z0+b*.52+sz,'#a8a196',{uw:1});"""))

# ---- variant 2: the river a little less clear ----
V[2].append((
"""        /* the river's top keeps only a thin sheen (照り返し ×0.30, rougher, no metal, a little more opaque), so its turquoise reads instead of a white glare */
        const m=flow?Object.assign(new THREE.MeshStandardMaterial({map:tx,transparent:true,opacity:.86,""",
"""        /* the river's top keeps only a thin sheen (照り返し ×0.30, rougher, no metal, a little more opaque), so its turquoise reads instead of a white glare; it is a little less clear than clean water
           (opacity .94), so the stone under it (the bridge's body, its corner at the abutment, the banks' walls) shows only faintly and no corner under the water reads as a line across the river */
        const m=flow?Object.assign(new THREE.MeshStandardMaterial({map:tx,transparent:true,opacity:.94,"""))


def edits(variant, page=False):
    """(anchor, replacement) pairs. page=True: every variant in one file for the test page, chosen when a town is built by window.__WLV (0 = the app as it is)."""
    if not page:
        return V[variant]
    P = {'UWU={uWY:{value:0}}': 'UWU={uWY:{value:0},uOn:{value:0}}', 'uniform float uWY;': 'uniform float uWY,uOn;',
         ',.9*smoothstep(': ',uOn*.9*smoothstep(', 'UWU.uWY.value=WY;': 'UWU.uWY.value=WY;UWU.uOn.value=window.__WLV===1?1:0;',
         'opacity:.94,': "opacity:window.__WLV===2?.94:.86,"}
    out = []
    for old, new in V[1] + V[2]:
        for a, b in P.items():
            new = new.replace(a, b)
        out.append((old, new))
    return out


def apply(src, variant, page=False):
    h = src
    for old, new in edits(variant, page):
        n = h.count(old)
        if n != 1:
            raise SystemExit(f'anchor found {n} times (need exactly 1): {old[:90]!r}')
        h = h.replace(old, new)
    return h


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True)
    ap.add_argument('-o', '--out')
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--variant', type=int, default=1, choices=sorted(V))
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    out = apply(src, a.variant)
    if a.check:
        print(f'OK variant {a.variant}: {len(V[a.variant])} anchors, each found once in {a.src} (md5 {hashlib.md5(src.encode()).hexdigest()})')
        return
    if not a.out:
        sys.exit('need -o OUT (or --check)')
    if os.path.realpath(a.out) == MAIN:
        sys.exit('refusing to write the main app; write to a copy')
    open(a.out, 'w', encoding='utf-8').write(out)
    print(f'wrote {a.out} (variant {a.variant})')


if __name__ == '__main__':
    main()
