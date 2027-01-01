#!/usr/bin/env python3
"""[swinghigh] 児童公園: the child on the swing goes higher.

Applies on top of fix_kidsplay2.py (the child on the swing is that patch's). There the child pumps the swing up to 0.5 rad (29 degrees: the seat
rises 24 cm) on a fixed 2.85 s swing; the user asked whether it could go a bit higher.
  --variant 1: up to 0.66 rad (38 degrees, the seat 41 cm up)
  --variant 2: up to 0.87 rad (50 degrees, the seat 70 cm up)
What changes, and nothing else:
  - the top angle;
  - the swing's time follows its angle as a pendulum's does (1.97 m from the pivot to the seat: 2.81 s for a small swing, lengthened by angle^2/16:
    2.85 s at 29 degrees as before, 2.89 s at 38, 2.94 s at 50), so it slows a little as it is pumped up and quickens as it dies down;
  - a higher swing takes longer to pump up and to die down; the 40 s round (high, dying down, at rest, pumping up: 24/6/3/7 s) becomes
    22/7/2.5/8.5 s (variant 1) or 20/8/2/10 s (variant 2).
The motion stays a sine (still at the top, fastest at the bottom), the legs go out and the body leans back on the way forward and tuck on the way
back as before (that pose already follows the swing). The seat, chains and child turn as one stiff piece about the pivot under the top bar, so they
stay as far from the bar (1.09 m) and the frame's legs (57 cm) as at rest. Measured on the built town over a whole round (now / 1 / 2):
furthest forward of the pivot 1.24 / 1.46 / 1.69 m, leaving 1.03 / 0.89 / 0.79 m to the front rail (2.3 m ahead); furthest back 1.07 / 1.33 / 1.61 m,
leaving 0.97 / 0.71 / 0.43 m to the back fence (2.1 m behind); lowest point 16 cm over the ground in all three.
Untouched: the empty seat beside it (still), the tap's push (up to 1.2 rad on any seat, as before), the landmark park's own swing set
(its empty seat rocks 0.35 rad, 20 degrees), the children's hours (by day, not at night, not while it snows), every random draw.
Each anchor must be found exactly once, or the script stops and names it.
usage: fix_swinghigh.py --variant 1|2 --check --src IN  |  fix_swinghigh.py --variant 1|2 --src IN -o OUT   (OUT never under /home/user/name-town)"""
import argparse, os, sys
MAIN = '/home/user/name-town'
# --variant: the top angle (rad), its words for the comment, and the round: high until H, died down by D, at rest until R, pumped up again by 40 s
VARS = {1: ('.66', '38 degrees', 22, 29, 31.5, '22 s swinging high, 7 s letting it die down, 2.5 s at rest, 8.5 s pumping it up again'),
        2: ('.87', '50 degrees', 20, 28, 30, '20 s swinging high, 8 s letting it die down, 2 s at rest, 10 s pumping it up again')}
def edits(v):
    A, deg, H, D, R, words = VARS[v]
    return [
        # the swing's numbers: the top angle, and a small swing's rate in place of one fixed rate
        ("the pivot at 0): the board's top Y, a hand on each chain CX out; a swing of 2.85 s (about 2 m of chain), at most 29 degrees */",
         "the pivot at 0): the board's top Y, a hand on each chain CX out; [swinghigh] at most %s; a small swing takes 2.81 s (1.97 m from the pivot to the seat) */" % deg),
        ("CX=Math.abs(st.chain.position.x)-.001,W2=2*Math.PI/2.85,A0=.5;let ps=0,tf=1,tk=0;",
         "CX=Math.abs(st.chain.position.x)-.001,W2=2*Math.PI/2.81,A0=%s;let ps=0,tf=1,tk=0;" % A),
        # the round, and the swing's time following its angle
        ("/* 24 s swinging high, 6 s letting it die down, 3 s at rest, 7 s pumping it up again */\n          const c=tk%40,a=(c<24?1:c<30?1-sm(c,24,30):c<33?0:sm(c,33,40))*tf;ps+=W2*dt;seat(-A0*a*Math.sin(ps),a)}))}",
         "/* [swinghigh] %s; the higher it swings the longer each swing takes, as a pendulum's does (by the angle squared over 16) */\n          const c=tk%%40,a=(c<%s?1:c<%s?1-sm(c,%s,%s):c<%s?0:sm(c,%s,40))*tf;ps+=W2/(1+(A0*a)**2/16)*dt;seat(-A0*a*Math.sin(ps),a)}))}" % (words, H, D, H, D, R, R)),
    ]
def apply(t, v):
    if '[swinghigh]' in t:
        sys.exit('[swinghigh] is already in the source')
    if '[kidsplay]' not in t:
        sys.exit('apply fix_kidsplay2.py first: the child on the swing is its')
    for a, b in edits(v):
        n = t.count(a)
        if n != 1:
            sys.exit('anchor x%d: %r' % (n, a[:90]))
        t = t.replace(a, b)
    return t
if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('--src', required=True); p.add_argument('-o'); p.add_argument('--check', action='store_true'); p.add_argument('--variant', type=int, choices=[1, 2], required=True)
    a = p.parse_args(); t = open(a.src, encoding='utf8').read()
    if a.check:
        apply(t, a.variant); print('ok'); sys.exit()
    if not a.o:
        sys.exit('give -o OUT')
    o = os.path.realpath(a.o)
    if o == MAIN or o.startswith(MAIN + '/'):
        sys.exit('refusing: never write under /home/user/name-town')
    open(a.o, 'w', encoding='utf8').write(apply(t, a.variant)); print('wrote', a.o)
