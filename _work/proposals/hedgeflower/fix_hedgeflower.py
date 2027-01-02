#!/usr/bin/env python3
"""hedgeflower: on the ROUND flowering hedges (style 'round', e.g. the observation tower's plaza beds) the flowers were placed as if the hedge
were a box (on a flat top at h, or on flat sides at ±d/2), so on the rounded bushes some floated in the air and some sank inside
(user: 「花が浮いていたり、めりこんでいたり」). Now each flower sits on one bush's rounded surface (the ellipsoid it is made of), facing out
along the surface, never inside a neighbouring bush and never underneath.
On the BLOCK flowering hedges (the tower's side beds) the flowers were spread along the row's whole length as if it were one long box, at the nominal
height h, on sides at ±d/2: so some hung in the gaps between two boxes, off their rounded edges, or (on a side, low and at a row's end) out over the soil
(user: 「四角ではみ出している」). Now each flower lies inside the flat part of one box's top, one of its long sides or one of the row's end faces,
facing out of that face, clear of the other flowers.
Usage: fix_hedgeflower.py --src IN -o OUT  |  fix_hedgeflower.py --check --src IN"""
import argparse, sys, os
MAIN = os.path.realpath('/home/user/name-town/index.html')
E = [
 # remember each round bush's ellipsoid
 ("if(style==='round'){const n=Math.max(1,Math.round(len/(h*1.2)));for(let q=0;q<n;q++){const rr=Math.min(h*.62,d*.62)*(.9+r()*.2),g=new THREE.IcosahedronGeometry(1,2).scale(len/n*.62,rr*1.05,d*.58).translate(-len/2+(q+.5)*len/n,rr*.95,0);",
  "const ELL=[];if(style==='round'){const n=Math.max(1,Math.round(len/(h*1.2)));for(let q=0;q<n;q++){const rr=Math.min(h*.62,d*.62)*(.9+r()*.2),g=new THREE.IcosahedronGeometry(1,2).scale(len/n*.62,rr*1.05,d*.58).translate(-len/2+(q+.5)*len/n,rr*.95,0);ELL.push([-len/2+(q+.5)*len/n,rr*.95,len/n*.62,rr*1.05,d*.58]);"),
 # flowers on the round bushes' surfaces
 ("for(let q=0;q<nf;q++){const side=r()<.5?-1:1,x=(r()-.5)*(len-.03)",
  "if(ELL.length){/* [hedgeflower] round bushes: each flower on one bush's surface, facing out, clear of its neighbours and of the ground */const inE=(p,k)=>ELL.some((e,j)=>j!==k&&((p.x-e[0])/(e[2]+.02))**2+((p.y-e[1])/(e[3]+.02))**2+(p.z/(e[4]+.02))**2<1),PTS=[];let made=0;/* .02: a flower's petals reach .015 from its centre, so none touches the next bush */\n"
  "        for(let t=0;t<nf*8&&made<nf;t++){const k=Math.floor(r()*ELL.length),[cx,cy,ax,ay,az]=ELL[k],s0=-.15+r()*1.1,el=Math.asin(Math.min(1,s0)),az0=r()*6.283,u=new THREE.Vector3(Math.cos(el)*Math.cos(az0),Math.sin(el),Math.cos(el)*Math.sin(az0));\n"
  "          const p=new THREE.Vector3(cx+ax*u.x,cy+ay*u.y,az*u.z);if(p.y<h*.25||inE(p,k)||PTS.some(o=>o.distanceTo(p)<.036))continue;PTS.push(p);/* .036: two flowers (.015 each) never overlap */const nn=new THREE.Vector3(u.x/ax,u.y/ay,u.z/az).normalize();p.addScaledVector(nn,.0035)/* past the bumps of the surface (they reach .003) */;\n"
  "          const t1=new THREE.Vector3(0,1,0).cross(nn);if(t1.lengthSq()<1e-6)t1.set(1,0,0);t1.normalize();const t2=nn.clone().cross(t1),c=FC[made%4];made++;\n"
  "          for(let k2=0;k2<5;k2++){const a=k2/5*6.283,o=t1.clone().multiplyScalar(Math.cos(a)*.009).addScaledVector(t2,Math.sin(a)*.009);paint(pet.clone().scale(.0062,.0062,.0062).translate(p.x+o.x,p.y+o.y,p.z+o.z),c,1e-6)}\n"
  "          paint(pet.clone().scale(.0045,.0045,.0045).translate(p.x+nn.x*.002,p.y+nn.y*.002,p.z+nn.z*.002),'#ffd43b',1e-6)}}\n"
  "        else for(let q=0;q<nf;q++){const side=r()<.5?-1:1,x=(r()-.5)*(len-.03)"),
 # remember each box of a block hedge (its centre, width, height and corner radius)
 ("g.translate(-len/2+(q+.5)*sl,0,0);paint(",
  "g.translate(-len/2+(q+.5)*sl,0,0);BOX.push([-len/2+(q+.5)*sl,w,hh,R]);paint("),
 ("const ELL=[];", "const ELL=[],BOX=[];"),
 # flowers on the boxes' flat faces (replaces the old loop, which spread them over the row's whole length)
 ("else for(let q=0;q<nf;q++){const side=r()<.5?-1:1,x=(r()-.5)*(len-.03),onTop=r()<.45,y=onTop?h+.002:h*(.3+r()*.6),z=onTop?(r()-.5)*(d-.03):side*(d/2+.004),c=FC[q%4];\n"
  "          for(let k=0;k<5;k++){const a=k/5*6.283,dx=Math.cos(a)*.009,dy=onTop?0:Math.sin(a)*.009,dz=onTop?Math.sin(a)*.009:0;const g=pet.clone().scale(.0062,.0062,.0062).translate(x+dx,y+dy,z+dz);paint(g,c,1e-6)}\n"
  "          const ce=pet.clone().scale(.0045,.0045,.0045).translate(x,y+(onTop?.002:0),z+(onTop?0:side*.002));paint(ce,'#ffd43b',1e-6)}}",
  "else{/* [hedgeflower] block hedges: each flower inside the flat part of one box's top, a long side or one of the row's two end faces, facing out of it, clear of the other flowers */\n"
  "          const V=(x,y,z)=>new THREE.Vector3(x,y,z),F=[],PTS=[];let made=0;/* F: faces as [centre, outward normal, half-extent along one axis, along the other] */\n"
  "          BOX.forEach(([cx,w,hh,R],q)=>{const ex=Math.max(0,w/2-R-.012),ey=Math.max(0,hh/2-R-.012),ez=Math.max(0,d/2-R-.012);/* .012: a flower's petals reach .015 from its centre, so at most 3 mm onto a box's rounded edge (where it has dropped < .3 mm), never over it */\n"
  "            F.push([V(cx,hh,0),V(0,1,0),V(ex,0,0),V(0,0,ez)]);[-1,1].forEach(s=>{F.push([V(cx,hh/2,s*d/2),V(0,0,s),V(ex,0,0),V(0,ey,0)]);if(q===(s<0?0:BOX.length-1))F.push([V(cx+s*w/2,hh/2,0),V(s,0,0),V(0,0,ez),V(0,ey,0)])})});\n"
  "          for(let t=0;t<nf*8&&made<nf;t++){const [o,nn,u,v]=F[Math.floor(r()*F.length)],p=o.clone().addScaledVector(u,r()*2-1).addScaledVector(v,r()*2-1);\n"
  "            if(PTS.some(o2=>o2.distanceTo(p)<.036))continue;PTS.push(p);/* .036: two flowers (.015 each) never overlap */p.addScaledVector(nn,.003)/* past the bumps of the face (they reach .001) */;\n"
  "            const t1=new THREE.Vector3(0,1,0).cross(nn);if(t1.lengthSq()<1e-6)t1.set(1,0,0);t1.normalize();const t2=nn.clone().cross(t1),c=FC[made%4];made++;\n"
  "            for(let k2=0;k2<5;k2++){const a=k2/5*6.283,o2=t1.clone().multiplyScalar(Math.cos(a)*.009).addScaledVector(t2,Math.sin(a)*.009);paint(pet.clone().scale(.0062,.0062,.0062).translate(p.x+o2.x,p.y+o2.y,p.z+o2.z),c,1e-6)}\n"
  "            paint(pet.clone().scale(.0045,.0045,.0045).translate(p.x+nn.x*.002,p.y+nn.y*.002,p.z+nn.z*.002),'#ffd43b',1e-6)}}}"),
]
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true'); a = ap.parse_args()
s = open(a.src).read()
for A, B in E:
    n = s.count(A)
    if n != 1: sys.exit(f'anchor x{n}: {A[:60]}')
    s = s.replace(A, B)
if a.check: print('check ok'); sys.exit(0)
if not a.o: sys.exit('need -o')
if os.path.realpath(a.o) == MAIN: sys.exit('refusing to write main')
open(a.o, 'w').write(s); print('wrote', a.o)
