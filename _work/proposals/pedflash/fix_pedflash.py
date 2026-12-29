#!/usr/bin/env python3
"""Pedestrian signals at crossroads: the green man flashes (青点滅) before it turns red (later_list 290).
The 10 s cycle is unchanged for the cars: axis i green 0-3.5 s, yellow 3.5-4.5, red; axis j the same 5 s later (all-red 4.5-5 and 9.5-10).
Before: the walker head simply copies the vehicle head (green man during the 3.5 s vehicle green, then red).
v1: steady green 0-1.5 s, then 2 flashes at 1 Hz (.5 s on / .5 s off) 1.5-3.5 s, red as the vehicle yellow comes on
    (the usual Japanese order: walkers are red before the cars' yellow, so turning cars clear the crossing).
v2: the green man is held through the vehicle yellow (green 0-4.5 s): steady .5 s, then 4 flashes at 1 Hz (the last ~4 s),
    red .5 s before the crossing road gets green (all-red clearance).
usage: fix_pedflash.py --variant 1|2 --src IN -o OUT  |  --check [--src IN]"""
import argparse,os,sys
MAIN='/home/user/name-town/index.html'
A="['i','j'].forEach(a=>{const w=LS[a]==='g';LMAT['p'+a+'g'].emissiveIntensity=w?1.1:0;LMAT['p'+a+'r'].emissiveIntensity=w?0:1.1})"
# u: ms into this axis's own walk phase (axis j runs 5 s after axis i); w: walkers may go; the green man is lit while steady, or in the first half of each flash second
B={1:"/* [pedflash] the green man flashes (1 Hz) for the last 2 s of the walk, which ends as the cars' yellow comes on */['i','j'].forEach(a=>{const u=a==='i'?m:(m+5000)%10000,w=u<3500,on=w&&(u<1500||(u-1500)%1000<500);LMAT['p'+a+'g'].emissiveIntensity=on?1.1:0;LMAT['p'+a+'r'].emissiveIntensity=w?0:1.1})",
   2:"/* [pedflash] the walk runs on through the cars' yellow; the green man flashes (1 Hz) for its last 4 s and is red .5 s before the crossing road's green */['i','j'].forEach(a=>{const u=a==='i'?m:(m+5000)%10000,w=u<4500,on=w&&(u<500||(u-500)%1000<500);LMAT['p'+a+'g'].emissiveIntensity=on?1.1:0;LMAT['p'+a+'r'].emissiveIntensity=w?0:1.1})"}
def apply(t,v):
    if t.count(A)!=1: sys.exit('anchor x%d'%t.count(A))
    return t.replace(A,B[v])
p=argparse.ArgumentParser();p.add_argument('--variant',type=int,default=1,choices=sorted(B));p.add_argument('--src',default=MAIN);p.add_argument('-o');p.add_argument('--check',action='store_true')
a=p.parse_args();t=open(a.src,encoding='utf8').read()
if a.check: [apply(t,v) for v in B];print('check ok');sys.exit()
if not a.o or os.path.realpath(a.o)==os.path.realpath(MAIN): sys.exit('refusing: give -o, never the main file')
open(a.o,'w',encoding='utf8').write(apply(t,a.variant));print('wrote',a.o)
