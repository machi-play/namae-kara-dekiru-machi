#!/usr/bin/env python3
"""[wheeltap] 観覧車をタップした時の反応 (was: the cabins sway one after another). Two other proposals:
  --variant 1  the light inside each cabin comes on, one cabin after another round the wheel from the lowest, and fades (a warm glow in its glass; larger at night)
  --variant 2  the wheel makes one extra turn in 4.5 s, easing in and out, and goes on at its own pace (a whole turn, so it ends exactly where it would have been; the cabins stay upright)
usage: fix_wheeltap.py (--check | -o OUT) --src IN --variant N   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true'); ap.add_argument('--variant', type=int, required=True, choices=[1, 2])
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
OLD = ("    /* 観覧車: the cabins sway gently one after another round the wheel, and settle */\n"
       "    function rxWheel(wh){const G=wh.userData.gond||[];rxCh(wh,3.8,G.map((g,i)=>{const d=i*.1;return [g,'rotation','z',a=>.2*Math.sin((a-d)*5.2)*rxBump(a,d,d+.35,d+1.6,d+2.6),24]}))}")
NEW = {1: ("    /* 観覧車 ([wheeltap] 1): the light inside each cabin comes on, one cabin after another round the wheel from the lowest, and fades; a warm glow in the cabin's glass, larger at night */\n"
           "    function rxWheel(wh){const G=wh.userData.gond||[],n=G.length,s=.3+.3*(LDIM.value-.6),i0=Math.round((-Math.PI/2-wh.rotation.z)/(Math.PI*2)*n);\n"
           "      for(let k=0;k<n;k++){const d=k*.16;rxGlow(G[((i0+k)%n+n)%n],new THREE.Vector3(0,-.1,0),'#ffe9b0',s,q=>rxBump(q,d,d+.15,d+.7,d+1.5),n*.16+1.6)}}"),
       2: ("    /* 観覧車 ([wheeltap] 2): the wheel makes one extra turn, easing in and out, and goes on at its own pace; the cabins stay upright */\n"
           "    function rxWheel(wh){const G=wh.userData.gond||[],D=4.5,set=o=>{rx(wh,'rotation','z',o);G.forEach(g=>rx(g,'rotation','z',-o))};\n"
           "      rxGo(wh,()=>({t0:0,f(dt,n){const q=(n-this.t0)/1000,u=Math.min(1,q/D);set(q<D?Math.PI*2*(u*u*u*(u*(u*6-15)+10)):0);return q<D},end(){set(0)}}),(e,n)=>{if(!e.t0||n-e.t0>D*1000)e.t0=n})}")}[a.variant]
if t.count(OLD) != 1:
    sys.exit('anchor x%d' % t.count(OLD))
t = t.replace(OLD, NEW)
if a.check:
    print('ok', a.variant); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
