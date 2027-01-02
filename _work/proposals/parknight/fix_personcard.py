#!/usr/bin/env python3
"""[personcard] The 「まちの人」 card stands by its person, and stays by them.

What was wrong (found by reading the code and by tapping a walker in the library's forecourt in town 思; not the first guess, a hidden person picked by the tap:
every person's own `visible` was checked against the drawn people and none was hidden by a parent, faded or scaled away):
  - a tapped card keeps clear of "the thing's rectangles". For anything standing on a landmark's plot those include the whole landmark (the middle of its plot from
    the ground to its top: 「名所が隠れないようにカードは出す」). That is right for the landmark's own card and its parts, but it was applied to a person too: tap
    a walker in a park, a forecourt or the lookout park and the card was set clear of the whole landmark, above, below or beside it, its tail on the card's edge under
    the person's column. Zoomed in, that is a long way off (measured: 133 px from the person at once);
  - a tapped card is placed when it opens and again only when the view moves. A person walks on; the card and its tail stayed where they were (174 px away 8 s later);
  - when the person went indoors (or left round a corner) the card stayed open, pointing at the empty doorstep.

What the fix does, for the people's cards only (person, person_swim, person_monk); every other card is placed as before:
  - the person's card keeps clear of the person only, so it stands right by them (it may stand over part of the landmark they are in);
  - it is placed again whenever the person has moved 24 px on the stage since it was placed (it glides there, as it does when the view moves), so its tail stays at the person;
  - it closes when its person is no longer drawn.
No draw of the town's random streams is touched.
Each anchor must be found exactly once, or the script stops and names it.
usage: fix_personcard.py --check --src IN  |  fix_personcard.py --src IN -o OUT   (OUT never under /home/user/name-town)"""
import argparse, os, sys
MAIN = '/home/user/name-town'
REPL = [
    # the card knows the thing it follows
    ("f=()=>fo.localToWorld(W.copy(off));f.bb=()=>new THREE.Box3().setFromObject(fo);return {k,pt:f}}",
     "f=()=>fo.localToWorld(W.copy(off));f.bb=()=>new THREE.Box3().setFromObject(fo);/* [personcard] the thing itself: a person's card closes when they are no longer drawn */f.o=fo;return {k,pt:f}}"),
    # a person's card keeps clear of the person, not of the whole landmark they stand in
    ("if(card.pt&&TT){if(card.lb===undefined){const lc=lmCellAt(TT,world.worldToLocal(card.pt().clone()));",
     "if(card.pt&&TT){if(card.lb===undefined){const lc=/* [personcard] (not a person's card: it stands by the person) *//^person/.test(card.k)?null:lmCellAt(TT,world.worldToLocal(card.pt().clone()));"),
    # it is placed again when its person has walked on
    ("const sc=to&&sg.every((v,i)=>i===2||i===3||Math.abs(v-o[i])<=.5);if(sc)card.sg=sg/* the card stays where it is on the stage */;else if(!to||sg.some((v,i)=>Math.abs(v-o[i])>.5)){const c=fxPick(Rs,w,h,sg.slice(2,4));if(!to||c.s!==to.s||c.w!==to.w||c.ih!==to.ih||c.r.some((v,i)=>Math.abs(v-to.r[i])>2))to=c;card.sg=sg}",
     "const sc=to&&sg.every((v,i)=>i===2||i===3||Math.abs(v-o[i])<=.5),/* [personcard] a person's card follows them: placed again once they have walked 24 px on from where it was placed */mv=/^person/.test(card.k)&&!!card.rq&&!!Rs[0]&&Math.hypot(Rs[0][0]-card.rq[0],Rs[0][1]-card.rq[1])>24;"
     "if(sc&&!mv)card.sg=sg/* the card stays where it is on the stage */;else if(!to||mv||sg.some((v,i)=>Math.abs(v-o[i])>.5)){const c=fxPick(Rs,w,h,sg.slice(2,4));if(!to||c.s!==to.s||c.w!==to.w||c.ih!==to.ih||c.r.some((v,i)=>Math.abs(v-to.r[i])>2))to=c;card.sg=sg;card.rq=Rs[0]}"),
    # it closes when its person is no longer drawn
    ("function tplace(){if(!card)return;const r0=L.getBoundingClientRect(),",
     "function tplace(){if(!card)return;/* [personcard] a person gone indoors or round a corner: their card closes */if(/^person/.test(card.k)&&card.pt&&card.pt.o&&!card.pt.o.visible){closeCard();return}const r0=L.getBoundingClientRect(),"),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('-o')
    a = ap.parse_args()
    t = open(a.src, encoding='utf8').read()
    for old, new in REPL:
        n = t.count(old)
        if n != 1:
            sys.exit('anchor found %d times (need 1): %s' % (n, old[:90]))
        t = t.replace(old, new)
    if a.check:
        print('ok: %d anchors, each found once' % len(REPL))
        return
    if not a.o:
        sys.exit('give --check or -o OUT')
    if os.path.realpath(a.o).startswith(MAIN + '/') or os.path.realpath(a.o) == MAIN:
        sys.exit('refusing to write under ' + MAIN)
    open(a.o, 'w', encoding='utf8').write(t)
    print('wrote', a.o)


if __name__ == '__main__':
    main()
