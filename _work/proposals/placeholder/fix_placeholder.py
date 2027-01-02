#!/usr/bin/env python3
"""Name-field examples = the demo card's names (陽翔 / 七海). User request 12/10. Exact-once.
usage: fix_placeholder.py [--check] [--src FILE] [-o OUT]"""
import argparse,sys
R=[('placeholder="例：美咲"','placeholder="例：陽翔"'),('placeholder="例：海翔"','placeholder="例：七海"')]
p=argparse.ArgumentParser();p.add_argument('--check',action='store_true');p.add_argument('--src',default='/home/user/name-town/index.html');p.add_argument('-o');a=p.parse_args()
s=open(a.src,encoding='utf8').read();bad=0
for o,n in R:
    c=s.count(o);print(f'{c}x {o}')
    if c!=1:bad=1
    elif not a.check:s=s.replace(o,n)
if bad:sys.exit('anchor not found exactly once')
if a.check:sys.exit(0)
if not a.o:sys.exit('give -o OUT (main is written only by the merge step)')
open(a.o,'w',encoding='utf8').write(s);print('wrote',a.o)
