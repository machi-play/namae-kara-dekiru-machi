#!/usr/bin/env python3
"""[parklamp] the landmarks' shared park lamp was a bare tapered six-sided pole with a ball on top (user, 12/31: "this pole's design is not good").
 --variant 1  a globe post lamp, after the drawing the user picked (12/31): a tall flared cast foot, a slim tapered post, a collar, a large globe, a low cap with a knob
 --variant 2  a lantern post lamp: the same foot and post, a four-sided lantern (cream panes between four corner bars) under a pyramid roof with a finial
Its height and the night glow's place (.43) are as before; no random draw is touched.
usage: fix_parklamp.py (--check | -o OUT) --src IN --variant 1|2"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true'); ap.add_argument('--variant', type=int, choices=[1, 2], required=True)
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
OLD = "const lamp=(px,pz)=>{CY(.012,.016,.42,6,'#3b404b',px,0,pz);const b=add(SPH(.03,12,8),lit?winLit:'#eef1f5',px,.43,pz,lit?emis:{});if(lit){"
FOOT = "const ir='#2f3a38';CY(.022,.03,.06,8,ir,px,0,pz);CY(.014,.022,.02,8,ir,px,.06,pz);"
NEW = {1: "const lamp=(px,pz)=>{/* [parklamp] a globe post lamp (the user's picked drawing): a tall flared cast foot with a lip, a slim tapered round post, a two-step collar, a large globe, a low cap with a knob */const ir='#30373a';"
          "CY(.016,.032,.075,8,ir,px,0,pz);CY(.018,.018,.006,8,ir,px,.075,pz);CY(.009,.013,.297,10,ir,px,.081,pz);CY(.016,.01,.01,10,ir,px,.378,pz);CY(.02,.02,.006,10,ir,px,.388,pz);"
          "add(SPH(.04,16,12),lit?winLit:'#f6f5f0',px,.432,pz,lit?emis:{});CY(.012,.019,.008,10,ir,px,.469,pz);CY(.004,.008,.008,8,ir,px,.477,pz);if(lit){",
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
