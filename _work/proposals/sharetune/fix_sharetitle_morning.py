#!/usr/bin/env python3
"""[sharetitle] 「まちを送る」: the MORNING town's picture gets the readability the day's picture has.

  python3 fix_sharetitle_morning.py --src IN --variant 1|2 --check      verify that the anchor occurs exactly once (prints ok)
  python3 fix_sharetitle_morning.py --src IN --variant 1|2 -o OUT       write the patched app

It applies on a body that has fix_sharetitle_tuned.py (the day's look): that script's code (s6Plate, s6Word, tt.who, tt.cloud, the
birds' ink) reads a look's "tt"; here only the morning's look (S6TH.朝) gets its own values. No code is added.

Now: navy words on the morning's pale sky with a round white glow behind the name; nothing sets the title off, the marks are pale
yellow on near white (about 1.3:1), 「〜のまち」 is 50 px with rules 3 px thin.

  --variant 1   as the day: a deeper sky behind the label, the name and 「〜のまち」, in a dawn blue a touch more violet than the day's (56,106,196 at 96 %, .86 of
                that at y 430, gone at y 760: below it the morning's pale blue and its peach foot stay); the name, 「〜のまち」, its rules
                and the birds WHITE, the words with the day's soft navy shadow; the marks the day's yellow #ffd138, 14 px.
  --variant 2   the morning stays pale: the sky a shade deeper blue (#8ec6f0 / #d6e8f6, the peach foot as it is) and a warm white
                morning mist over the top (255,252,246 at 85 %, .86 of that at y 380, gone at y 640), so the words keep their navy on
                an even, nearly white ground; the marks a deeper yellow #f5b800, 14 px (the day's lighter yellow would be lost on white).
In both: the round glow gone, 「〜のまち」 56 px and its rules 4 px, the clouds 80 px lower (clear of 「〜のまち」), all as by day.
The blue family, the yellow marks, the coral label and the card stay. Day, dusk and night pictures do not change (no shared code is touched).
Inserted values are inside S6TH.朝; the comment before S6TH ([sharetitle] tt: ...) already describes them. It refuses to write under /home/user/name-town.
"""
import argparse, os, sys

FORBIDDEN = '/home/user/name-town'

A_MORN = ('"朝":{"sky":["#b5def7","#e6eff6","#ffe1cf"],"ink":"#1d3766","halo":[255,255,255,0.75],"cl":["#ffffff","#ffece0",1],'
          '"lb":["#e2604f","#fff"],"mk":"ray","sp":"#f7d548","sw":12,')
MORN = {
    '1': ('"朝":{"sky":["#b5def7","#e6eff6","#ffe1cf"],"ink":"#1d3766","halo":[255,255,255,0],'
          '"tt":{"top":["56,106,196",430,760,0.96],"ink":"#ffffff","sh":["rgba(12,40,96,.5)",14,4],"who":[56,4],"cloud":80},"cl":["#ffffff","#ffece0",1],'
          '"lb":["#e2604f","#fff"],"mk":"ray","sp":"#ffd138","sw":14,'),
    '2': ('"朝":{"sky":["#8ec6f0","#d6e8f6","#ffe1cf"],"ink":"#1d3766","halo":[255,255,255,0],'
          '"tt":{"top":["255,252,246",380,640,0.85],"who":[56,4],"cloud":80},"cl":["#ffffff","#ffece0",1],'
          '"lb":["#e2604f","#fff"],"mk":"ray","sp":"#f5b800","sw":14,'),
}
# the day's code that reads a look's tt must be there (fix_sharetitle_tuned.py)
NEED = ["const s6Plate=(c,W,tt)=>{if(tt.top){const [col,y1,y2,a]=tt.top,", "  s6Word=(c,th,tt,s,x,y)=>{", "tt.who?tt.who[0]:50", "cloudY:S6L.cloudY+th.tt.cloud"]


def one(t, s):
    n = t.count(s)
    if n != 1:
        sys.exit('anchor occurs %d times (need exactly 1): %r' % (n, s[:90]))


def patch(t, v):
    for s in NEED:
        one(t, s)
    one(t, A_MORN)
    return t.replace(A_MORN, MORN[v])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--src', required=True)
    ap.add_argument('--variant', choices=['1', '2'], required=True)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('-o')
    a = ap.parse_args()
    t = patch(open(a.src, encoding='utf-8').read(), a.variant)
    if a.check:
        print('ok'); return
    if not a.o:
        sys.exit('give --check or -o OUT')
    if os.path.abspath(a.o).startswith(FORBIDDEN):
        sys.exit('refusing to write under ' + FORBIDDEN)
    open(a.o, 'w', encoding='utf-8').write(t); print('ok')


main()
