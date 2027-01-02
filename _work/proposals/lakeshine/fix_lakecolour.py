#!/usr/bin/env python3
"""The big lake's water colour (later_list 321). Now: light blue-green shallows (#ade3da) deepening to a fairly bright blue (#3f8fae).
Only the big lake changes (the garden pond keeps its colours; the frozen winter lake keeps its own ice colours).
v1 中禅寺湖・摩周湖 (a clear mountain lake on a fine day): clear pale-teal shallows deepening to a deep, quiet teal
v2 井の頭池・大濠公園 (a park lake): a deeper, calmer blue-green, the bed darker, no bright blue
(a softer grey-green was tried and left out: under the 夕方 light it turned brown-grey)
usage: fix_lakecolour.py --variant 1|2 --src IN -o OUT  |  --check [--src IN]"""
import argparse,sys
MAIN='/home/user/name-town/index.html'
A="const WCO=big?{ws:'#ade3da',wd:'#3f8fae',core:1.25,bed:'#46594f'}"
B={1:"const WCO=big?{ws:'#a4d6cc',wd:'#2d7684',core:1.25,bed:'#3f5650'}",
   2:"const WCO=big?{ws:'#a9d3c6',wd:'#3f7d78',core:1.2,bed:'#44574f'}"}
def apply(t,v):
    if t.count(A)!=1: sys.exit('anchor x%d'%t.count(A))
    return t.replace(A,B[v])
p=argparse.ArgumentParser();p.add_argument('--variant',type=int,default=1,choices=[1,2]);p.add_argument('--src',default=MAIN);p.add_argument('-o');p.add_argument('--check',action='store_true')
a=p.parse_args();t=open(a.src,encoding='utf8').read()
if a.check: [apply(t,v) for v in B];print('check ok');sys.exit()
if not a.o or a.o==MAIN or a.o.startswith('/home/user/name-town/'): sys.exit('refusing: give -o outside /home/user/name-town/')
open(a.o,'w',encoding='utf8').write(apply(t,a.variant));print('wrote',a.o)
