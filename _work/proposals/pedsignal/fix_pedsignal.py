#!/usr/bin/env python3
"""[pedsignal] 「信号機のここの部分をもう少し詳細に」 (the pedestrian head and the push-button box on the signal pole, which were three plain boxes), after the user's two
reference pictures of a Japanese pedestrian head:
 - the pedestrian head: a pale grey housing; each lamp a rounded lens under a pale visor strip. A lamp that is out is grey with a darker figure; lit, its ground is the
   colour (red / blue-green) and its figure pale (red: standing, green: walking), both painted in what lights. Two clamps hold the head to the pole
 - the push-button box: lowered from 2.3 m to a hand's height (「押しボタンは押せない位置にある」); a rain cap, a pale plate, a red button in a dark collar, and two clamps to the pole
(apply after pedsignal/fix_pedturn.py, which names the head's phase pa)
usage: fix_pedsignal.py (--check | -o OUT) --src IN   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
E = [("LMAT['p'+a+k]=new THREE.MeshStandardMaterial({color:'#2b2e33',emissive:k==='r'?'#ff2a14':'#00c9a7',emissiveIntensity:0,roughness:.4})}));",
      "const [cm,em]=pedTx(k);LMAT['p'+a+k]=new THREE.MeshStandardMaterial({map:cm,emissiveMap:em,emissive:'#ffffff',emissiveIntensity:0,roughness:.4})}));"),
     ("btnM=mat('#e8c33a');",
      "btnM=mat('#e8c33a'),/* [pedsignal] the pedestrian lamps (red: a standing figure, green: a walking one) on a rounded lens: its picture when out (a dark grey lens, a darker figure - dark, so that the lit lamp's colour is not washed out by daylight; the corners the housing's grey)\n"
      "           and what lights (the ground in the lamp's colour, the figure pale; nothing at the corners) */\n"
      "        pedTx=k=>[['#b8bfc8','#4c5356','#2c2f31'],['#000000',k==='r'?'#d81e08':'#0fb39c',k==='r'?'#fff1e6':'#fffbe0']].map(([cn,bg,fg],u)=>{const c=document.createElement('canvas');c.width=c.height=128;const x=c.getContext('2d');x.fillStyle=cn;x.fillRect(0,0,128,128);\n"
      "          x.fillStyle=bg;x.beginPath();x.moveTo(24,2);x.arcTo(126,2,126,126,22);x.arcTo(126,126,2,126,22);x.arcTo(2,126,2,2,22);x.arcTo(2,2,126,2,22);x.fill();x.fillStyle=x.strokeStyle=fg;x.lineCap=x.lineJoin='round';\n"
      "          const ln=(w,...p)=>{x.lineWidth=w;x.beginPath();x.moveTo(p[0],p[1]);for(let i=2;i<p.length;i+=2)x.lineTo(p[i],p[i+1]);x.stroke()};x.beginPath();x.arc(k==='r'?64:66,27,13,0,7);x.fill();\n"
      "          if(k==='r'){x.lineWidth=9;x.beginPath();x.moveTo(47,50);x.lineTo(81,50);x.lineTo(77,78);x.lineTo(51,78);x.closePath();x.fill();x.stroke();ln(11,56,80,56,110);ln(11,72,80,72,110)}else{ln(21,65,53,62,74);ln(9,67,50,90,69);ln(9,62,50,40,67);ln(12,63,78,84,110);ln(12,61,78,44,110);ln(8,84,112,92,112);ln(8,44,112,52,112)}\n"
      "          const tx=new THREE.CanvasTexture(c);tx.colorSpace=THREE.SRGBColorSpace;return tx}),lensG=new THREE.PlaneGeometry(.035,.037),visM=mat('#dfe4e8'),collM=mat('#2f3540'),redM=mat('#d8392b'),plateM=mat('#f2f0e8');"),
     ("[['r',.021],['g',-.021]].forEach(([k,yy])=>M3(new THREE.BoxGeometry(.03,.034,.004),LMAT['p'+pa+k],0,yy,.015,ph));\n          M3(new THREE.BoxGeometry(.03,.045,.022),btnM,0,-.13,0,ph)})})}",
      "[['r',.021],['g',-.0215]].forEach(([k,yy])=>{M3(lensG,LMAT['p'+pa+k],0,yy,.0146,ph).castShadow=false;M3(new THREE.BoxGeometry(.036,.0035,.012),visM,0,yy+.0205,.02,ph)});\n"
      "          /* [pedsignal] the push-button box, at a hand's height (its button 1.0 m up; it was 2.3 m up, out of reach): a rain cap, a pale plate, a red button in a dark collar; clamps hold the head and the box to the pole */\n"
      "          M3(new THREE.BoxGeometry(.03,.045,.022),btnM,0,-.25,0,ph);M3(new THREE.BoxGeometry(.034,.004,.027),bodyM,0,-.2255,.0015,ph);M3(new THREE.BoxGeometry(.022,.013,.002),plateM,0,-.239,.012,ph);\n"
      "          M3(new THREE.CylinderGeometry(.0068,.0068,.003,14).rotateX(Math.PI/2),collM,0,-.259,.0125,ph);M3(new THREE.CylinderGeometry(.0046,.0046,.004,14).rotateX(Math.PI/2),redM,0,-.259,.015,ph);\n"
      "          [.39,.33,.124,.096].forEach(yy=>M3(new THREE.CylinderGeometry(.0185,.0185,.005,10),poleM,0,yy,0,g))})})}"),
     ("M3(new THREE.BoxGeometry(.042,.088,.028),bodyM,0,0,0,ph);", "M3(new THREE.BoxGeometry(.042,.092,.028),bodyM,0,0,0,ph);")]
for old, new in E:
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:60]))
    t = t.replace(old, new)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
