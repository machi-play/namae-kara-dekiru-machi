#!/usr/bin/env python3
"""Fountain: the winking drops at the top of the jets stand out too much at night (user, image 331).
  --variant 1  控えめ: at dusk/night the drops are smaller, dimmer and greyer (day unchanged)
  --variant 2  夜は出さない: at dusk/night the drops are not made at all (day unchanged)
Usage: fix_fountspark.py --variant N --src FILE [-o OUT] [--check]   (refuses to write under /home/user/name-town/)"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
ap.add_argument('--variant', type=int, required=True, choices=[1, 2]); a = ap.parse_args()
s = open(a.src).read()
A1 = "new THREE.MeshBasicMaterial({color:lit?'#c9d6ea':'#ffffff',transparent:true,opacity:.9,depthWrite:false}),NK);"
A2 = "S.setScalar(.007*Math.pow(Math.max(0,Math.sin(s*d.w+d.ph)),6)+1e-5)"
A3 = "{/* where the thin jet opens out at the top, a few drops catch the sun and wink, only up there, all above the upper bowl */"
if a.variant == 1:
    E = [(A1, "new THREE.MeshBasicMaterial({color:lit?'#8fa3bd':'#ffffff',transparent:true,opacity:lit?.4:.9,depthWrite:false}),NK);"),
         (A2, "S.setScalar((lit?.004:.007)*Math.pow(Math.max(0,Math.sin(s*d.w+d.ph)),6)+1e-5)")]
else:
    E = [(A3, "if(!lit){/* where the thin jet opens out at the top, a few drops catch the sun and wink, only up there, all above the upper bowl (by day only: at dusk and night they stood out too much) */"),
         (A1, "new THREE.MeshBasicMaterial({color:'#ffffff',transparent:true,opacity:.9,depthWrite:false}),NK);")]
for o, n in E:
    c = s.count(o)
    if c != 1: sys.exit(f'anchor x{c}: {o[:60]}')
if a.check: print('check ok'); sys.exit()
for o, n in E: s = s.replace(o, n)
out = a.o or a.src
if os.path.realpath(out).startswith('/home/user/name-town/'): sys.exit('refusing to write main')
open(out, 'w').write(s); print('wrote', out)
