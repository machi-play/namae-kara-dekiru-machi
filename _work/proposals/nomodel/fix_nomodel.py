#!/usr/bin/env python3
"""Remove every card's モデル/お手本 line (CARD .m) and the code and CSS that showed it."""
import argparse, pathlib, re, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', default='/home/user/name-town/index.html'); ap.add_argument('-o'); ap.add_argument('--check', action='store_true'); a = ap.parse_args()
t = pathlib.Path(a.src).read_text(encoding='utf8')
FIX = [("+(D.m?`<div class=\"com7\">${esc(D.m)}</div>`:'')", ""),
       (".cocard .com7{font-size:11.5px;color:#8a7866;margin-top:7px;padding-top:5px;border-top:1px dashed #ead9c6}", "")]
for o, n in FIX:
    if t.count(o) != 1: sys.exit(f'anchor count {t.count(o)}: {o[:50]}')
    t = t.replace(o, n)
M = re.findall(r"(\w+:\{t:'[^']*'),m:'[^']*'", t)
if len(M) != 11: sys.exit(f'expected 11 cards with m, got {len(M)}')
t = re.sub(r"(\w+:\{t:'[^']*'),m:'[^']*'", r"\1", t)
if 'com7' in t or re.search(r"m:'(モデル|お手本)", t): sys.exit('leftover')
if a.check: print('check ok: 2 anchors once, 11 cards'); sys.exit()
o = pathlib.Path(a.o).resolve()
if str(o).startswith('/home/user/name-town'): sys.exit('refuse to write under /home/user/name-town')
o.write_text(t, encoding='utf8'); print('wrote', o)
