#!/usr/bin/env python3
"""[swing2] 公園のブランコ: only one seat swings (later_list 377 「ブランコを揺らすのは片方だけ」).

Now (main): the park's swing set has two seats and both swing all the time (the blue one ±20°, the red one ±7°, out of step);
with the tap reactions of [callout] 10-12, a tap pushes BOTH seats of the set up high (the 児童公園's two seats too).

  --variant 1  片方だけこぐ＋となりはかすかに: the blue seat swings as before; the red one hangs, only rocking a little (±1.1°) in time with it,
               a quarter swing behind, as the empty seat of a real double swing does through the shared top bar. A tap pushes only the seat nearest the tap.
  --variant 2  片方だけこぐ＋となりは止まったまま: the blue seat swings as before; the red one hangs still and moves only when it is tapped
               (a tap pushes only the seat nearest the tap).

Anchors: the idle swing (in main) and the tap reaction (in the output of fix_callout.py --variant 10/11/12, or in callout/src/rx10.js).
Each is replaced exactly once where present; a source with neither is refused. No random draws, nothing added to the town.

  python3 fix_swing2.py --check [--src FILE]
  python3 fix_swing2.py --variant N --src IN -o OUT        (OUT may not be inside /home/user/name-town/)
"""
import argparse, os, sys
MAIN = '/home/user/name-town/index.html'

IDLE_MARK = 'PC.seatB'
IDLE = [
    ('/* the A-frame swing set */',
     {1: '/* the A-frame swing set: one seat swings (the blue one); the empty red one only rocks a little in time with it, a quarter swing behind, through the shared top bar (later_list 377) */',
      2: '/* the A-frame swing set: one seat swings (the blue one); the empty red one hangs still (later_list 377) */'}),
    ('anim.push(t=>{sw.rotation.x=Math.sin(t*.0022+q*1.9)*(q?.35:.12)})',
     {1: 'anim.push(q?t=>{sw.rotation.x=Math.sin(t*.0022+1.9)*.35}:t=>{sw.rotation.x=Math.sin(t*.0022+.33)*.02})',
      2: 'if(q)anim.push(t=>{sw.rotation.x=Math.sin(t*.0022+1.9)*.35})'}),
]
TAP_MARK = 'rxSwing'
TAP_NEW = ('function rxSwing(lp){let S=[],bd=1e9;world.traverse(o=>{if(o.userData.swing&&o.visible){const p=rxWP(o),d=Math.hypot(p.x-lp.x,p.z-lp.z);'
           'if(d<(o.userData.swing===1?.42:.2)&&lp.y>p.y-.6&&d<bd){bd=d;S=[o]}}});')
TAP = [
    ('both seats of the set near the tap swing up high and settle back',
     {1: 'only the seat nearest the tap swings up high and settles back; the other goes on as it was (later_list 377)',
      2: 'only the seat nearest the tap swings up high and settles back; the other goes on as it was (later_list 377)'}),
    ('function rxSwing(lp){const S=[];world.traverse(o=>{if(o.userData.swing&&o.visible){const p=rxWP(o);if(Math.hypot(p.x-lp.x,p.z-lp.z)<(o.userData.swing===1?.42:.2)&&lp.y>p.y-.6)S.push(o)}});',
     {1: TAP_NEW, 2: TAP_NEW}),
]
VARIANTS = (1, 2)


def groups(t):
    """the anchor groups present in t; each anchor of a present group must occur exactly once"""
    out = []
    for name, mark, reps in (('idle', IDLE_MARK, IDLE), ('tap', TAP_MARK, TAP)):
        if mark not in t:
            continue
        for a, _ in reps:
            n = t.count(a)
            if n != 1:
                sys.exit('%s anchor x%d: %r' % (name, n, a[:70]))
        out.append((name, reps))
    if not out:
        sys.exit('neither the swing set nor the tap reaction is in this source')
    return out


def apply(t, v):
    for _, reps in groups(t):
        for a, b in reps:
            t = t.replace(a, b[v])
    return t


p = argparse.ArgumentParser()
p.add_argument('--variant', type=int, choices=VARIANTS)
p.add_argument('--src', default=MAIN)
p.add_argument('-o')
p.add_argument('--check', action='store_true')
a = p.parse_args()
t = open(a.src, encoding='utf-8').read()
if a.check:
    g = groups(t)
    for v in VARIANTS:
        apply(t, v)
    print('check ok:', a.src, '| groups:', ', '.join(n for n, _ in g))
    sys.exit()
if not a.variant:
    sys.exit('give --variant N')
if not a.o:
    sys.exit('refusing: give -o OUT')
if os.path.realpath(a.o).startswith('/home/user/name-town/') or os.path.realpath(a.o) == os.path.realpath(MAIN):
    sys.exit('refusing: never write inside /home/user/name-town/')
open(a.o, 'w', encoding='utf-8').write(apply(t, a.variant))
print('wrote', a.o, 'variant', a.variant)
