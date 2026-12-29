#!/usr/bin/env python3
"""ひまわり (later_list 298, 306): a name's 向日葵・陽葵・ひまわり・葵・あおい brings a few tall sunflowers, not a flower field.
v1: a row of six along the side of a house (庭先のひまわり, like the row along a garden fence)
v2: a round bed of five on open lawn (公園や学校の花壇のひまわり)
v3: one or two beside each of four houses (家々の庭先に一、二本)
All variants: 葵 and あおい give the sunflower too (the hollyhock, 'aoi', is removed with its tables).
--sf: also the 季 summer flower (季 + 夏) grows as these sunflowers instead of the sunflower field (off by default).
usage: fix_sunflower.py --check | --variant 1|2|3 [--sf] [--src IN] -o OUT   (never writes the main file)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gardencore as G
rep = G.rep
V = {1: dict(at='side', n=2, lb='庭先のひまわり', draw="gdnRow(s,x0,z0,.1,6,.62,.05).forEach(([x,z])=>K.plant(x,ty,z,.27+.05*q(),fa+.3*(q()-.5),q))"),
     2: dict(at='open', n=1, lb='ひまわりの花壇', draw="if(!gdnFree(x0,z0,.19))return;/* the bed: dark soil 9 mm proud of the lawn */put(new THREE.CylinderGeometry(.17,.175,.014,18).translate(x0,ty+.002,z0),'#6b4a33');"
             "[[0,0,.33],[.09,-.03,.29],[-.08,.05,.27],[.02,.1,.24],[-.03,-.1,.25]].forEach(([u,v,h])=>K.plant(x0+u,ty+.009,z0+v,h,fa+.3*(q()-.5),q))"),
     3: dict(at='side', n=4, lb='庭先のひまわり', draw="gdnRow(s,x0,z0,.1,1+(q()<.5),.2,.05).forEach(([x,z])=>K.plant(x,ty,z,.27+.05*q(),fa+.3*(q()-.5),q))")}

def apply(t, v, sf=False):
    t = G.kind(t, 'sun', 'sun.js', V[v], sf)
    # 葵・あおい are sunflowers now; the hollyhock goes with its tables
    t = rep(t, "['葵','aoi'],['あおい','aoi']", "['葵','sun'],['あおい','sun']")
    t = rep(t, "夏:['hydr','sun','aoi']", "夏:['hydr','sun']")
    t = rep(t, ",aoi:'タチアオイ'", "")
    t = rep(t, ",aoi:['#ff7fb0','#e5527a','#ffffff','#c04080']", "")
    t = rep(t, "hydr:'夏',aoi:'夏',", "hydr:'夏',")
    t = rep(t, "(longest match first, so 陽葵 is a sunflower and 葵 a hollyhock)", "(longest match first, so 紫陽花 is a hydrangea; 葵 alone is a sunflower too)")
    return t

if __name__ == '__main__':
    G.main(__doc__, apply, [1, 2, 3], {'sf': 'the 季 summer flower grows as these sunflowers too'})
