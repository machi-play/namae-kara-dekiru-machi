#!/usr/bin/env python3
"""フヨウ (later_list 302): a name's 芙蓉 brings cotton-rose shrubs as they really grow in Japan, not a flower field: a loose deciduous shrub about as tall as a person,
big soft leaves with three to five pointed lobes, big open pale pink or white five-petalled flowers with a column in the middle from late summer into autumn, bare in winter.
v1: 民家の垣根の芙蓉 - one or two pale pink shrubs by the side wall of each of three houses, as in the gardens and along the fences of ordinary houses
v2: 酔芙蓉の里 - a row of three along a street, the flowers white in the morning, pink by afternoon and deep pink at dusk and night (酔芙蓉), as on the streets of 越中八尾
v3: 寺の境内の白芙蓉 - large white-flowered shrubs, one in the middle of each of about four open lawns, as in a temple precinct, a few flowers flushed pink
(these replace the earlier 庭先の芙蓉 and 道ばたの芙蓉, whose shrubs were round balls with pink discs; previous script: fix_fuyo.py.bak_before_redo)
the flowers open at the branch tips on the outside and top of each shrub, in front of the leaves, not set into the leaf masses (before: fix_fuyo.py.bak_before_outside, js/fuyo.js.bak_before_outside)
usage: fix_fuyo.py --check | --variant 1|2|3 [--src IN] -o OUT   (never writes the main file)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gardencore as G
V = {1: dict(at='side', n=3, lb='民家の垣根の芙蓉',
             draw="const P=gdnRow(s,x0,z0,.17,1+(q()<.5),.36,.12);P.forEach(([x,z])=>K.bush(x,ty,z,q,k=>['#f5b9cb','#f9cfdb','#f0a9bf'][k%3],1,{nb:P.filter(p=>p[0]!==x||p[1]!==z),wall:[s.a,s.b]}))"),
     2: dict(at='road', n=3, lb='酔芙蓉の里',
             draw="const c={朝:'#fbf6f1',昼:'#f8d9e1',夕方:'#f0a3ba',夜:'#de7d9b'}[T.time]||'#f8d9e1';const P=gdnRow(s,x0,z0,.17,3,.56,.12);P.forEach(([x,z])=>K.bush(x,ty,z,q,k=>k%4===3?mix(c,'#ffffff',.3):c,.92,{nb:P.filter(p=>p[0]!==x||p[1]!==z)}))"),
     3: dict(at='open', n=4, lb='寺の境内の白芙蓉',
             draw="const p=[[0,0],[.15,0],[-.15,0],[0,.15],[0,-.15]].find(([u,v])=>gdnFree(x0+u,z0+v,.15));if(p)K.bush(x0+p[0],ty,z0+p[1],q,k=>k%5===2?'#f9dfe6':'#fbf8f3',1.15)")}
def apply(t, v):
    return G.kind(t, 'fuyo', 'fuyo.js', V[v])
if __name__ == '__main__':
    G.main(__doc__, apply, [1, 2, 3])
