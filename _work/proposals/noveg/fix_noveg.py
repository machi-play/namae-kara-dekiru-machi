#!/usr/bin/env python3
"""The kitchen garden (家庭菜園, lot use `veg`) leaves the town as an element.
It was never tied to a kanji: [emptyblock] gave it to a deep 空き地 of 10 lots or more that got no other use (and one more to a 空き地 of 14 lots or more).
That lot is still picked in the same way, with the same draw from [emptyblock]'s own stream, and still kept (use `open`): nothing is built on it,
it is drawn as plain lawn like any open lot, and door paths, moved trees and flowers keep off it as before. So every other thing in the town stays where it was.
Gone: the garden's builder (its draws came from the lot's own seed u.sd, used by nothing else), its card text (lot_veg) and its name in the comments.
usage: fix_noveg.py --check [--src IN] | [--src IN] -o OUT"""
import argparse, pathlib, sys
DEF = '/home/user/namae-kara-dekiru-machi/index.html'
EDITS = [
    # layout comments
    ("with nothing inside it (no ground, park, 祠 or garden) gets a big use",
     "with nothing inside it (no ground, park or 祠, no lot kept open) gets a big use"),
    ("else a new 児童公園 (fewer than two in town), 祠 (none yet) or 家庭菜園; one of 14 lots or more also a 家庭菜園.",
     "else a new 児童公園 (fewer than two in town) or 祠 (none yet), else one lot of it is kept open (use `open`: plain lawn, nothing built; door paths, moved trees and flowers keep off it); one of 14 lots or more keeps one more lot open."),
    ("(a 運動場 first, else a 児童公園, a 祠, a 家庭菜園); the others leave it",
     "(a 運動場 first, else a 児童公園, a 祠, a lot kept open); the others leave it"),
    # layout: the same lot, the same draw; only the kind's name changes
    ("IN=new Set(['gnd','park','hok','veg'])", "IN=new Set(['gnd','park','hok','open'])"),
    ("PR={gnd:0,park:1,hok:2,veg:3}", "PR={gnd:0,park:1,hok:2,open:3}"),
    ("for(const c0 of its(P).filter(c=>c.use.k!=='veg')){", "for(const c0 of its(P).filter(c=>c.use.k!=='open')){"),
    ("for(const k of [cnt('park')<2&&'park',cnt('hok')<1&&'hok','veg'])if(k&&place(S,k))break;",
     "for(const k of [cnt('park')<2&&'park',cnt('hok')<1&&'hok','open'])if(k&&place(S,k))break;"),
    ("if(S.filter(c=>bare(c)).length>=14&&!lmFull(S))place(S,'veg')});",
     "if(S.filter(c=>bare(c)).length>=14&&!lmFull(S))place(S,'open')});"),
    # the card
    ("      lot_veg:{t:'家庭菜園',l:['畝がならぶ、小さな家庭菜園です。',['!冬','トマトの支柱のそばで、葉っぱの野菜がすくすく育っています。'],['冬','冬の畑は、ひと休み。春の種まきを待っています。']]},lot_shed:",
     "      lot_shed:"),
]
# the builder: from its `if` to its `return true}`, the drawer's closing line kept
B0, B1 = "  if(u.k==='veg'){/* [emptyblock] 家庭菜園 (a household vegetable plot", "    [.27,.37].forEach(t=>Bx(.1,.006,.05,0,0,t,'#b5824e',false));return true}\n  return false};"
ap = argparse.ArgumentParser(); ap.add_argument('--src', default=DEF); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args(); t = pathlib.Path(a.src).read_text(encoding='utf8')
for old, new in EDITS:
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:70]))
    t = t.replace(old, new)
for s in (B0, B1):
    if t.count(s) != 1:
        sys.exit('anchor x%d: %s' % (t.count(s), s[:70]))
i, j = t.index(B0), t.index(B1)
if not 0 < j - i < 1500:
    sys.exit('builder: its end is not where it should be (%d)' % (j - i))
t = t[:i] + "  return false};" + t[j + len(B1):]
for w in ("'veg'", '菜園', 'lot_veg'):
    n = t.count(w) - (5 if w == "'veg'" else 0)  # 'veg' is also the greengrocer's shop type (八百屋): 5 uses, untouched
    if n:
        sys.exit('left over: %s x%d' % (w, n))
if a.check:
    print('ok: %d anchors, each exactly once' % (len(EDITS) + 2)); sys.exit(0)
if not a.o:
    sys.exit('-o OUT needed')
o = pathlib.Path(a.o).resolve()
if str(o).startswith('/home/user/name-town'):
    sys.exit('refusing to write under /home/user/name-town')
o.write_text(t, encoding='utf8'); print('wrote', o)
