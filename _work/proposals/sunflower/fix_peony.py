#!/usr/bin/env python3
"""ボタン (later_list 300): a name's 牡丹・牡 brings tree peonies as they are really grown, not a flower field.
v1: 牡丹園 - a temple-style peony garden on the field's plots: separate bushes on soil rings with paths between, each under a small parasol in spring (after 長谷寺, 須賀川)
v2: 庭先の牡丹 - three bushes along the side of a house
In winter every bush sits under a straw hood (わら囲い) with a winter bloom in front.
--kan: a name that also names winter (冬, 雪 ...) keeps its peonies as 寒牡丹 under straw, instead of the winter flower (off by default)
usage: fix_peony.py --check | --variant 1|2 [--kan] [--src IN] -o OUT   (never writes the main file)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gardencore as G
GARDEN = ("[-.27,0,.27].forEach(u=>[-.27,0,.27].forEach(v=>{const x=x0+u,z=z0+v;if(!gdnFree(x,z,.09))return;/* each bush on its own ring of soil, 6 mm proud */"
          "put(new THREE.CylinderGeometry(.07,.072,.012,12).translate(x,ty+.0,z),'#8a6a4a');K.bush(x,ty+.006,z,P[Math.floor(q()*4)],q,1,.3)}))")
V = {1: dict(at='area', n=1, area=2, lb='牡丹園', draw=GARDEN),
     2: dict(at='side', n=2, lb='庭先の牡丹', draw="gdnRow(s,x0,z0,.11,3,.5,.07).forEach(([x,z])=>K.bush(x,ty,z,P[Math.floor(q()*4)],q,0,Math.atan2(-s.a,-s.b)))")}
def apply(t, v, kan=False):
    t = G.kind(t, 'peony', 'peony.js', V[v])
    if kan:
        t = G.rep(t, "FSEA2={rose:'秋'}", "FSEA2={rose:'秋',peony:'冬'}")
    return t
if __name__ == '__main__':
    G.main(__doc__, apply, [1, 2], {'kan': 'a winter name keeps its peonies as 寒牡丹'})
