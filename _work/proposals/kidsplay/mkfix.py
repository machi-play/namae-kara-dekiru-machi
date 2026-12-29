#!/usr/bin/env python3
"""dev only: writes fix_kidsplay.py with kp.js inlined"""
import pathlib
H = pathlib.Path(__file__).resolve().parent
K = (H / 'kp.js').read_text(encoding='utf8').rstrip('\n')
assert "'''" not in K
src = r'''#!/usr/bin/env python3
"""[kidsplay] 児童公園: children play on the swing and the slide (the user: 「ブランコとすべり台で遊ぶ動きも作って」).

By day (none at night, none while it snows; in winter in coats, knit caps, scarves and mittens) each 児童公園 has
  - a child on the swing seat by the slide, holding the chains, pumping it high (a 2.85 s pendulum up to 29 degrees: legs out and leaning back on the way
    forward, tucked and leaning in on the way back); now and then it lets the swing die down, rests, and pumps it up again; a tap's push takes over for a while;
  - a child going round the slide (about 14 s a round, at real speed): climbs the ladder rung by rung with a hand on each handrail, crosses the platform,
    sits behind the sit-down bar, leans forward under it and shuffles to the chute's start, slides down (2.2 m/s2 on the 38-degree run, slowing on the exit),
    gets off the exit onto its feet, runs back round the slide's open side to the fence, turns, and side-steps behind the ladder to climb again;
  - a parent on the bench, turning a little toward the child on the slide.
Built on the park of fix_park.py --variant 1 (公園案1): the slide's platform, ladder, handrails, rails, sit-down bar and chute, the swing's seats and chains,
and the bench are those it builds (the bench and the seats are found as built, so the bench may stand anywhere).
Stacking order: main -> fix_park.py --variant 1 -> fix_lmpeople.py -> fix_kidsplay.py.
usage: fix_kidsplay.py --check --src IN  |  fix_kidsplay.py --src IN -o OUT   (OUT never under /home/user/name-town)"""
import argparse, os, sys
MAIN = '/home/user/name-town'
KIDS = r\'\'\'
''' + K + r'''
\'\'\'
# the 児童公園's drawer ends with the bench and returns; the children go in just before that
EDITS = [(";return true}\n  if(u.k==='shed'){", ";\n" + KIDS.strip('\n') + "\n    return true}\n  if(u.k==='shed'){")]
def apply(t):
    for a, b in EDITS:
        n = t.count(a)
        if n != 1:
            sys.exit('anchor x%d: %r' % (n, a[:70]))
        t = t.replace(a, b)
    if t.count('[kidsplay]') != 1:
        sys.exit('[kidsplay] x%d (already applied?)' % t.count('[kidsplay]'))
    return t
if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('--src', required=True); p.add_argument('-o'); p.add_argument('--check', action='store_true')
    a = p.parse_args(); t = open(a.src, encoding='utf8').read()
    for need in ("[parkjoint]", "sw.userData.swing=2", "benchG("):
        if need not in t:
            sys.exit('not the park of fix_park.py --variant 1: %r missing' % need)
    if a.check:
        apply(t); print('check ok:', a.src); sys.exit()
    if not a.o:
        sys.exit('give -o OUT')
    o = os.path.realpath(a.o)
    if o == MAIN or o.startswith(MAIN + '/'):
        sys.exit('refusing: never write under /home/user/name-town')
    open(a.o, 'w', encoding='utf8').write(apply(t)); print('wrote', a.o)
'''
src = src.replace("r\\'\\'\\'", "r'''").replace("\\'\\'\\'", "'''")
(H / 'fix_kidsplay.py').write_text(src, encoding='utf8')
print('ok')
