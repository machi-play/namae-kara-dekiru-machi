#!/usr/bin/env python3
"""[shadowzoom] 「ズームで影がちらつく」: the sun's shadow near the eye comes from a second, finer map (sunN, [shadowjag]) whose
square was fitted to the zoom in steps: each time the eye came 1.41 times closer the square shrank 1.41 times at once (4 steps over
the zoom range, and back again on the way out). The map's texels, the 5-texel blur and the bias are all tied to the square, so at
every step all shadow edges near the eye became 1.41 times sharper (or softer) and moved a little, in a single frame.
  --variant 1  the steps stay (so the texel grid still holds still between them), but the blur and the bias no longer follow the
               square: the blur's width in the world follows the eye's distance smoothly (5 texels of a square as wide as the eye
               is far; in the map's own texels 3.15 to 5, the shader's box taking any width), and the bias follows the eye's distance
               too (at most a tenth more than before). A step now only re-samples edges that keep their place and softness.
  --variant 2  no steps: the square is always exactly as wide as the eye is far, so texels, blur and bias all change smoothly;
               the texel grid is re-scaled on every frame of a zoom (and holds still otherwise).
Both: the first step (whole-island map alone -> near map) is no longer a switch: the near map is blended in while the eye comes from
0.63 to 0.5 of the island's half-width (33 levels, carried to the shader on the near sun's shadowRadius, in eights above the blur's
width; both maps are read only in that stretch). The same softness at every zoom in both, never softer than before; the same two
shadow maps, the same 36 taps.
usage: fix_shadowzoom.py (--check | -o OUT) --src IN --variant N   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true'); ap.add_argument('--variant', type=int, required=True, choices=[1, 2])
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
HEAD = "    const kf=2*Math.log2(S/camera.position.distanceTo(controls.target));let k=sun.userData.k;if(!(kf>=k))k=Math.max(0,Math.floor(kf));else if(kf>=k+1.3)k=Math.min(8,Math.floor(kf));sun.userData.k=k;\n    let s=S,cx=4*S,cy=4*S;if(k){s=S*Math.pow(2,-k/2);const tx="
TAIL = "    sunN.shadow.bias=sun.shadow.bias*s/S;sunN.shadow.normalBias=sun.shadow.normalBias*s/S};"
NOTE = ("  /* [shadowjag] the near map: a square round the target as wide as the eye is far from it, in steps of 1.41 down from the whole island (k steps, at most 16 times narrower;\n"
        "     narrower only when well clear, wider at once), its middle a whole texel at a time, so it holds still while the view turns or slides. k 0 (seen from afar): the square lies\n"
        "     far off the island and the whole-island map is used everywhere, as before. bias and normalBias keep their size in texels. Not at night (no sun shadow) */")
MIX0 = "float e=q.z>1.?-1.:min(min(q.x,q.y),min(1.-q.x,1.-q.y))/.05;if(e>=1.)return getShadow(directionalShadowMap[1],b.shadowMapSize,b.shadowBias,b.shadowRadius,vDirectionalShadowCoord[1]);"
MIX1 = "return e<=0.?c:mix(c,getShadow(directionalShadowMap[1],b.shadowMapSize,b.shadowBias,b.shadowRadius,vDirectionalShadowCoord[1]),e);}"
PCF = "if(shadowRadius==5.){vec2 ts=vec2(1.)/shadowMapSize,f=fract(shadowCoord.xy*shadowMapSize+.5),u0=shadowCoord.xy-f*ts;float s=0.;for(int i=-2;i<=3;i++){float wx=i==-2?1.-f.x:i==3?f.x:1.;for(int j=-2;j<=3;j++){float wy=j==-2?1.-f.y:j==3?f.y:1.;s+=wx*wy*texture2DCompare(shadowMap,u0+vec2(float(i),float(j))*ts,shadowCoord.z);}}shadow=s/25.;}else{"
FADE = "(32-Math.round(32*Math.min(1,Math.max(0,(.63*S-d)/(.13*S)))))"
# both variants: the near map is blended in over a stretch of the zoom; how far (33 levels) rides on the near sun's shadowRadius, in eights above the blur's own width
E = [(MIX0, "/* [shadowzoom] n: how far the near map is still held back by the zoom (0 to 32), r: the width of its blur */float n=floor(b.shadowRadius/8.),r=b.shadowRadius-8.*n,e=q.z>1.?-1.:min(min(min(q.x,q.y),min(1.-q.x,1.-q.y))/.05,1.)*(1.-n/32.);if(e>=1.)return getShadow(directionalShadowMap[1],b.shadowMapSize,b.shadowBias,r,vDirectionalShadowCoord[1]);"),
     (MIX1, "return e<=0.?c:mix(c,getShadow(directionalShadowMap[1],b.shadowMapSize,b.shadowBias,r,vDirectionalShadowCoord[1]),e);}")]
if a.variant == 1:
    E += [(NOTE, NOTE[:-2] + "\n     [shadowzoom] k 1 begins unseen: the near map is blended in while the eye comes from 0.63 to 0.5 of the island's half-width S. The blur and the bias do not step with the\n"
           "     square: the blur is as wide as 5 texels of a square exactly as wide as the eye is far (3.15 to 5 of the map's own), the bias follows the eye too (1.1 times its old size where the square is as wide as\n"
           "     the eye is far, enough for the widest square at that distance), so a step changes neither the softness nor the place of a shadow's edge */"),
          (HEAD, "    const d=camera.position.distanceTo(controls.target),kf=2*Math.log2(S/d);let k=sun.userData.k;if(!(kf>=k))k=Math.max(0,Math.floor(kf));else if(kf>=k+1.3)k=Math.min(8,Math.floor(kf));sun.userData.k=k;\n    let s=S,cx=4*S,cy=4*S;if(k){s=S*Math.pow(2,-k/2);const tx="),
          (TAIL, "    /* [shadowzoom] */const q=Math.max(.63,Math.min(1,d/s)),b=1.1*q*s/S;sunN.shadow.radius=5*q+8*" + FADE + ";sunN.shadow.bias=sun.shadow.bias*b;sunN.shadow.normalBias=sun.shadow.normalBias*b};"),
          (PCF, "/* [shadowzoom] the box blur of the near map, shadowRadius (3.15 to 5) texels wide */if(shadowRadius>3.){vec2 ts=vec2(1.)/shadowMapSize,f=fract(shadowCoord.xy*shadowMapSize+.5),u0=shadowCoord.xy-f*ts,lo=f-shadowRadius*.5,hi=f+shadowRadius*.5;float s=0.;for(int i=-2;i<=3;i++){float wx=clamp(min(float(i)+.5,hi.x)-max(float(i)-.5,lo.x),0.,1.);for(int j=-2;j<=3;j++){float wy=clamp(min(float(j)+.5,hi.y)-max(float(j)-.5,lo.y),0.,1.);s+=wx*wy*texture2DCompare(shadowMap,u0+vec2(float(i),float(j))*ts,shadowCoord.z);}}shadow=s/(shadowRadius*shadowRadius);}else{")]
else:
    E += [(NOTE, "  /* [shadowjag] the near map: a square round the target, its middle a whole texel at a time, so it holds still while the view turns or slides. [shadowzoom] It is exactly as wide as the\n"
           "     eye is far from it (at most 16 times narrower than the whole island), so its texels, its blur and its bias follow the zoom smoothly and no shadow changes at a stroke. k 0 (seen from\n"
           "     afar, the eye more than 0.63 of the island's half-width S away): the square lies far off the island and the whole-island map is used everywhere, as before; from 0.63 S to 0.5 S the\n"
           "     near map is blended in. bias and normalBias keep their size in texels. Not at night (no sun shadow) */"),
          (HEAD, "    const d=camera.position.distanceTo(controls.target),k=sun.userData.k=d<.63*S?1:0;\n    let s=S,cx=4*S,cy=4*S;if(k){s=Math.max(S/16,d);const tx="),
          (TAIL, "    /* [shadowzoom] */sunN.shadow.radius=5+8*" + FADE + ";" + TAIL.strip())]
for old, new in E:
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:50]))
    t = t.replace(old, new)
if a.check:
    print('ok', a.variant); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
