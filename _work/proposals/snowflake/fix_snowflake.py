#!/usr/bin/env python3
"""snowflake: falling snow seen as white squares when a flake passes near the camera (later_list 352).
Cause: the falling snow is a THREE.Points cloud with a plain PointsMaterial (no texture), so every flake is drawn as a square,
and its size grows as it nears the camera (size attenuation), so a flake close to the lens becomes a large white square.
  --variant 1  round soft flakes: each flake is a round dot, white in the middle and fading to its rim (a small radial-gradient texture).
  --variant 2  as 1, and a flake never grows past a small size on the screen however close it passes, so nothing large crosses the view.
usage: fix_snowflake.py --variant 1|2 --src IN -o OUT  |  fix_snowflake.py --check --src IN"""
import argparse,os,sys
MAIN=os.path.realpath('/home/user/name-town')
OLD="const pts=new THREE.Points(g,new THREE.PointsMaterial({color:'#ffffff',size:.07,transparent:true,opacity:.9,depthWrite:false}));world.add(pts);"
TEX="const fc=document.createElement('canvas');fc.width=fc.height=32;{const x=fc.getContext('2d'),gr=x.createRadialGradient(16,16,0,16,16,16);gr.addColorStop(0,'rgba(255,255,255,1)');gr.addColorStop(.45,'rgba(255,255,255,.85)');gr.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=gr;x.fillRect(0,0,32,32)}const ft=new THREE.CanvasTexture(fc);"
MAT="const sm=new THREE.PointsMaterial({color:'#ffffff',size:.07,map:ft,transparent:true,opacity:.9,depthWrite:false});"
CAP="sm.onBeforeCompile=sh=>{sh.vertexShader=sh.vertexShader.replace('#include <logdepthbuf_vertex>','#include <logdepthbuf_vertex>\\n\\tgl_PointSize=min(gl_PointSize,9.);')};"
NEW={1:"/* [snowflake] round soft flakes, not squares */"+TEX+MAT+"const pts=new THREE.Points(g,sm);world.add(pts);",
     2:"/* [snowflake] round soft flakes, not squares, and never large on the screen when one passes near the camera */"+TEX+MAT+CAP+"const pts=new THREE.Points(g,sm);world.add(pts);"}
ap=argparse.ArgumentParser();ap.add_argument('--variant',type=int,default=1,choices=[1,2]);ap.add_argument('--src',required=True);ap.add_argument('-o');ap.add_argument('--check',action='store_true');a=ap.parse_args()
s=open(a.src,encoding='utf-8').read()
if s.count(OLD)!=1:sys.exit('anchor x%d'%s.count(OLD))
if a.check:print('check ok');sys.exit()
if not a.o:sys.exit('need -o')
if os.path.realpath(a.o).startswith(MAIN+os.sep):sys.exit('refusing to write under '+MAIN)
open(a.o,'w',encoding='utf-8').write(s.replace(OLD,NEW[a.variant]));print('wrote',a.o)
