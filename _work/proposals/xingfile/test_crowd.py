#!/usr/bin/env python3
"""TEST PAGE ONLY (never part of the app): four times as many walkers, standing closer at the start, so that several people meet on a zebra crossing often
and the single-file crossing ([xingfile]) can be watched. usage: test_crowd.py --src IN -o OUT"""
import argparse, os, sys
EDITS = [("for(let k=0,tries=0;k<nW&&tries<200;tries++){", "for(let k=0,tries=0;k<nW*4&&tries<800;tries++){"),
         ("if(!room(pos(s,u,[0,0,0]),tries<150?.6:.2))continue;", "if(!room(pos(s,u,[0,0,0]),.2))continue;")]
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o', required=True)
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
for o, n in EDITS:
    if t.count(o) != 1:
        sys.exit('anchor x%d: %s' % (t.count(o), o[:40]))
    t = t.replace(o, n)
if os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
