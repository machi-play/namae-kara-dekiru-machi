#!/usr/bin/env python3
"""「まちを送る」: the picture's label and the post's text say 「名前からできるまち」, as the app's title does (was 「名前からできたまち」).
usage: fix_sharetitle.py --src IN (--check | -o OUT)"""
import argparse, os, sys
PAIRS = [("const lt='名前からできたまち',lw=", "const lt='名前からできるまち',lw="),
         ("名前からできたまちは「${T.name}」。", "名前からできるまちは「${T.name}」。")]
p = argparse.ArgumentParser()
p.add_argument('--src', required=True); p.add_argument('-o'); p.add_argument('--check', action='store_true')
a = p.parse_args()
t = open(a.src, encoding='utf8').read()
for o, n in PAIRS:
    if t.count(o) != 1:
        sys.exit('anchor x%d: %s' % (t.count(o), o))
    t = t.replace(o, n)
if a.check:
    print('ok'); sys.exit(0)
if not a.o or os.path.realpath(a.o).startswith('/home/user/name-town'):
    sys.exit('need -o outside /home/user/name-town')
open(a.o, 'w', encoding='utf8').write(t); print('wrote', a.o)
