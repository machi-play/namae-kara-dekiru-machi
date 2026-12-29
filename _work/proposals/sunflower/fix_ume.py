#!/usr/bin/env python3
"""ウメ (later_list 305): a name's 梅・うめ brings ume trees, not a flower field.
v1: 梅林 - a small grove on the field's plots: two trees a plot in rows on the lawn, white and red mixed (after 偕楽園, 熱海梅園)
v2: 庭の梅 - a single tree on each of two open lawns
In bloom on bare branches in winter and early spring (in the snow the flowers keep their colour); leaves and green fruit in summer, yellowing leaves in autumn.
usage: fix_ume.py --check | --variant 1|2 [--src IN] -o OUT   (never writes the main file)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gardencore as G
V = {1: dict(at='area', n=1, area=4, lb='梅林', draw="[[-.22,-.2],[.22,.2]].forEach(([u,v],k)=>{if(gdnFree(x0+u,z0+v,.2))K.tree(x0+u,ty,z0+v,P[Math.floor(q()*4)],q)})"),
     2: dict(at='open', n=2, lb='庭の梅', draw="if(gdnFree(x0,z0,.22))K.tree(x0,ty,z0,P[Math.floor(q()*4)],q)")}
def apply(t, v):
    return G.kind(t, 'ume', 'ume.js', V[v])
if __name__ == '__main__':
    G.main(__doc__, apply, [1, 2])
