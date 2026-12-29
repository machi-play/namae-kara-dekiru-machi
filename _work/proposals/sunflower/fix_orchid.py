#!/usr/bin/env python3
"""ラン (later_list 303): a name's 蘭 (not 鈴蘭, which stays スズラン) brings the orchid Japanese gardens grow outdoors, 紫蘭, not a flower field.
v1: 紫蘭の花壇 - clumps of シラン along the side of two houses, magenta sprays in spring, leaves in summer and autumn, nothing in winter
usage: fix_orchid.py --check | --variant 1 [--src IN] -o OUT   (never writes the main file)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gardencore as G
V = {1: dict(at='side', n=2, lb='紫蘭の花壇', draw="gdnRow(s,x0,z0,.07,7,.6,.03).forEach(([x,z])=>K.clump(x,ty,z,q))")}
def apply(t, v):
    return G.kind(t, 'orchid', 'orchid.js', V[v])
if __name__ == '__main__':
    G.main(__doc__, apply, [1])
