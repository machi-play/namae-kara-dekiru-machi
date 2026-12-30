#!/usr/bin/env python3
"""[shutter] 「シャッターの線がスクロールするとちらつく」: a closed shop's roll shutter had 12 ribs 5 cm high, thinner than a pixel from afar, so they flickered as the view moved.
  --variant 1  six ribs 12 cm high (boxes, as before)
  --variant 2  no rib boxes: the ribs are painted by the shutter's own material (wall texture 4: pale lines), smoothed by the pixel's size and fading to the even grey from afar
  --variant 3  as 2, with each slat shaded as a rounded lath (wall texture 5: light on its crown, dark in its groove)
usage: fix_shutter.py (--check | -o OUT) --src IN --variant N   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true'); ap.add_argument('--variant', type=int, required=True, choices=[1, 2, 3])
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
OLD = "SB(W8+.004,.258,.004,0,.021,y0+.012,'#b9bdc3');for(let y=.024;y<.265;y+=.02)SB(W8,.005,.002,0,.024,y0+y,'#d3d6da');"
if a.variant == 1:
    E = [(OLD, "SB(W8+.004,.258,.004,0,.021,y0+.012,'#b9bdc3');/* [shutter] six broad ribs: they stay wider than a pixel from afar */for(let y=.03;y<.265;y+=.04)SB(W8,.012,.002,0,.024,y0+y,'#d3d6da');")]
else:
    k = a.variant + 2
    E = [(OLD, "/* [shutter] one slab; its ribs are painted by its material, smoothed from afar */SB(W8+.004,.258,.006,0,.022,y0+.012,'#b9bdc3',{wtx:%d});" % k),
         ("*(1.-.3*step(fract(u/.042),.08));'][k-1]+'}')",
          "*(1.-.3*step(fract(u/.042),.08));',\n          /* [shutter] 4: a roll shutter's pale ribs; 5: its slats shaded as rounded laths. Both are smoothed over the pixel's height and fade to the even tone when a slat is narrower than a pixel */\n"
          "          'float sy=y/.02,sw=fwidth(sy),sf=fract(sy),sc=smoothstep(0.,sw,sf)*(1.-smoothstep(.3,.3+sw,sf));sc=mix(sc,.3,clamp(sw*1.6-.4,0.,1.));diffuseColor.rgb*=1.+.13*sc;',\n"
          "          'float sy=y/.02,sw=fwidth(sy),sf=fract(sy),sc=.84+.3*sin(3.14159*sf)*smoothstep(0.,.12,sf);sc=mix(sc,1.03,clamp(sw*1.6-.4,0.,1.));diffuseColor.rgb*=sc;'][k-1]+'}')")]
for old, new in E:
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:50]))
    t = t.replace(old, new)
if a.check:
    print('ok', a.variant); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
