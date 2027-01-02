#!/usr/bin/env python3
"""Swallow: close the 1 cm gap at the wing's elbow (the inner wing ended at z=.14, the outer began at .15),
and draw the forked tail as one piece (it was a centre wedge and two separate streamers with gaps between).
The ムクドリ's elbow had the opposite fault: the outer wing was hinged at z=.085 while the inner wing ran on to .09, so the two overlapped
in a 5 mm strip that crossed through each other as the wing beat; the hinge now sits on the inner wing's edge (.09).
The gull's wing already meets at its elbow (.19 both sides) and its tail starts inside the body: unchanged."""
import argparse,os,sys
MAIN=os.path.realpath('/home/user/name-town/index.html')
EDITS=[
 ("const el=new THREE.Group();el.position.z=.15;el.add(new THREE.Mesh(swOut,navy))",
  "const el=new THREE.Group();el.position.z=.14;el.add(new THREE.Mesh(swOut,navy))"),
 ("t:[.025,0,0, -.05,0,.055, -.065,0,.1],e:.085,","t:[.025,0,0, -.05,0,.055, -.065,0,.1],e:.09,"),
 ("swTail=swal?tri([-.07,0,.018, -.07,0,-.018, -.15,0,0, -.09,0,.012, -.21,0,.05, -.15,0,.015, -.09,0,-.012, -.15,0,-.015, -.21,0,-.05])",
  "swTail=swal?tri([-.07,0,0, -.07,0,.02, -.21,0,.05, -.07,0,0, -.21,0,.05, -.14,0,.012, -.07,0,0, -.14,0,.012, -.12,0,0, -.07,0,0, -.12,0,0, -.14,0,-.012, -.07,0,0, -.14,0,-.012, -.21,0,-.05, -.07,0,0, -.21,0,-.05, -.07,0,-.02])"),
]
ap=argparse.ArgumentParser();ap.add_argument('--src',default=MAIN);ap.add_argument('-o');ap.add_argument('--check',action='store_true');a=ap.parse_args()
s=open(a.src,encoding='utf-8').read()
for o,n in EDITS:
  c=s.count(o)
  if c!=1:sys.exit(f'anchor count {c}: {o[:60]}')
  s=s.replace(o,n)
if a.check:print('check ok');sys.exit()
if not a.o:sys.exit('need -o')
if os.path.realpath(a.o)==MAIN:sys.exit('refusing to write main')
open(a.o,'w',encoding='utf-8').write(s);print('wrote',a.o)
