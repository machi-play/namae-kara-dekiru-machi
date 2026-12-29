#!/usr/bin/env python3
"""Tapping a seagull (カモメ) opens its card.

Before: a bird is a thing that reacts to a tap (callout 10: the whole flock scatters away from the finger), and callout 11 lets a tap on
a reacting thing show only its name tag 「鳥」 first; its card opens only on a tap on that tag or on a second tap on the thing. With birds
that second tap almost never lands: the gull has just flown off from the finger, and the tag stands beside the box of the whole flock
(over a seaside town, the five gulls circle the sea in a ring several units wide), often far from the gull that was tapped, and fades
after 4.5 s. So a tap on a gull showed a 「鳥」 tag somewhere else and no card. The swallows, sparrows and ムクドリ of inland towns behave
the same way (they share the 「鳥」 card). The card itself was the generic 「鳥」 card with one line naming the gulls, shown only when the
town's terrain is 海辺, while the app sends gulls to any town whose island has sea.

After: a tap on a bird opens its card at once, while the flock still scatters (every other reacting thing keeps the tag first).
Where the town's birds are gulls (the same test the app uses to choose them), the card is titled 「カモメ」 and says what they do here.

Usage:
  fix_gulltap.py --src IN -o OUT
  fix_gulltap.py --check [--src IN]     (verifies that the fix applies; writes nothing)
"""
import argparse, os, sys

MAIN = '/home/user/name-town/index.html'

EDITS = [
    # the birds' card: 「カモメ」 where the town's birds are gulls
    ('the birds card',
     "      birds:{t:'鳥',l:['羽ばたいては、すーっと長くすべるように、鳥たちが空をわたっていきます。',['sea','海辺のこの町の空を飛んでいるのは、カモメです。'],",
     "      birds:{get t(){return TT&&birdOf(TT)==='gull'?'カモメ':'鳥'},l:[['!gull','羽ばたいては、すーっと長くすべるように、鳥たちが空をわたっていきます。'],\n"
     "        ['gull','海の上を、白いカモメが大きく輪をえがいて飛んでいます。'],['gull','羽ばたいては、風に乗ってすーっと長くすべっていきます。'],"),
    # callout 11: birds are left out of the tag-first rule
    ('the tag-first rule, its note',
     "    /* 11: a tap on a thing that reacts shows only its name, in a small tag beside it, so its motion is seen whole; a tap on the tag, or a second tap on the thing, opens its card.\n",
     "    /* 11: a tap on a thing that reacts shows only its name, in a small tag beside it, so its motion is seen whole; a tap on the tag, or a second tap on the thing, opens its card.\n"
     "       A bird opens its card at once: the flock scatters from the finger, so a second tap would seldom find it.\n"),
    ('the tag-first rule',
     "if(!again){closeCard();tagOn(f,r);return}",
     "if(!again&&f.k!=='birds'){closeCard();tagOn(f,r);return}"),
]


def apply(src):
    for name, old, new in EDITS:
        if src.count(old) != 1:
            raise SystemExit('anchor not found exactly once: %s (count %d)' % (name, src.count(old)))
        src = src.replace(old, new)
    return src


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', default=MAIN)
    ap.add_argument('-o')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    src = open(a.src, encoding='utf-8').read()
    if a.check:
        apply(src)
        print('ok: the fix applies to', a.src)
        return
    if not a.o:
        sys.exit('-o OUT is required (the main app is never written)')
    out = os.path.realpath(a.o)
    if out == os.path.realpath(MAIN) or out.startswith(os.path.realpath(os.path.dirname(MAIN)) + os.sep):
        sys.exit('refusing to write under /home/user/name-town')
    open(a.o, 'w', encoding='utf-8').write(apply(src))
    print('wrote', a.o)


if __name__ == '__main__':
    main()
