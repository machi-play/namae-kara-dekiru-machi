#!/usr/bin/env python3
"""aichip: every character of the name that brings a meaning shows (later_list 477: 「なんで愛が入らないの？」).

Now: meanings() keeps one character per meaning, the first in the name. In 結愛, 結 and 愛 both bring the heart plaza,
so 愛 never shows on the name card, in the list of characters or in the story.
Fix: the town is made from the same characters as before (T.hits is unchanged, so every town stays exactly the same).
For showing only, T.hitsShow also keeps the other kanji of the name that bring the same meaning. They are shown in
the name card's circles, in the list of characters and in the opening's list, and they point to the same thing.
The story names them together: 「結」と「愛」がハートの広場.
usage: fix_aichip.py --src IN -o OUT  |  --check [--src IN]"""
import argparse, os, sys
MAIN = '/home/user/name-town/index.html'
R = [
 ("return hits.sort((a,b)=>a.pos-b.pos).filter(h=>!seen.has(h.e)&&seen.add(h.e));",
  "const srt=hits.sort((a,b)=>a.pos-b.pos),out=srt.filter(h=>!seen.has(h.e)&&seen.add(h.e));"
  "/* [aichip] for showing only: the other kanji of the name that bring a meaning already kept (結 and 愛 both bring the heart plaza) */"
  "out.show=srt.filter(h=>out.includes(h)||/^[\\u3400-\\u9fff]$/.test(h.src));return out;"),
 ("const hA=A.hits,hB=two?B.hits:[],all=hA.concat(hB);",
  "const hA=A.hits,hB=two?B.hits:[],all=hA.concat(hB),allShow=hA.show.concat(two?B.hits.show:[]);"),
 ("nbird,cv,hits:all,", "nbird,cv,hits:all,hitsShow:allShow,"),
 ("window.__lab=lab;const HS=T.hits.filter(h=>lab(h)!==null);",
  "window.__lab=lab;const HS=(T.hitsShow||T.hits).filter(h=>lab(h)!==null);"),
 ("const ms=HS.length?'名前の'+HS.map(h=>`「${h.src}」が${lab(h)}`).join('、')+'を連れてきました。':'';",
  "/* [aichip] characters that bring the same thing are named together */"
  "const msG=[];HS.forEach(h=>{const l=lab(h),g=msG.find(x=>x.l===l);if(g)g.s.push(h.src);else msG.push({l,s:[h.src]})});"
  "const ms=msG.length?'名前の'+msG.map(g=>g.s.map(s=>`「${s}」`).join('と')+`が${g.l}`).join('、')+'を連れてきました。':'';"),
 ("hits=T.hits.filter(h=>{if(lab(h)===null)return false;const k=h.src+'|'+lab(h);",
  "hits=(T.hitsShow||T.hits).filter(h=>{if(lab(h)===null)return false;const k=h.src+'|'+lab(h);"),
]
p = argparse.ArgumentParser(); p.add_argument('--src', default=MAIN); p.add_argument('-o'); p.add_argument('--check', action='store_true')
a = p.parse_args(); t = open(a.src, encoding='utf8').read()
bad = [(o[:60], t.count(o)) for o, _ in R if t.count(o) != 1]
if bad:
    for o, c in bad: print('anchor x%d: %s' % (c, o))
    sys.exit(1)
if a.check: print('check ok: %d anchors' % len(R)); sys.exit()
if not a.o: sys.exit('-o is required')
ro = os.path.realpath(a.o)
if ro.startswith(os.path.realpath(os.path.dirname(MAIN)) + os.sep): sys.exit('refusing to write into the main app folder')
for o, n in R: t = t.replace(o, n)
open(a.o, 'w', encoding='utf8').write(t); print('wrote', a.o)
