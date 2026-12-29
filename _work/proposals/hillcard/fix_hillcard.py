#!/usr/bin/env python3
"""[hillcard] in a 丘の上 town, plain grass on the bottom level (level 1, the lowest a hill town has) was given the 「丘」 card, since the test was c.e>=1 (always true there).
It also came before an open lot's use, so in a hill town every lot (児童公園, 運動場, 祠, バス停 ...) showed 「丘」 too.
Now an open lot's use is tested first, and only the raised terraces' plain grass (level 2 and up) is the hill; the bottom level's grass is 空き地 (雪の空き地 in winter), as in a flat town.
The camera tour is unchanged: where() points the 丘の上 stop at summit(), the top level.
usage: fix_hillcard.py [--check] [--src IN] [-o OUT]   (default src: /home/user/name-town/index.html)"""
import sys, os, argparse
ap = argparse.ArgumentParser()
ap.add_argument('--src', default='/home/user/name-town/index.html')
ap.add_argument('-o', '--out', default=None)
ap.add_argument('--check', action='store_true')
a = ap.parse_args()
src = open(a.src, encoding='utf-8').read()

EDITS = [
 ("      if(T.ter==='丘の上'&&c.t==='grass'&&c.e>=1)return 'hill';\n"
  "      /* an open lot's use (when the density proposal is applied) */\n"
  "      if(c.use&&!c.useOff&&CARD['lot_'+c.use.k])return 'lot_'+c.use.k;\n",
  "      /* an open lot's use (when the density proposal is applied) */\n"
  "      if(c.use&&!c.useOff&&CARD['lot_'+c.use.k])return 'lot_'+c.use.k;\n"
  "      /* the hill is its raised terraces (a lot's use there stays its own); its bottom level (1) is ordinary ground */\n"
  "      if(T.ter==='丘の上'&&c.t==='grass'&&c.e>1)return 'hill';\n"),
]

bad = [o[:70] for o, n in EDITS if src.count(o) != 1]
if bad:
    sys.exit('anchor not found exactly once: ' + ' | '.join(bad))
if a.check:
    print('check ok: %d anchors' % len(EDITS)); sys.exit(0)
for o, n in EDITS:
    src = src.replace(o, n)
out = a.out or a.src
if os.path.realpath(out).startswith('/home/user/name-town/') or os.path.realpath(out) == '/home/user/name-town':
    sys.exit('refusing to write under /home/user/name-town')
open(out, 'w', encoding='utf-8').write(src)
print('wrote', out)
