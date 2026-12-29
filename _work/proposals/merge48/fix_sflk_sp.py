#!/usr/bin/env python3
"""sflk: remove the unused 季節の花 flag sflk (later_list 105).
No dictionary entry sets sflk any more, so its three reads are always false: the 季 line that picks the season's flower,
the tap card's aim at the flowers, and the tap card's kind. Removing them changes nothing a town draws or does.
usage: fix_sflk.py --src IN -o OUT  |  fix_sflk.py --check --src IN"""
import argparse,os,sys
MAIN=os.path.realpath('/home/user/name-town')
REPS=[
 ("  /* 季: the flower of the town's season (spring rapeseed, summer sunflowers, autumn cosmos, winter camellias) */\n  const flk0=flk;\n  if(!flk&&all.some(h=>h.e[4].sflk))flk={春:'nano',夏:'sun',秋:'cosmos',冬:'tsubaki'}[season];\n",
  "  const flk0=flk;\n"),
 ("if(f.includes('flowers')||e.sflk)return","if(f.includes('flowers'))return"),
 ("      if(e.sflk)return 'flowers';if(f.includes('lights'))","      if(f.includes('lights'))"),
]
ap=argparse.ArgumentParser();ap.add_argument('--src',required=True);ap.add_argument('-o');ap.add_argument('--check',action='store_true');a=ap.parse_args()
s=open(a.src,encoding='utf-8').read()
o4="(f.includes('flowers')||e.sflk)&&"  # [merge48] the two reads sunpin copied from the chip/card lines
if s.count(o4)!=2:sys.exit('anchor x%d: sunpin reads'%s.count(o4))
s=s.replace(o4,"f.includes('flowers')&&")
for o,n in REPS:
    if s.count(o)!=1:sys.exit('anchor x%d: %r'%(s.count(o),o[:60]))
    s=s.replace(o,n)
if 'sflk' in s:sys.exit('sflk still present')
if a.check:print('check ok');sys.exit()
if not a.o:sys.exit('need -o')
if os.path.realpath(a.o).startswith(MAIN+os.sep):sys.exit('refusing to write under '+MAIN)
open(a.o,'w',encoding='utf-8').write(s);print('wrote',a.o)
