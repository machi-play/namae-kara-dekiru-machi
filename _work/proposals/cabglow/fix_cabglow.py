#!/usr/bin/env python3
"""[cabglow] the train's cab windows (the front panes and the driver's side window: material cg, shared by the station train and every type of
fix_traintypes.py) light up at dusk and night, when the side windows (gl) do; by day they stay the dark glass they are now.
  --variant 1  運転席のうすあかり: a faint, cool light, much dimmer than the passenger windows (a real cab is kept dark at night so the driver can see out)
  --variant 2  客室と同じあかり: the same warm light as the passenger windows, a little softer so the headlight still stands out
Stacks with fix_traintypes.py in either order (its anchors are on other lines).
usage: fix_cabglow.py --variant N --src IN -o OUT | --check [--src IN]"""
import argparse, os, sys
MAIN = '/home/user/name-town/index.html'
TOWN = '/home/user/name-town'
A = "cg:TM('#1d2731',{roughness:.1,metalness:.3})};"
DAY = "{roughness:.1,metalness:.3}"
NEW = {
    1: "cg:TM('#1d2731',lit?{emissive:'#a6c2e0',emissiveIntensity:night?.3:.22,roughness:.2,metalness:.1}:%s)/* [cabglow] at dusk and night the cab glows faintly, cool and much dimmer than the passenger windows */};" % DAY,
    2: "cg:TM(lit?'#ffe3a8':'#1d2731',lit?{emissive:'#ffbe6a',emissiveIntensity:.8,roughness:.35}:%s)/* [cabglow] at dusk and night the cab glows warm like the passenger windows, a little softer so the headlight stands out */};" % DAY,
}


def apply(t, v):
    if t.count(A) != 1:
        sys.exit('anchor x%d: %s' % (t.count(A), A))
    return t.replace(A, NEW[v])


p = argparse.ArgumentParser()
p.add_argument('--variant', type=int, choices=sorted(NEW))
p.add_argument('--src', default=MAIN)
p.add_argument('-o')
p.add_argument('--check', action='store_true')
a = p.parse_args()
t = open(a.src, encoding='utf8').read()
if a.check:
    for v in NEW:
        apply(t, v)
    print('check ok')
    sys.exit()
if not a.variant:
    sys.exit('give --variant ' + '|'.join(map(str, NEW)))
o = os.path.realpath(a.o or '')
if not a.o or o == TOWN or o.startswith(TOWN + os.sep):
    sys.exit('refusing: give -o, never under ' + TOWN)
open(o, 'w', encoding='utf8').write(apply(t, a.variant))
print('wrote', o)
