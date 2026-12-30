#!/usr/bin/env python3
"""[cardscroll] 「カードを出したまま画面をスクロールダウンしていくと…カードの幅が急に変わったりして少しせわしない」: a tapped thing's card was placed afresh whenever the
part of the stage on the screen changed, so scrolling the page made it jump and switch between its narrow and its stage-wide size.
  --variant 1  while only the page scrolls, the card stays where it is on the stage (it goes off the screen with its thing; it need not follow)
  --variant 2  while only the page scrolls, the card may still move to stay on the screen, but keeps the width it has
A move of the view itself (turn, zoom, slide) places the card afresh, as before.
usage: fix_cardscroll.py (--check | -o OUT) --src IN --variant N   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true'); ap.add_argument('--variant', type=int, required=True, choices=[1, 2])
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
OLD = "if(!to||sg.some((v,i)=>Math.abs(v-o[i])>.5)){const c=fxPick(Rs,w,h,sg.slice(2,4));"
SC = "/* [cardscroll] sc: only the page has scrolled (the view itself has not moved) */const sc=to&&sg.every((v,i)=>i===2||i===3||Math.abs(v-o[i])<=.5);"
if a.variant == 1:
    E = [(OLD, SC + "if(sc)card.sg=sg/* the card stays where it is on the stage */;else if(!to||sg.some((v,i)=>Math.abs(v-o[i])>.5)){const c=fxPick(Rs,w,h,sg.slice(2,4));")]
else:
    E = [(OLD, SC + "if(!to||sg.some((v,i)=>Math.abs(v-o[i])>.5)){const c=fxPick(Rs,w,h,sg.slice(2,4),sc?to.w:null);"),
         ("function fxPick(Rs,w,h,V){", "function fxPick(Rs,w,h,V,KW){"),
         ("      return C.map((c,i)=>[c,c.ov*1e3+c.ko*.1+c.pen+i]).sort((a,b)=>a[1]-b[1])[0][0]}\n    const closeCard=",
          "      /* [cardscroll] KW: the width to keep while the page scrolls */return (KW!==null&&KW!==undefined&&C.some(c=>c.w===KW)?C.filter(c=>c.w===KW):C).map((c,i)=>[c,c.ov*1e3+c.ko*.1+c.pen+i]).sort((a,b)=>a[1]-b[1])[0][0]}\n    const closeCard=")]
for old, new in E:
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:60]))
    t = t.replace(old, new)
if a.check:
    print('ok', a.variant); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
