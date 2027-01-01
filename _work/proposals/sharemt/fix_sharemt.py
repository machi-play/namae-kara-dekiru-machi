#!/usr/bin/env python3
"""[sharemt] The share picture of a town with a mountain (山あい: world.userData.peak) is always taken from the starting
side, so the mountain stands at the back (user: 「いつも山が奥に来る向きに固定」). Before, every picture was turned to
the side the view faced at that moment, so a turned town could show its mountain at the side or in front of the town.
Towns without a mountain are as before (the side the view faces now).
Usage: fix_sharemt.py --src IN (--check | -o OUT)"""
import argparse, os, sys
E = [("az=Math.atan2(was.p.x-controls.target.x,was.p.z-controls.target.z)-Math.PI/4,L={birds:0,glow:bloom.enabled};",
      "az=/* [sharemt] a mountain town: the starting side, the mountain at the back */world.userData.peak?0:Math.atan2(was.p.x-controls.target.x,was.p.z-controls.target.z)-Math.PI/4,L={birds:0,glow:bloom.enabled};"),
     ("(a little further back\n     for a mountain's summit), turned to the side the view faces now.",
      "(a little further back\n     for a mountain's summit), turned to the side the view faces now ([sharemt] a mountain town: always the starting side).")]
def main():
    p = argparse.ArgumentParser(); p.add_argument('--src', required=True); p.add_argument('--check', action='store_true'); p.add_argument('-o')
    a = p.parse_args(); t = open(a.src, encoding='utf-8').read()
    for o, n in E:
        if t.count(o) != 1: sys.exit('anchor x%d: %s' % (t.count(o), o[:50]))
        t = t.replace(o, n)
    if a.check: print('ok'); return
    if os.path.abspath(a.o).startswith('/home/user/name-town'): sys.exit('refuse')
    open(a.o, 'w', encoding='utf-8').write(t); print('ok')
main()
