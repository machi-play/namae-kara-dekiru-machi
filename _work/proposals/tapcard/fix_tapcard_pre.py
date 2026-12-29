#!/usr/bin/env python3
"""[tapcard, step before it] main now has fix_gulltap.py, which added a birds exception to the tag-first rule that fix_tapcard.py replaces.
fix_tapcard.py opens every card at once, so the exception is no longer needed: this takes the two gulltap edits to callout 11 back out
(the birds' card name カモメ stays), so that fix_tapcard.py's anchors match again.
usage: fix_tapcard_pre.py (--check | -o OUT) [--src IN]   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
EDITS = [
    ("       A bird opens its card at once: the flock scatters from the finger, so a second tap would seldom find it.\n", ""),
    ("if(!again&&f.k!=='birds'){closeCard();tagOn(f,r);return}", "if(!again){closeCard();tagOn(f,r);return}"),
]
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
for old, new in EDITS:
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:70]))
    t = t.replace(old, new)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
