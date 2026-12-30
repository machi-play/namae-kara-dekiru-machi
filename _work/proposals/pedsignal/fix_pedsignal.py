#!/usr/bin/env python3
"""[pedsignal] 「信号機のここの部分をもう少し詳細に」 (the pedestrian head and the push-button box on the signal pole, which were three plain boxes):
 - the pedestrian head: each lamp is a lens in a dark bezel under its own visor, and shows the figure a Japanese head shows (red: standing, green: walking) -
   the figure is what lights, on a dim ground; two clamps hold the head to the pole
 - the push-button box: a rain cap, a pale plate, a red button in a dark collar, and two clamps to the pole
usage: fix_pedsignal.py (--check | -o OUT) --src IN   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
E = [("LMAT['p'+a+k]=new THREE.MeshStandardMaterial({color:'#2b2e33',emissive:k==='r'?'#ff2a14':'#00c9a7',emissiveIntensity:0,roughness:.4})}));",
      "const [cm,em]=pedTx(k);LMAT['p'+a+k]=new THREE.MeshStandardMaterial({map:cm,emissiveMap:em,emissive:k==='r'?'#ff2a14':'#00c9a7',emissiveIntensity:0,roughness:.4})}));"),
     ("btnM=mat('#e8c33a');",
      "btnM=mat('#e8c33a'),/* [pedsignal] the pedestrian lamps' figures (red: standing, green: walking): the lens's picture (the figure a shade lighter than the dark lens) and what lights (the figure, on a dim ground) */\n"
      "        pedTx=k=>[['#2b2e33','#70757e'],['#2e2e2e','#ffffff']].map(([bg,fg],u)=>{const c=document.createElement('canvas');c.width=c.height=64;const x=c.getContext('2d');x.fillStyle=bg;x.fillRect(0,0,64,64);x.fillStyle=x.strokeStyle=fg;x.lineCap='round';x.lineWidth=7;\n"
      "          const ln=(...p)=>{x.beginPath();x.moveTo(p[0],p[1]);for(let i=2;i<p.length;i+=2)x.lineTo(p[i],p[i+1]);x.stroke()};x.beginPath();x.arc(k==='r'?32:35,12,6.5,0,7);x.fill();\n"
      "          if(k==='r'){x.fillRect(24,21,16,20);ln(27,42,27,57);ln(37,42,37,57);x.lineWidth=4.5;ln(20,24,20,39);ln(44,24,44,39)}else{ln(34,23,31,38);ln(31,38,40,48,43,57);ln(31,38,24,47,17,55);x.lineWidth=4.5;ln(34,25,44,32,49,29);ln(33,25,23,31,19,37)}\n"
      "          const tx=new THREE.CanvasTexture(c);if(!u)tx.colorSpace=THREE.SRGBColorSpace;return tx}),lensG=new THREE.PlaneGeometry(.028,.032),collM=mat('#2f3540'),redM=mat('#d8392b'),plateM=mat('#f2f0e8');"),
     ("[['r',.021],['g',-.021]].forEach(([k,yy])=>M3(new THREE.BoxGeometry(.03,.034,.004),LMAT['p'+a+k],0,yy,.015,ph));\n          M3(new THREE.BoxGeometry(.03,.045,.022),btnM,0,-.13,0,ph)})})}",
      "[['r',.021],['g',-.021]].forEach(([k,yy])=>{M3(new THREE.BoxGeometry(.034,.038,.003),backM,0,yy,.0155,ph);M3(lensG,LMAT['p'+a+k],0,yy,.0173,ph).castShadow=false;M3(new THREE.BoxGeometry(.038,.004,.017),bodyM,0,yy+.021,.0225,ph)});\n"
      "          /* [pedsignal] the push-button box: a rain cap, a pale plate, a red button in a dark collar; clamps hold the head and the box to the pole */\n"
      "          M3(new THREE.BoxGeometry(.03,.045,.022),btnM,0,-.13,0,ph);M3(new THREE.BoxGeometry(.034,.004,.027),bodyM,0,-.1055,.0015,ph);M3(new THREE.BoxGeometry(.022,.013,.002),plateM,0,-.119,.012,ph);\n"
      "          M3(new THREE.CylinderGeometry(.0068,.0068,.003,14).rotateX(Math.PI/2),collM,0,-.139,.0125,ph);M3(new THREE.CylinderGeometry(.0046,.0046,.004,14).rotateX(Math.PI/2),redM,0,-.139,.015,ph);\n"
      "          [.39,.33,.244,.216].forEach(yy=>M3(new THREE.CylinderGeometry(.0185,.0185,.005,10),poleM,0,yy,0,g))})})}")]
for old, new in E:
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:60]))
    t = t.replace(old, new)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
