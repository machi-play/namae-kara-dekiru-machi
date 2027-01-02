#!/usr/bin/env python3
"""TEST ONLY (never for the app): marks the eight flicker spots the whole-town flicker check found (build aq, 12/30) with a red ball on a thin red stalk
over each, in the towns they were found in, so they can be looked at. The spots' places are the checker's (world-local coordinates).
usage: test_marks.py (--check | -o OUT) --src IN"""
import argparse, json, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
P = {'軌塔遊': [[-5.25, .31, 1.515], [-5.75, .31, 1.515]], '健士': [[-4.46, 1.089, 2.7855], [-4.46, .925, 2.7855], [-4.46, .76, 2.7855]], '夕大川': [[-1.04, 1.089, -1.2855], [-1.04, .925, -1.2855], [-1.04, .76, -1.2855]],
     '森花衣': [[-.5532, .36, -3.451]], '光姫神': [[-2.2593, .6352, 2.6136]], '新愛市': [[-5.5007, .424, 2.0894]], '央': [[2.82, .3024, -.569]], '小虎池': [[.595, .8253, -2.6546]], '虎丘': [[5.71, .5571, -.5513]]}
A = "function kindAt(cx,cy){"
if t.count(A) != 1:
    sys.exit('anchor x%d' % t.count(A))
J = ("/* TEST ONLY: red marks over the flicker spots */setInterval(()=>{const nm=decodeURIComponent(location.hash.slice(1)).split('|')[0],P=" + json.dumps(P, ensure_ascii=False) + "[nm];if(!P||!TT||world.children.length<50||world.getObjectByName('__mk'))return;"
     "const g=new THREE.Group(),m=new THREE.MeshBasicMaterial({color:'#ff1a1a'});g.name='__mk';P.forEach(([x,y,z])=>{const b=new THREE.Mesh(new THREE.SphereGeometry(.07,16,10),m);b.position.set(x,y+.55,z);const s=new THREE.Mesh(new THREE.CylinderGeometry(.005,.005,.46,6),m);s.position.set(x,y+.26,z);b.raycast=s.raycast=()=>{};g.add(b,s)});world.add(g)},1500);\n    ")
t = t.replace(A, J + A)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
