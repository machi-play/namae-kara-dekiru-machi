#!/usr/bin/env python3
"""[parklamp] the landmarks' shared park lamp was a bare tapered six-sided pole with a ball on top (user, 12/31: "this pole's design is not good").
 --variant 1  a globe post lamp: a cast foot, a slim round post, a cup under the globe, a small cap on it
 --variant 2  a lantern post lamp: the same foot and post, a four-sided lantern (cream panes between four corner bars) under a pyramid roof with a finial
Its height and the night glow's place (.43) are as before; no random draw is touched.
usage: fix_parklamp.py (--check | -o OUT) --src IN --variant 1|2"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true'); ap.add_argument('--variant', type=int, choices=[1, 2], required=True)
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
OLD = "const lamp=(px,pz)=>{CY(.012,.016,.42,6,'#3b404b',px,0,pz);const b=add(SPH(.03,12,8),lit?winLit:'#eef1f5',px,.43,pz,lit?emis:{});if(lit){"
FOOT = "const ir='#2f3a38';CY(.022,.03,.06,8,ir,px,0,pz);CY(.014,.022,.02,8,ir,px,.06,pz);"
NEW = {1: "const lamp=(px,pz)=>{/* [parklamp] a globe post lamp: a cast foot, a slim round post, a cup under the globe, a cap on it */" + FOOT +
          "CY(.008,.011,.325,10,ir,px,.08,pz);CY(.02,.011,.014,10,ir,px,.391,pz);add(SPH(.034,14,10),lit?winLit:'#f4f3ee',px,.432,pz,lit?emis:{});CY(.004,.013,.01,8,ir,px,.462,pz);if(lit){",
       2: "const lamp=(px,pz)=>{/* [parklamp] a lantern post lamp: a cast foot, a slim round post, a four-sided lantern (panes between corner bars) under a pyramid roof */" + FOOT +
          "CY(.008,.011,.31,10,ir,px,.08,pz);B(.052,.006,.052,ir,px,.39,pz);B(.04,.052,.04,lit?winLit:'#f3e6c0',px,.396,pz,lit?emis:{},false);"
          "[-1,1].forEach(e=>[-1,1].forEach(f=>B(.006,.052,.006,ir,px+e*.02,.396,pz+f*.02,{},false)));CY(.004,.042,.024,4,ir,px,.448,pz).rotation.y=Math.PI/4;CY(.003,.003,.012,6,ir,px,.47,pz);if(lit){"}[a.variant]
if t.count(OLD) != 1:
    sys.exit('anchor x%d' % t.count(OLD))
t = t.replace(OLD, NEW)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
