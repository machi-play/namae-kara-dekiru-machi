#!/usr/bin/env python3
"""まちが出てくるとき、地面の草（小さな草の束）は家と一緒に落ちてこず、はじめからその場にある (user 12/10).
The reveal treated a grass tuft (a cone .06 wide, .07-.09 tall) as an object standing on the ground, so it fell in (often joined to the house beside it).
Now a tiny piece sitting on the ground (at most .065 across and .1 tall, its foot at ground level) stays where it is, like the flat ground.
Exact-once. usage: fix_grassstay.py [--check] [--src FILE] -o OUT"""
import argparse,sys
p=argparse.ArgumentParser();p.add_argument('--check',action='store_true');p.add_argument('--src',default='/home/user/name-town/index.html');p.add_argument('-o');a=p.parse_args()
s=open(a.src,encoding='utf8').read()
R=[("""    /* what stays: flat on the ground, reaching down into the rock, very large, or high in the sky */
    items.forEach(it=>{const b=it.bb,[g0,g1]=gRange(b),wx=b.max.x-b.min.x,wz=b.max.z-b.min.z;
      it.st=b.max.y<=g1+.07||""",
"""    /* what stays: flat on the ground, a grass tuft growing out of it (tiny and standing on it), reaching down into the rock, very large, or high in the sky */
    items.forEach(it=>{const b=it.bb,[g0,g1]=gRange(b),wx=b.max.x-b.min.x,wz=b.max.z-b.min.z;
      it.st=b.max.y<=g1+.07||(wx<=.065&&wz<=.065&&b.max.y-b.min.y<=.1&&b.min.y<=g1+.012)||""")]
bad=0
for o,n in R:
    c=s.count(o);print(f'{c}x {o[:60]!r}');bad|=c!=1;s=s.replace(o,n)
if bad:sys.exit('anchor mismatch')
if a.check:sys.exit(0)
if not a.o:sys.exit('give -o OUT')
open(a.o,'w',encoding='utf8').write(s);print('wrote',a.o)
