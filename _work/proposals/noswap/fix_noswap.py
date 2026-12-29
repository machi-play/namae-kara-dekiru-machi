#!/usr/bin/env python3
"""Remove the 「2人を入れ替える」 button (user request 12/10). Exact-once replacements.
usage: fix_noswap.py [--check] [--src FILE] [-o OUT]"""
import argparse,sys
R=[('\n      <button class="btn" type="button" id="swap">2人を入れ替える</button>',''),
   ("$('swap').hidden=m==='one';",''),
   ("$('swap').addEventListener('click',()=>{const a=$('n1').value,b=$('b1').value;$('n1').value=$('n2').value;$('b1').value=$('b2').value;$('n2').value=a;$('b2').value=b;syncMD();update()});\n",'')]
p=argparse.ArgumentParser();p.add_argument('--check',action='store_true');p.add_argument('--src',default='/home/user/name-town/index.html');p.add_argument('-o');a=p.parse_args()
s=open(a.src,encoding='utf8').read();bad=0
for o,n in R:
    c=s.count(o);print(f'{c}x {o[:60]!r}')
    if c!=1:bad=1
    elif not a.check:s=s.replace(o,n)
if bad:sys.exit('anchor not found exactly once')
if a.check:sys.exit(0)
if not a.o:sys.exit('give -o OUT (main is written only by the merge step)')
open(a.o,'w',encoding='utf8').write(s);print('wrote',a.o)
