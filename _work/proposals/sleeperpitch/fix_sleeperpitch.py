#!/usr/bin/env python3
"""[sleeperpitch] 枕木の間隔がつなぎめでずれる (12/29, the user's picture of the track where two plots meet).
track() laid 13 sleepers in each plot, 7.5 cm apart, starting 3.75 cm in: that left 10 cm between the last sleeper of one plot and the first of the next
(and another odd gap at each end of the station's plot, whose track is 1.92 long). Now the sleepers stand on one grid along the whole line, 13 to a plot
(7.7 cm apart), whatever stretch a call lays: the gap at a join is the same as everywhere else, on the land, at the station and (with fix_railbridge.py) on the bridge.
usage: fix_sleeperpitch.py (--check | -o OUT) --src IN   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
OLD = "for(let q=0;q<Math.round(L/.075);q++){const xq=x0+.0375+q*.075;"
NEW = "/* [sleeperpitch] the sleepers stand on one grid along the line, 13 to a plot, so the gap is the same across every join */for(let q=Math.ceil((x0-.02)*13-.5);(q+.5)/13<=x1+.02;q++){const xq=(q+.5)/13;"
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
if t.count(OLD) != 1:
    sys.exit('anchor x%d' % t.count(OLD))
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t.replace(OLD, NEW))
