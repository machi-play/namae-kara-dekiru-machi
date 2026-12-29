#!/usr/bin/env python3
"""stagespot: at night the open-air stage's five sweeping spot beams stand out too much (user: 「野外ステージ、夜だとスポットライトが目立ちすぎる」).
 --variant 1  うすく: the beams at night as faint as by day (night .22 -> .1)
 --variant 2  先で消える: night .16, each beam fades out from the lamp to its tip, like a beam in light haze at a concert
 --variant 3  うすく＋先で消える: night .1 and the same fade
Usage: fix_stagespot.py --variant N --src IN -o OUT  |  --check --variant N --src IN"""
import argparse, sys, os
MAIN = os.path.realpath('/home/user/name-town/index.html')
A = "const bm=new THREE.Mesh(new THREE.ConeGeometry(.13,.8,16,1,true).translate(0,-.4,0),new THREE.MeshBasicMaterial({color:H[q],transparent:true,opacity:night?.22:.1,depthWrite:false,blending:THREE.AdditiveBlending,side:THREE.DoubleSide}));"
FADE = "const cg=new THREE.ConeGeometry(.13,.8,16,4,true).translate(0,-.4,0),cp=cg.attributes.position,cf=new Float32Array(cp.count*3);for(let i=0;i<cp.count;i++){const f=Math.pow(1-Math.min(1,-cp.getY(i)/.8),1.4);cf[i*3]=cf[i*3+1]=cf[i*3+2]=f}cg.setAttribute('color',new THREE.BufferAttribute(cf,3));/* [stagespot] bright at the lamp, fading out toward the tip */"
V = {1: "const bm=new THREE.Mesh(new THREE.ConeGeometry(.13,.8,16,1,true).translate(0,-.4,0),new THREE.MeshBasicMaterial({color:H[q],transparent:true,opacity:.1/* [stagespot] as faint at night as by day */,depthWrite:false,blending:THREE.AdditiveBlending,side:THREE.DoubleSide}));",
     2: FADE + "const bm=new THREE.Mesh(cg,new THREE.MeshBasicMaterial({color:H[q],vertexColors:true,transparent:true,opacity:night?.16:.1,depthWrite:false,blending:THREE.AdditiveBlending,side:THREE.DoubleSide}));",
     3: FADE + "const bm=new THREE.Mesh(cg,new THREE.MeshBasicMaterial({color:H[q],vertexColors:true,transparent:true,opacity:.1,depthWrite:false,blending:THREE.AdditiveBlending,side:THREE.DoubleSide}));"}
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true'); ap.add_argument('--variant', type=int, required=True, choices=[1,2,3]); a = ap.parse_args()
s = open(a.src).read(); n = s.count(A)
if n != 1: sys.exit(f'anchor x{n}')
if a.check: print('check ok'); sys.exit(0)
if not a.o: sys.exit('need -o')
if os.path.realpath(a.o) == MAIN: sys.exit('refusing to write main')
open(a.o, 'w').write(s.replace(A, V[a.variant])); print('wrote', a.o)
