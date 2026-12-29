#!/usr/bin/env python3
"""ふれあい牧場の門 (later_list 416): the farm's sign board (wider than the zoo's, for its longer name) stuck out past the ends of the gate beam.
The beam is made long enough on the farm gate that the board sits inside it, with a little wood showing at each end.
usage: fix_farmgate.py --check | [--src IN] -o OUT   (never writes the main file)"""
import sys, os
MAIN = os.path.realpath('/home/user/name-town/index.html')
A = "B(.5,.1,.05,'#8a5a3a',0,.42,.86);const farm=T.fx.has('small');"
B = "const farm=T.fx.has('small');B(farm?.6:.5,.1,.05,'#8a5a3a',0,.42,.86);"
def apply(t):
    n = t.count(A)
    if n != 1: sys.exit(f'anchor found {n} times')
    return t.replace(A, B)
a = sys.argv[1:]
src = a[a.index('--src')+1] if '--src' in a else MAIN
t = open(src, encoding='utf-8').read()
if '--check' in a: apply(t); print('ok'); sys.exit()
if '-o' not in a: sys.exit(__doc__)
out = a[a.index('-o')+1]
if os.path.realpath(out) == MAIN or os.path.realpath(out).startswith('/home/user/name-town/'): sys.exit('refusing to write the main file')
open(out, 'w', encoding='utf-8').write(apply(t)); print('wrote', out)
