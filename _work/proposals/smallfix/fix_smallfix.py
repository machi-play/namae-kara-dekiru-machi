#!/usr/bin/env python3
"""[smallfix] small fixes (two from the next-week list, one from 12/29).
B28 花畑の地面: a flower field's plots had their own ground colour (a bright yellow-green, '#86b84a'), unlike the lawn round them. Now they are the lawn's own colour
    (as the 菜の花 field's and the nemophila hill's already were), and change with the seasons as the lawn does.
B35 山のカード: in a mountain town a tap on a tall block of flats, more than 75 cm above its plot's ground, gave the mountain's card (the rule meant "above anything
    built there", but a block is 1 to 1.9 m tall). Now, on a plot with a building, only a point above that building's own height is the mountain.
カードの文 (12/29: 「２段落目改行できたらいい」): a card's sentences ran on in one paragraph, so the second began in the middle of a line (「…灯台です。夕/方になると…」).
    Now the lighthouse's card by day, and only that card, is set in three lines as the user gave them: 「岬のはしに立つ、赤と白の灯台です。」「夕方になると、てっぺんのランタンに」「灯りがともります。」
    (the other cards are as they were: 「他は確認していないので変えない」).
鳥居のカード (12/29): the first sentence without 「野に」 (the torii does not always stand in a field): 「参道もお社もなく、赤い鳥居だけがすっと立っています。」
usage: fix_smallfix.py (--check | -o OUT) --src IN   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
EDITS = [
 ("col=c.fld&&!nemoB()&&fieldKind()!=='nano'/* [nanolawn] the 菜の花 field's ground is the lawn round it */?(winter?'#93a374':'#86b84a'):capTone(c,cc);",
  "col=capTone(c,cc)/* [smallfix] a flower field's ground is the lawn round it, whatever the flower */;"),
 ("(ls.length?`<div class=\"coP\">${esc(ls.join(''))}</div>`:'')+'</div>';",
  "(ls.length?`<div class=\"coP\">${esc(ls.join('')).replace(/\\n/g,'<br>')/* [smallfix] a card's text may ask for a new line */}</div>`:'')+'</div>';"),
 ("light:{t:'灯台',l:['岬のはしに立つ、赤と白の灯台です。',", "light:{t:'灯台',l:['岬のはしに立つ、赤と白の灯台です。\\n',"),
 ("['!lit','夕方になると、てっぺんのランタンに灯りがともります。']", "['!lit','夕方になると、てっぺんのランタンに\\n灯りがともります。']"),
 ("l:['参道もお社もなく、赤い鳥居だけが野にすっと立っています。',", "l:['参道もお社もなく、赤い鳥居だけがすっと立っています。',"),
 ("if(T.ter==='山あい'&&p.y>c.e*.3+.75)return 'mountain';",
  "if(T.ter==='山あい'&&p.y>c.e*.3+(c.o&&c.o.k==='b'?c.o.fl*.38+.6/* [smallfix] over a building: only above its own roof */:.75))return 'mountain';"),
]
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
for old, new in EDITS:
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:60]))
for old, new in EDITS:
    t = t.replace(old, new)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
