#!/usr/bin/env python3
"""nocartap: a tap on a car gets no reaction (later_list 484: 「タッチした時の操作自体なくそう」).

Now a tap on a car flashes four glows at its ends (rxLamps with train=false). They were measured from the car's whole
group, shadow plane included, so they spread into a white haze (later_list 455). The car's reaction is removed: a tap
on a car (or the ambulance-less car kinds) returns no reaction and does not fall through to the street under it.
rxLamps stays for the train only, so its car branch goes.
usage: fix_nocartap.py --src IN -o OUT  |  --check [--src IN]"""
import argparse, os, sys
MAIN = '/home/user/name-town/index.html'
R = [
 ("const g=car||up.find(q=>q.isGroup&&q.parent===top)||up[0];rxLamps(g,false);return {n:'車',bb:rxBB([g])}}",
  "return null/* [nocartap] a car gets no tap reaction (later_list 484) */}"),
 ("tr=up.find(q=>q.userData.train);if(tr){rxLamps(tr,true);return", "tr=up.find(q=>q.userData.train);if(tr){rxLamps(tr);return"),
 ("/* 電車: its lights blink twice; 車: its lamps flash once (チカッ) */\n    function rxLamps(g,train){const E=rxEnds(g),s=E.w*(train?2.2:2.6),blink=train?a=>Math.max(Math.exp(-(((a-.25)/.12)**2)),Math.exp(-(((a-.75)/.12)**2))):a=>Math.exp(-(((a-.2)/.1)**2));\n"
  "      E.f.forEach(p=>rxGlow(g,p,'#fff4d6',s,blink,1.2));E.r.forEach(p=>rxGlow(g,p,train?'#fff4d6':'#ff8a7a',s*(train?1:.7),blink,1.2))}",
  "/* 電車: its lights blink twice */\n    function rxLamps(g){const E=rxEnds(g),s=E.w*2.2,blink=a=>Math.max(Math.exp(-(((a-.25)/.12)**2)),Math.exp(-(((a-.75)/.12)**2)));\n"
  "      E.f.concat(E.r).forEach(p=>rxGlow(g,p,'#fff4d6',s,blink,1.2))}"),
]
p = argparse.ArgumentParser(); p.add_argument('--src', default=MAIN); p.add_argument('-o'); p.add_argument('--check', action='store_true')
a = p.parse_args(); t = open(a.src, encoding='utf8').read()
bad = [(o[:60], t.count(o)) for o, _ in R if t.count(o) != 1]
if bad:
    for o, c in bad: print('anchor x%d: %s' % (c, o))
    sys.exit(1)
if a.check: print('check ok: %d anchors' % len(R)); sys.exit()
if not a.o: sys.exit('-o is required')
if os.path.realpath(a.o).startswith(os.path.realpath(os.path.dirname(MAIN)) + os.sep): sys.exit('refusing to write into the main app folder')
for o, n in R: t = t.replace(o, n)
if t.count('rxLamps(') != 2: sys.exit('rxLamps uses: %d' % t.count('rxLamps('))
open(a.o, 'w', encoding='utf8').write(t); print('wrote', a.o)
