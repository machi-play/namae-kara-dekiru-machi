#!/usr/bin/env python3
"""The first town ever made: a touch does not end the tour before its first card is up
(request: 「街を作った一回目は一つ目の案内まではスキップさせない」; there is no skip button: the tour ends when the screen is touched).
What it was: any pointer press, wheel or pinch on the stage (its buttons too), any key anywhere on the page, or the start of a drag ends the tour; one made between the
making screen lifting and the tour's start (the town coming down, the badge, the 2.4 s wait) means the tour never starts. A first visitor who touches the town as it
appears never sees a single card.
Now: the first town is the one made while the collection (name-town-found, kept by the app already; in memory when storage is refused, so then it is the first town of
this page visit) is still empty. From its making screen lifting until the tour's first card is up (or until it is known there is no tour), a press, click, wheel or pinch
on the stage and its buttons, and a key pressed there (not Tab), does nothing at all: the tour is not ended and the view is not moved under it. Keys typed elsewhere on
the page (the name field) work and no longer end the tour in that time. Making another town, or switching the mode, ends the hold. From the first card on, and for every
later town, all is as before. Nothing is added to or hidden from the screen; the making screen's own 「タップでスキップ」 is untouched.
No random draw is added or moved; the town is the same.
usage: fix_firstskip.py --src IN -o OUT  |  --check --src IN
"""
import argparse, os, sys
MAIN = '/home/user/name-town'

PAIRS = [
    # the hold's mark: the number of the first town's making (0: none)
    ("let mkTok=0,mkTimer=0,composing=false;",
     "let mkTok=0,mkTimer=0,composing=false,hold1=0/* [firstskip] the making (mkTok) of the first town ever made, from its making screen lifting until its tour's first card is up: till then no touch ends the tour */;"),
    # it starts as the making screen lifts, if nothing has been collected yet (collect() fills the collection right after)
    ("mk.classList.add('out');const nw=collect(T),",
     "mk.classList.add('out');hold1=found.lm.size||found.fx.size?0:tok;const nw=collect(T),"),
    # it ends when there is no tour to wait for
    ("live=alive;if(!hits.length)return;const its=tgo(T,hits,lab);",
     "live=alive;if(!hits.length){hold1=0;return}const its=tgo(T,hits,lab);"),
    ("if(!st.length)return;st.push({P:P0,g:rm?0:2200});",
     "if(!st.length){hold1=0;return}st.push({P:P0,g:rm?0:2200});"),
    # or when the first card is up
    ("if(!tour.hold){const it=s.it;openCard(",
     "if(!tour.hold){hold1=0;const it=s.it;openCard("),
    # while it lasts: what is done on the stage is stopped before anything hears it; the rest of the page is left alone
    ("const quit=()=>{const m=$('mk');if(m.hidden||m.classList.contains('out'))userIn=true;clear();if(tour){tour=null;closeCard()}};\n"
     "    fig.addEventListener('pointerdown',quit,true);['wheel','gesturestart'].forEach(k=>fig.addEventListener(k,quit,{capture:true,passive:true}));addEventListener('keydown',quit);",
     "/* [firstskip] during the first town's hold a press, a click, a wheel, a pinch or a key (not Tab) on the stage goes no further: it neither ends the tour nor moves the view under it */\n"
     "    const hush=e=>{const h=hold1>0&&hold1===mkTok;if(h&&e.target instanceof Node&&fig.contains(e.target)&&e.key!=='Tab'){e.stopPropagation();if(e.cancelable)e.preventDefault()}return h};\n"
     "    const quit=e=>{if(hush(e))return;const m=$('mk');if(m.hidden||m.classList.contains('out'))userIn=true;clear();if(tour){tour=null;closeCard()}};\n"
     "    fig.addEventListener('pointerdown',quit,true);fig.addEventListener('click',hush,true);fig.addEventListener('wheel',quit,{capture:true,passive:false});fig.addEventListener('gesturestart',quit,true);addEventListener('keydown',quit,true);"),
]

def patch(t):
    if '[firstskip]' in t:
        sys.exit('already applied')
    for a, b in PAIRS:
        n = t.count(a)
        if n != 1:
            sys.exit(f'anchor x{n}: {a[:90]}')
        t = t.replace(a, b)
    return t

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    t = patch(open(a.src, encoding='utf8').read())
    if a.check:
        print('ok: %d anchors, each once' % len(PAIRS)); return
    if not a.o:
        sys.exit('-o OUT needed')
    if os.path.realpath(a.o).startswith(MAIN + '/') or os.path.realpath(a.o) == MAIN:
        sys.exit('refusing to write under ' + MAIN)
    open(a.o, 'w', encoding='utf8').write(t); print('wrote', a.o)

if __name__ == '__main__':
    main()
