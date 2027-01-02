#!/usr/bin/env python3
"""[popcount] the town's population follows the buildings that stand in it (user: 「建物の数に合わせて人口を決める形に変えて」, 「まちらしい数に」).
Before: a lottery, 800 + popR*46000, x2.5 for a big town (大 広 …), /6 for a small village (小 村 …): nothing to do with the town drawn.
Now: every dwelling of the layout counts as 100 people. A house (one or two floors) is one dwelling; an apartment block is two dwellings
on each floor, none on a ground floor that is a shop. Landmarks and everything else count nothing. The sum is spread by -8 % to +8 % with
the same draw popR as before and rounded to 10. The big and small factors are gone: such towns already have more or fewer buildings.
makeTown keeps popR (no random draw is added, removed or moved); popOf(T) reads T.lay, which both callers of makeTown set before anything
reads the population (the profile row, the two story sentences; the share picture reads the profile row).
[not in proportion] the count d of dwellings is raised to the power 3.4 (times .00192): 45 dwellings about 800 people, 75 about 4,500,
107 about 15,000, 170 about 74,000, so a village reads as a village and a big town as a city.
A town that is neither a small village nor one with a deep forest has 3,000 more (user: an ordinary town has about 3,000 at least).
usage: fix_popcount.py --src IN (--check | -o OUT)"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('--check', action='store_true'); ap.add_argument('-o')
a = ap.parse_args()
E = [
 ("  let pop=800+popR*46000;if(fx.has('big'))pop*=2.5;if(fx.has('small'))pop/=6;\n", ""),
 (",pop:Math.round(pop/10)*10,food,", ",popR,food,"),
 ("    bridge:two?(B.first+A.first+'橋'):'',riverPh:r()*6};\n}\n",
  "    bridge:two?(B.first+A.first+'橋'):'',riverPh:r()*6};\n}\n"
  "/* [popcount] the population, from the buildings of the layout: 100 people for each dwelling (a house is one; an apartment block has two on\n"
  "   each floor, none on a shop's ground floor), spread by up to 8 % either way with the town's own draw popR, rounded to 10 */\n"
  "const popOf=T=>Math.round((T.lay.all.reduce((s,c)=>{const o=c.o;return o&&o.k==='b'?s+(o.apt?2*(o.fl-(o.shop?1:0)):1):s},0)**3.4*.00192+(T.fx.has('small')||T.fx.has('forest')?0:3000))*(.92+.16*T.popR)/10)*10;\n"),
 ("['人口',T.pop.toLocaleString(", "['人口',popOf(T).toLocaleString("),
 ("つながり、${T.pop.toLocaleString(", "つながり、${popOf(T).toLocaleString("),
 ("この町には${T.pop.toLocaleString(", "この町には${popOf(T).toLocaleString("),
]
t = open(a.src, encoding='utf-8').read()
for old, new in E:
    if t.count(old) != 1: sys.exit('anchor x%d: %s' % (t.count(old), old[:70]))
    t = t.replace(old, new)
if a.check: print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'): sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t); print('ok')
