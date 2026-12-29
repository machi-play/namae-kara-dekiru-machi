#!/usr/bin/env python3
"""ツバキ (later_list 301): a name's 椿・つばき brings ヤブツバキ as they really grow in Japan, not a flower field: a dark glossy evergreen with leathery oval leaves,
red cup-shaped flowers with a yellow stamen tube from winter into early spring, and the whole flowers dropped on the ground under it (落椿); the flowers stay red in the snow.
v1: 寺の境内のヤブツバキ - a small tree about twice a person's height on open lawn, as in a temple precinct: a short grey trunk, an egg-shaped dark crown, fallen flowers under it
v2: 椿の生垣 - one long clipped rounded hedge about chest high along the side of two houses, as the camellia windbreak hedges of 伊豆大島, fallen flowers along its foot
v3: 落ち椿の苔庭 - a round moss bed on open lawn with two camellias, flat stepping stones, and fallen flowers on the moss, as at the camellia temples of 京都
(these replace the earlier 椿の木 and 椿の生け垣, which read as a round bush with pink dots and a row of balls; previous script: fix_camellia.py.bak_before_redo)
--sf: the 季 winter flower is these camellias too (today 季 in winter rests: a daffodil field) (off by default)
usage: fix_camellia.py --check | --variant 1|2|3 [--sf] [--src IN] -o OUT   (never writes the main file)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gardencore as G
V = {1: dict(at='open', n=2, lb='寺の境内のヤブツバキ', draw="const p=[[0,0],[.15,0],[-.15,0],[0,.15],[0,-.15]].find(([u,v])=>gdnFree(x0+u,z0+v,.2));if(p)K.tree(x0+p[0]+.04*(q()-.5),ty,z0+p[1]+.04*(q()-.5),col,q)"),
     2: dict(at='side', n=2, lb='椿の生垣', draw="K.hedge(s,x0,ty,z0,q,col)"),
     3: dict(at='open', n=1, lb='落ち椿の苔庭', draw="K.moss(x0,ty,z0,q,col)")}
def apply(t, v, sf=False):
    return G.kind(t, 'tsubaki', 'tsubaki.js', V[v], sf)
if __name__ == '__main__':
    G.main(__doc__, apply, [1, 2, 3], {'sf': 'the 季 winter flower is these camellias too'})
