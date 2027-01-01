#!/usr/bin/env python3
"""[edgelamp] The open-air stage's right-hand lamp stood at (.96,.97): its middle on the ground slab's side edge
(the slab is 1.92 square, edge .96) and 1 cm past its front edge, so the flared foot (radius .032, from the ground
up) stood across the slab's corner: the slab's two side faces cut into it, most of it stood off the slab on the
grass ring, and its front point reached 1.002, 2 mm past the plot's own edge (1.0). Now it stands at (.925,.925),
the whole foot on the slab with 3 mm to spare, as the shopping arcade's lamps do ([arcadelamp]). The corner is
free there: the food stall's roof ends at x .87 / z .77, the crowd stays inside x .75 / z .70.
Checked and left alone (foot's outer reach against the slab's edge): stage left lamp .932/.96; fountain square
.882/.96; zoo .932/1.46; station .932/.96; new town .912/.96; lookout .882/.93; park .77/.97; library .28/.97;
hospital post -.93 against its side wall's inner face -.95; city hall left lamp -.948/1.0. The city hall's lamp at
.983 is meant to stand outside the car park's kerb ([walkmat]): 1 mm clear of the kerb (.964), its foot's one
point at 1.001, on a slab that is level with the ground round it, so nothing of it shows; the strip there (.036)
is exactly the foot's width, so it cannot be moved in.
Not changed here: the arcade's gate posts (radius .03 at z .95) overhang the slab's edge by 2 cm; see the report.
Usage: fix_edgelamp.py --src IN (--check | -o OUT)"""
import argparse, os, sys
A = "lamp(-.9,.9);lamp(.96,.97)}"
B = "lamp(-.9,.9);lamp(.925,.925)/* [edgelamp] the foot (r .032) wholly on the ground slab (.96), not across its corner */}"
def main():
    p = argparse.ArgumentParser(); p.add_argument('--src', required=True)
    p.add_argument('--check', action='store_true'); p.add_argument('-o')
    a = p.parse_args(); t = open(a.src, encoding='utf-8').read()
    if t.count(A) != 1: sys.exit('anchor x%d' % t.count(A))
    if a.check: print('ok'); return
    if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'): sys.exit('give -o outside the main folder')
    open(a.o, 'w', encoding='utf-8').write(t.replace(A, B)); print('ok')
main()
