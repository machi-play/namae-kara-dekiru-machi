#!/usr/bin/env python3
"""[hilllookout] 丘の上の町にはいつも見晴らし公園: every town on a hill (ter 丘の上) has the 見晴らし公園 (landmark 'lookout') on its top level.

Main: the lookout is placed only when a name character asks for it (丘岡台斜…, 眺望景見視…, romaji view); the other hill characters
(陸野原坂…, こざとへん, つちへん, 段, 勾阪壇…, oka/riku/hill) make a hill town without it.
Now, in layout, after the name's own landmarks are placed (they keep their sites: they stand on the bottom level, the lookout on level 3 or
higher), a hill town that has no lookout yet runs the lookout's own placement (lkPlace) once more. It is an extra landmark: it takes no
landmark's place and counts toward no limit. Where the top level has no room it is simply left out (the observation-tower stand-in is
kept only for a name that asked for the lookout, as in main).
The collection (見つけた名所) counts the lookout wherever the town has one. The card and the guide already work from the town's cells.
With [emptyblock] in the source (apply this after fix_emptyblock.py): a 名所's block (one more use at most, a few trees, nothing added) is not
flooded from the lookout. Its own block is its hilltop, where nothing is put anyway; flooded from it, the block ran down over the terrace wall
onto the lawn below (that flood keeps to levels 1-2 but not to the landmark's level), so nearly every hill town would have lost uses there.
That one edit is made exactly once when [emptyblock] is present, and not at all when it is absent.
usage: fix_hilllookout.py [--check] [--src IN] [-o OUT]   (default src: /home/user/name-town/index.html)
Every anchor must match exactly once or nothing is written; never writes under /home/user/name-town."""
import argparse, os, sys

MAIN = '/home/user/name-town/index.html'

EDITS = [
 # layout: the extra lookout, after the name's landmarks and before main's tower stand-in for a lookout that found no room
 ("  /* [lookout] a lookout that found no room up high is the observation tower in the town's story too */\n",
  "  /* [hilllookout] a town on a hill always has its 見晴らし公園 up high: where no name brought it, it is added beside the name's landmarks (it takes none of their sites)\n"
  "     when the top level has room; a name that asked for it and found no room keeps main's stand-in, the observation tower */\n"
  "  if(T.ter==='丘の上'&&!lms.includes('lookout')&&![T.A,T.B,T.lm2].some(p=>p&&(p.lm||p).k==='lookout'))lkPlace();\n"
  "  /* [lookout] a lookout that found no room up high is the observation tower in the town's story too */\n"),
 # collection: the lookout counts as found wherever the town has one
 ("if(T.lm2&&T.lay?.lms?.includes(T.lm2.k))lm.push(T.lm2.k==='zoo'&&T.fx.has('small')?'farm':T.lm2.k);\n",
  "if(T.lm2&&T.lay?.lms?.includes(T.lm2.k))lm.push(T.lm2.k==='zoo'&&T.fx.has('small')?'farm':T.lm2.k);"
  "/* [hilllookout] the hill town's own lookout too */if(T.lay?.lms?.includes('lookout')&&!lm.includes('lookout'))lm.push('lookout');\n"),
]

# with [emptyblock]: the lookout seeds no 名所's block
EB = ("const LK=new Map(),LB=[],_lb=LMC.forEach(m=>{if(LK.has(m))return;",
      "const LK=new Map(),LB=[],_lb=LMC.forEach(m=>{if(LK.has(m)||m.o.ref.lm==='lookout'/* [hilllookout] the lookout's block is its hilltop: it does not run down onto the lawn below */)return;")

ap = argparse.ArgumentParser()
ap.add_argument('--src', default=MAIN)
ap.add_argument('-o', '--out', default=None)
ap.add_argument('--check', action='store_true')
a = ap.parse_args()
src = open(a.src, encoding='utf-8').read()
if '[emptyblock]' in src:
    EDITS.append(EB)
bad = [o[:80] for o, n in EDITS if src.count(o) != 1]
if bad:
    sys.exit('anchor not found exactly once: ' + ' | '.join(bad))
if a.check:
    print('check ok: %d anchors%s' % (len(EDITS), ' (with emptyblock)' if EB in EDITS else ''))
    sys.exit(0)
out = os.path.realpath(a.out or a.src)
if out == '/home/user/name-town' or out.startswith('/home/user/name-town/'):
    sys.exit('refusing to write under /home/user/name-town')
for o, n in EDITS:
    src = src.replace(o, n)
open(out, 'w', encoding='utf-8').write(src)
print('wrote', out)
