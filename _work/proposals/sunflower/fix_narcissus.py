#!/usr/bin/env python3
"""水仙 (later_list 308): the narcissus of the winter field drawn a little more carefully (after the user's photo); where and how it is planted is unchanged.
v1: each flower a white six-pointed star of slightly pointed petals, a little larger, round a yellow cup with an orange frilled rim, still facing sideways and nodding;
    four broad blue-green strap leaves a clump instead of six narrow ones
usage: fix_narcissus.py --check | --variant 1 [--src IN] -o OUT   (never writes the main file)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gardencore as G
R = [("three clump templates; six leaves and two scapes each, every scape topped by three nodding flowers (a six-pointed white star round a yellow cup) */",
      "three clump templates; four broad strap leaves and two scapes each, every scape topped by three nodding flowers (a white star of six pointed petals round a yellow cup with an orange frilled rim) */"),
     ("for(let i=0;i<6;i++){const a=i/6*Math.PI*2+r()*.5;add(strap(.11+r()*.05,.013,.25,.12+r()*.2,a),LF,DS)}",
      "for(let i=0;i<4;i++){const a=i/4*Math.PI*2+r()*.6;add(strap(.11+r()*.05,.017,.3,.12+r()*.2,a),LF,DS)}"),
     ("const st=new THREE.CircleGeometry(.017,12);{const p=st.attributes.position;for(let k=1;k<p.count;k++){const ang=Math.atan2(p.getY(k),p.getX(k)),rr=.55+.45*Math.pow(Math.abs(Math.cos(ang*3)),.7);",
      "const st=new THREE.CircleGeometry(.021,18);{const p=st.attributes.position;for(let k=1;k<p.count;k++){const ang=Math.atan2(p.getY(k),p.getX(k)),rr=.5+.5*Math.pow(Math.abs(Math.cos(ang*3)),1.6);"),
     ("add(new THREE.CylinderGeometry(.0068,.0045,.009,7,1,true).translate(0,.0085,0).applyMatrix4(o.matrix),'#f2b42c',{side:THREE.DoubleSide,flatShading:false,roughness:.6})}}}));",
      "add(new THREE.CylinderGeometry(.0072,.0045,.009,8,1,true).translate(0,.0085,0).applyMatrix4(o.matrix),'#f6c83a',{side:THREE.DoubleSide,flatShading:false,roughness:.6});"
      "add(new THREE.CylinderGeometry(.0084,.0074,.0025,8,1,true).translate(0,.0135,0).applyMatrix4(o.matrix),'#ec8a2a',{side:THREE.DoubleSide,flatShading:false,roughness:.6})}}}));")]
def apply(t, v):
    for a, b in R:
        t = G.rep(t, a, b)
    return t
if __name__ == '__main__':
    G.main(__doc__, apply, [1])
