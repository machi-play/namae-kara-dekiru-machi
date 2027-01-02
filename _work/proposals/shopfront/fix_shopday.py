#!/usr/bin/env python3
"""A shop's room is lit by day too (the user's 「お店の中だけど、昼間ももう少し明るくあるべきでは？」). Needs main with fix_shop3d.py (案L) in it (main from merge48 on);
goes on after fix_shopside.py --variant 2 (the user's choice): main -> fix_shopside.py 2 -> fix_shopday.py.

Cause: shopRoom()'s room carries its own light only (emissive x E, the street's sun never reaches in), and building() gives it E 1.15 at dusk but .55 by day,
then puts half see-through, blue-grey day glass (opacity .5) in front of it. At noon the room reads dim and grey through the glass, as if its lights were off.
Real shops keep their lights on all day: the room looks clearly lit through the glass, only less striking than at dusk because the street is bright.

  1  昼もあかりをつける          by day the room's light is on at 1.3 (dusk 1.15 as before): the warm lit room shows through the day glass, softer than at dusk
                                 because the street is bright and the glass is still half see-through. Above 1.3 it hardly gains (the glass's veil sets the limit).
                                 No shop is closed by day (only the night shutter), so every open shop gets it.
  2  案1＋ガラスの映りこみをへらす  1, and the day glass is lighter and clearer (a paler tint, opacity .22 instead of .5), so the lit room shows through it more by day.
Dusk and night, and fix_shopside 2's side windows and each shop's own light, are unchanged; the 商店街's shops are left as they are (the sun reaches into them).
usage: fix_shopday.py --variant 1|2 --src IN -o OUT  |  --check [--src IN]"""
import argparse,os,sys
MAIN='/home/user/name-town/index.html'

# --- 1: the room's light is on by day ---
E0="SR.RH-.004,lit?1.15:.55"
E1="SR.RH-.004,lit?1.15:1.3/* [shopday] the shop keeps its light on by day too (a touch more than at dusk, as the bright street and the day glass take the edge off it) */"
# --- 2: lighter, clearer day glass ---
G0="const gc=lit?'#cfe0ee':mix(glass,'#ffffff',.25),gz=lit?{transparent:true,opacity:.14,roughness:.08}:{transparent:true,opacity:.5,roughness:.2};"
G1=("/* [shopday] by day the glass is paler and clearer, so the lit room shows through it */"
    "const gc=lit?'#cfe0ee':mix(glass,'#ffffff',.6),gz=lit?{transparent:true,opacity:.14,roughness:.08}:{transparent:true,opacity:.22,roughness:.12};")

def rep(t,a,b):
    if t.count(a)!=1: sys.exit('anchor x%d: %s'%(t.count(a),a[:70]))
    return t.replace(a,b)
def apply(t,v):
    if '[shop3d]' not in t: sys.exit('needs main + fix_shop3d.py first')
    if '[shoplight]' not in t: sys.exit('needs fix_shopside.py --variant 2 first')
    if '[shopday]' in t: sys.exit('already has [shopday]')
    t=rep(t,E0,E1)
    return rep(t,G0,G1) if v=='2' else t
p=argparse.ArgumentParser();p.add_argument('--variant',default='1',choices=['1','2']);p.add_argument('--src',default=MAIN);p.add_argument('-o');p.add_argument('--check',action='store_true')
a=p.parse_args();t=open(a.src,encoding='utf8').read()
if a.check: [apply(t,v) for v in '12'];print('check ok');sys.exit()
if not a.o: sys.exit('refusing: give -o')
if os.path.realpath(a.o).startswith('/home/user/name-town'): sys.exit('refusing to write under /home/user/name-town')
open(a.o,'w',encoding='utf8').write(apply(t,a.variant));print('wrote',a.o)
