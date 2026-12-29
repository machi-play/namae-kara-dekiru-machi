#!/usr/bin/env python3
"""[zoolevel] The zoo stands level with the ground round it.

The zoo (and the small village's petting farm, built under the same landmark key 'zoo') laid its own 3 cm lawn slab ON the plot's
ground, so everything in it -- lawn, walks, walls, gate -- stood one kerb step above the neighbouring plots. Now it is let into the
ground as the temple, castle, onsen, hall and hospital are (LFL): the plot's ground under it is drawn 3 cm lower and the landmark is
set 3 cm lower, so its lawn's top is at the ground's height. The 4 cm band its lawn leaves at the plot's edge is filled with the
ground's own lawn (lawnRing, the temple border's way), the driveway from its gate starts at the new height, and a zoo with no
street near it has its footpath end at the gate's paving.

usage: fix_zoolevel.py [--src IN] [-o OUT] [--check]
"""
import argparse, hashlib, os, sys

ap = argparse.ArgumentParser()
ap.add_argument('--src', default='/home/user/name-town/index.html')
ap.add_argument('-o', '--out', default=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'index_zoolevel.html'))
ap.add_argument('--check', action='store_true')
a = ap.parse_args()
s = open(a.src, encoding='utf-8').read()

EDITS = [
 # the zoo joins the landmarks let into the ground
 ("      /* landmarks that stand level with the ground round them: their own paving (or lawn) is this thick and is let into the ground, its top at the ground's height */\n"
  "      LFL={hall:.02,hospital:.02,onsen:.03,castle:.03,temple:.03},",
  "      /* landmarks that stand level with the ground round them: their own paving (or lawn) is this thick and is let into the ground, its top at the ground's height\n"
  "         (the zoo and the small village's petting farm: their lawn slab) */\n"
  "      LFL={hall:.02,hospital:.02,onsen:.03,castle:.03,temple:.03,zoo:.03},"),
 # its driveway starts at the gate's paving, now 6 mm over the ground
 ("zoo:{r:[-.3,.3],k:.041,top:.036/* chosen: driveway only, no car park */}",
  "zoo:{r:[-.3,.3],k:.041,top:.006/* chosen: driveway only, no car park */}"),
 # the ground's lawn round a landmark's own lawn, out to the plot's edge
 ("box(xs[i+1]-xs[i],h,zs[j+1]-zs[j],xc,y,zc,lawnAt(xc,zc),GO(C[Math.floor(xc+N/2)]?.[Math.floor(zc+N/2)]||{t:'grass'}),0,false)}};\n",
  "box(xs[i+1]-xs[i],h,zs[j+1]-zs[j],xc,y,zc,lawnAt(xc,zc),GO(C[Math.floor(xc+N/2)]?.[Math.floor(zc+N/2)]||{t:'grass'}),0,false)}},\n"
  "      /* a landmark let into the ground (LFL h) whose own lawn (half width w) stops short of its S x S site: the ground's lawn fills the band out to the plot's edge, its top at the ground's height;\n"
  "         per plot along each side (and at each corner), where a river runs past it stops 2 cm short, against the inner face of the bank's coping stone (as the temple's border) */\n"
  "      lawnRing=(x,y,z,f,S,w,h)=>{const cf=Math.round(Math.cos(f)),sf=Math.round(Math.sin(f)),H=S/2,o=(u,v)=>C[Math.floor(x+u*cf+v*sf+N/2)]?.[Math.floor(z-u*sf+v*cf+N/2)]?.t==='river'?H-.02:H,\n"
  "          K=Array.from({length:S},(_,k)=>k-H+.5),out=(s,u,v)=>s<0?[-o(u,v),-w]:[w,o(u,v)];\n"
  "        [-1,1].forEach(s=>{K.forEach(k=>{const p=Math.max(-w,k-.5),q=Math.min(w,k+.5);lawnSlab(x,y,z,f,p,q,...out(s,k,s*(H+.02)),h);lawnSlab(x,y,z,f,...out(s,s*(H+.02),k),p,q,h)});\n"
  "          [-1,1].forEach(t=>lawnSlab(x,y,z,f,...out(s,s*(H+.02),t*(H-.5)),...out(t,s*(H-.5),t*(H+.02)),h))})};\n"),
 # the zoo's lawn slab and the band round it
 ("        B(2.92,.03,2.92,grass,0,0,0,{},false);\n",
  "        B(2.92,.03,2.92,grass,0,0,0,{},false);lawnRing(x,y,z,face,S,1.46,.03);\n"),
 # the petting farm's
 ("B(1.92,.03,1.92,grass,0,0,0,{},false);B(.32,.035,1.9,'#e2d6bd',0,0,0,{},false);",
  "B(1.92,.03,1.92,grass,0,0,0,{},false);lawnRing(x,y,z,face,S,.96,.03);B(.32,.035,1.9,'#e2d6bd',0,0,0,{},false);"),
 # a zoo with no street near it: its footpath ends against the gate's paving (it ran on under the zoo's ground, which now lies under the path's top)
 ("paving stones .36 wide in the landmarks' footpath stone, 3 mm under the grass to 12 mm above it; from under the zoo's ground at the gate\n",
  "paving stones .36 wide in the landmarks' footpath stone, 3 mm under the grass to 12 mm above it; from the end of the paving inside the zoo's gate\n"),
 ("s0=gate?.56:", "s0=gate?.55:"),
]
for old, new in EDITS:
    n = s.count(old)
    if n != 1:
        sys.exit('anchor count %d: %s' % (n, old[:90]))
    s = s.replace(old, new)
if a.check:
    print('ok: all %d anchors found once in %s (md5 %s)' % (len(EDITS), a.src, hashlib.md5(open(a.src, 'rb').read()).hexdigest()))
    sys.exit(0)
out = os.path.abspath(a.out)
if out.startswith('/home/user/name-town'):
    sys.exit('refusing to write under /home/user/name-town')
os.makedirs(os.path.dirname(out), exist_ok=True)
open(out, 'w', encoding='utf-8').write(s)
print('wrote', out)
