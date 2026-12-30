#!/usr/bin/env python3
"""[cobblebridge] 「橋も石畳の時は石畳にしたい」: in the cobbled town (石畳の旧市街) the road bridge's carriageway was a plain deck. It takes the streets' granite
pavers (the road-top shader COBR) now; the town's map of street cells gets the bridge cells' way, which the shader lays the courses by.
「前後の色差は揃える」: the bridge's footway was a warmer tone (#ddd6c8) than the streets' pavements it runs on from; in every town it takes the pavements' colour now
(with [whitepave]'s tone in the cobbled town, when that is in the file).
usage: fix_cobblebridge.py (--check | -o OUT) --src IN   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
PV = "pvC('#dcdcd8')" if 'pvC=c=>' in t else "'#dcdcd8'"
E = [("if(COB){const D=new Uint8Array(N*N*4);L.all.forEach(c=>{if(c.t!=='road')return;", "if(COB){const D=new Uint8Array(N*N*4);L.all.forEach(c=>{if(c.t!=='road'&&c.t!=='bridge'/* [cobblebridge] a bridge's way too: its deck is cobbled */)return;"),
     ("arc(-.499,.499,0,.035,nI-.001-.37,s*(.37+nI-.001)/2,CV.walk);[[n0,n1],...BK].forEach(([u0,u1])=>arc(u0,u1,0,.035,ow-nI+.001,s*(nI-.001+ow)/2,CV.walk));",
      "arc(-.499,.499,0,.035,nI-.001-.37,s*(.37+nI-.001)/2,WK);[[n0,n1],...BK].forEach(([u0,u1])=>arc(u0,u1,0,.035,ow-nI+.001,s*(nI-.001+ow)/2,WK));"),
     ('"walk":"#ddd6c8",', ''),
     ("wd=winter?'#cdd3d8':CV.deck;", "wd=winter?'#cdd3d8':CV.deck,WK=" + PV + "/* [cobblebridge] the footway in the colour of the streets' pavements, which it runs on from */;"),
     ("arc(-.5,.5,-.014,0,.738,0,wd,false);", "arc(-.5,.5,-.014,0,.738,0,wd,false,COB?COBR:{}/* [cobblebridge] */);")]
for old, new in E:
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:60]))
    t = t.replace(old, new)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
