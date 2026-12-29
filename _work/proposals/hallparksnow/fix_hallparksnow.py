#!/usr/bin/env python3
"""hallparksnow: the city hall's car park (its asphalt and the white bay lines) keeps no snow in winter: it is ploughed for the cars
(user: 「市役所の駐車場の地面は雪を積もらせない」). Everything else round the hall keeps its snow.
Usage: fix_hallparksnow.py --src IN -o OUT  |  fix_hallparksnow.py --check --src IN"""
import argparse, sys, os
MAIN = os.path.realpath('/home/user/name-town/index.html')
E = [("const asph=(x0,x1,z0,z1)=>B(x1-x0,.004,z1-z0,'#8d9096',(x0+x1)/2,.02,(z0+z1)/2,{roughness:.9},false);",
      "const asph=(x0,x1,z0,z1)=>{const m=B(x1-x0,.004,z1-z0,'#8d9096',(x0+x1)/2,.02,(z0+z1)/2,{roughness:.9},false);m.userData.nosnow=1;return m}/* [hallparksnow] the car park is ploughed: no snow on its asphalt */;"),
     ("const bays=(x0,x1,z0,z1,n,cols)=>{const w=(x1-x0)/n;for(let u=0;u<=n;u++)B(.008,.0015,(z1-z0)*.9,'#f4f4f4',x0+u*w,.024,z0+(z1-z0)*.45,{},false);B(x1-x0,.0015,.008,'#f4f4f4',(x0+x1)/2,.024,z0+.004,{},false);",
      "const bays=(x0,x1,z0,z1,n,cols)=>{const w=(x1-x0)/n;for(let u=0;u<=n;u++)B(.008,.0015,(z1-z0)*.9,'#f4f4f4',x0+u*w,.024,z0+(z1-z0)*.45,{},false).userData.nosnow=1;B(x1-x0,.0015,.008,'#f4f4f4',(x0+x1)/2,.024,z0+.004,{},false).userData.nosnow=1;/* nor on its bay lines */")]
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true'); a = ap.parse_args()
s = open(a.src).read()
for A, B in E:
    n = s.count(A)
    if n != 1: sys.exit(f'anchor x{n}: {A[:60]}')
    s = s.replace(A, B)
if a.check: print('check ok'); sys.exit(0)
if not a.o: sys.exit('need -o')
if os.path.realpath(a.o) == MAIN: sys.exit('refusing to write main')
open(a.o, 'w').write(s); print('wrote', a.o)
