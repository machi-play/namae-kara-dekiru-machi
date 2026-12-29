#!/usr/bin/env python3
"""[calmsea] 凪の海 looked like any other sea at the shore (later_list 316).

Cause: a town whose name holds 凪 (T.cv 'calm') only damps the offshore swell (x.18), the swash's lift (x.3), the open
sea's pale crests (x.1) and the run-up's reach (x.35). The shore breaker (its whiteness and width), the swash's foam edge
and the wave rhythm (one wave every 1/.13 = 7.7 s) are the same as on a windy day, so the shore reads unchanged.

  python3 fix_calmsea.py --variant N [-o OUT] [--src index.html]   write the patched app (OUT must not be the main app)
  python3 fix_calmsea.py --check [--src index.html]                 only verify that every anchor is found exactly once

  --variant 0  the app unchanged (現在)
  --variant 1  静かな寄せ波: on a calm sea the shore waves come slower (one every 1/.075 = 13 s, a long faint swell from far
               away, as on a 朝凪/夕凪 morning) and the breaker is a thin, faint line (a third of the white, half the width);
               the swash's foam edge is faint too
  --variant 2  1 + 鏡のような沖: the open sea also turns glassy: a smoother, glossier surface (roughness .62 -> .3), the sky's
               colour mirrored on it at grazing angles (Fresnel), and a few very slow, faintly darker cat's-paw patches
               where a breath of wind ruffles it

Normal seas are unchanged in every variant: each change is a ${calm?..:..} switch on T.cv 'calm' with the old value for
other seas. Every replacement is exact-once; no geometry and no random draws change.
"""
import argparse, os, sys

MAIN = '/home/user/name-town/index.html'
C = "T.cv.has('calm')"

# wave rhythm: the sea's swash lift, the sea's breaker and the shallows' sheet all read the same clock
A_SP = "float sp=6.2832*(off+uT*.13)"
A_PHW = "phW=fract(wph(vP)+uT*.13-.25);"
A_PH = "ph=fract((CL?vO:wph(P0))+uT*.13-.25);"
SPD = "${%s?'.075':'.13'}" % C
# the breaker line on the sea and over the shallows, and the swash's foam edge
A_BAND = "float band=smoothstep(0.,.03,bX)*(1.-smoothstep(.17,.22,bX))*(1.-smoothstep(.25,.45,dS))"
A_BRK = "brk=smoothstep(0.,.03,bX)*(1.-smoothstep(.17,.22,bX))*smoothstep(-.45,-.25,D)"
WID = "${%s?'.08,.11':'.17,.22'}" % C
A_FOAM = "float foam=clamp(max(max(band*.8,edge),cap*.8),0.,1.);"
A_EDGE = "edge=smoothstep(fc-.157,fc-.13,D)*(1.-smoothstep(fc-.015,fc,D))*(1.-smoothstep(.25,.4,ph))*step(0.,D);"
# v2: the open sea's look
A_CREST = "wc=mix(wc,uCrest,clamp(vH,0.,1.)*${T.cv.has('calm')?'.1':'.45'});"
A_EM = ".replace('#include <emissivemap_fragment>','#include <emissivemap_fragment>\\n'+(WHU?WHU.em:''))"
A_UNI = "uCrest:{value:new THREE.Color(col[1])}});"
A_DECL = "uniform vec3 uDeep,uShal,uCrest;"
A_MAT = ":new THREE.MeshStandardMaterial({color:'#ffffff',transparent:true,roughness:.62,metalness:0,depthWrite:false});"


def edits(variant):
    if variant == 0:
        return []
    out = [(A_SP, "float sp=6.2832*(off+uT*%s)" % SPD),
           (A_PHW, "phW=fract(wph(vP)+uT*%s-.25);/* 凪: a long, slow swell from far away */" % SPD),
           (A_PH, "ph=fract((CL?vO:wph(P0))+uT*%s-.25);" % SPD),
           (A_BAND, "float band=smoothstep(0.,.03,bX)*(1.-smoothstep(%s,bX))*(1.-smoothstep(.25,.45,dS))" % WID),
           (A_BRK, "brk=${%s?'.33*':''}smoothstep(0.,.03,bX)*(1.-smoothstep(%s,bX))*smoothstep(-.45,-.25,D)" % (C, WID)),
           (A_FOAM, "float foam=clamp(max(max(band*${%s?'.27':'.8'},edge),cap*.8),0.,1.);/* 凪: a thin, faint breaker */" % C),
           (A_EDGE, A_EDGE[:-1] + "*${%s?'.35':'1.'};/* 凪: only a faint foam edge on the lap */" % C)]
    if variant == 2:
        out += [(A_CREST, A_CREST + "${%s?`/* 凪: cat's-paws, a few slow patches where a breath of wind ruffles the glassy sea, a shade darker */"
                 "float cpw=vn(vP*.35+vec2(uT*.012,uT*.008))*vn(vP*.8-vec2(uT*.015,0.));wc=mix(wc,uDeep,.22*smoothstep(.22,.42,cpw)*dep);`:''}" % C),
                (A_EM, ".replace('#include <emissivemap_fragment>','#include <emissivemap_fragment>\\n'+(WHU?WHU.em:'')"
                 "+(%s?'/* 凪: the glassy sea mirrors the sky, more the flatter one looks across it (Fresnel), less near the shore */"
                 "totalEmissiveRadiance+=uSky*pow(1.-clamp(dot(normal,normalize(vViewPosition)),0.,1.),3.)*.6*smoothstep(.05,1.2,vS);':''))" % C),
                (A_UNI, "uCrest:{value:new THREE.Color(col[1])}},%s?{uSky:{value:scene.fog?scene.fog.color:new THREE.Color(col[1])}}:{});" % C),
                (A_DECL, "uniform vec3 uDeep,uShal,uCrest${%s?',uSky':''};" % C),
                (A_MAT, ":new THREE.MeshStandardMaterial({color:'#ffffff',transparent:true,roughness:%s?.3:.62,metalness:0,depthWrite:false});" % C)]
    return out


ANCHORS = (('sp', A_SP), ('phW', A_PHW), ('ph', A_PH), ('band', A_BAND), ('brk', A_BRK), ('foam', A_FOAM), ('edge', A_EDGE),
           ('crest', A_CREST), ('em', A_EM), ('uni', A_UNI), ('decl', A_DECL), ('mat', A_MAT))
VARIANTS = [0, 1, 2]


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
        for name, anc in ANCHORS:
            n = src.count(anc)
            print('%-6s %d' % (name, n))
            ok &= n == 1
        sys.exit(0 if ok else 1)
    if a.variant is None:
        ap.error('--variant or --check')
    out = a.out or a.src
    if os.path.realpath(out) == os.path.realpath(MAIN):
        sys.exit('refusing to write the main app (%s): give -o elsewhere' % MAIN)
    open(out, 'w', encoding='utf-8').write(apply(src, edits(a.variant)))
    print('variant', a.variant, '->', out)


if __name__ == '__main__':
    main()
