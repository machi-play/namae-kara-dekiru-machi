#!/usr/bin/env python3
"""Intro explainer card: the typing caret follows the name as it is typed.
The name's characters were hidden with opacity only, so they kept their width and the
caret stood after the whole (invisible) name from the start. Hidden characters now take
no width until they appear. Exact-once replacements; --check verifies only."""
import argparse, os, sys
R=[
 ('.ity i{font-style:normal;display:inline-block;opacity:0}',
  '.ity i{font-style:normal;display:inline-block;opacity:0;max-width:0;overflow:hidden;vertical-align:bottom}'),
 ('@keyframes ishow{to{opacity:1}}',
  '@keyframes ishow{to{opacity:1;max-width:5em}}'),
 ('@keyframes iout{from{opacity:1}to{opacity:0}',
  '@keyframes iout{from{opacity:1;max-width:5em}to{opacity:0;max-width:5em}'),
 ('.hold .c1,.hold .c2,.hold .ibd,.hold .ichips li,.hold .ipic{opacity:1}',
  '.hold .c1,.hold .c2,.hold .ibd,.hold .ichips li,.hold .ipic{opacity:1}.hold .c1,.hold .c2{max-width:5em}'),
 ('.ity i,.ibd,.ichips li,.ipic{opacity:1!important}}',
  '.ity i,.ibd,.ichips li,.ipic{opacity:1!important}.ity i{max-width:5em!important}}'),
]
ap=argparse.ArgumentParser();ap.add_argument('--src',default='/home/user/name-town/index.html');ap.add_argument('-o');ap.add_argument('--check',action='store_true');a=ap.parse_args()
s=open(a.src,encoding='utf8').read()
for o,n in R:
    c=s.count(o)
    if c!=1: sys.exit(f'anchor count {c}: {o[:60]}')
    s=s.replace(o,n)
if a.check: print('check ok: all',len(R),'anchors exactly once');sys.exit()
if not a.o: sys.exit('-o required')
if os.path.realpath(a.o).startswith('/home/user/name-town/'): sys.exit('refusing to write into name-town')
open(a.o,'w',encoding='utf8').write(s);print('wrote',a.o)
