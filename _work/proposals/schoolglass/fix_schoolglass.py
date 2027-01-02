#!/usr/bin/env python3
"""[schoolglass] 「学校の窓の色を変えてみたいのと、ガラスっぽくしてみたいのと、ここに少し区切りを入れてみたい」:
 - by day the school's window glass (the bands, the end windows, the tower's strip) is painted as glass, as the lighthouse's drum is: the sky's reflection, lighter toward
   the top, with two faint slanting glints on every pane (toned down once: the first version read as too glassy) (one material per repeat; dusk and night keep the plain lit / night glass)
 - its colour: --colour 1 a clear sky blue (#8fcdf2), 2 a pale aqua (#a6dbe0), 3 a deeper blue (#6aaee0)
 - the tower's tall strip gets three transoms (four panes), in the mullions' colour, by day and by night
usage: fix_schoolglass.py (--check | -o OUT) --src IN --colour N   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true'); ap.add_argument('--colour', type=int, required=True, choices=[1, 2, 3])
a = ap.parse_args()
K = {1: '#8fcdf2', 2: '#a6dbe0', 3: '#6aaee0'}[a.colour]
t = open(a.src, encoding='utf-8').read()
E = [("if(lit)g.userData.allLit=1;/* so the town's dusk/night step that turns about half of a landmark's lit panes off leaves the school's on */\n",
      "if(lit)g.userData.allLit=1;/* so the town's dusk/night step that turns about half of a landmark's lit panes off leaves the school's on */\n"
      "        /* [schoolglass] by day the glass is painted as glass (the sky's reflection, lighter toward the top, two slanting glints on each pane); glz: a pane of it, the picture repeated rx across and ry up */\n"
      "        const GTX=lit?null:(()=>{const c=document.createElement('canvas');c.width=64;c.height=128;const x=c.getContext('2d'),k=new THREE.Color('" + K + "'),mx=(q,u)=>'#'+k.clone().lerp(new THREE.Color(q),u).getHexString(),gr=x.createLinearGradient(0,0,0,128);\n"
      "            gr.addColorStop(0,mx('#ffffff',.16));gr.addColorStop(.55,mx('#ffffff',0));gr.addColorStop(1,mx('#2f6fa8',.08));x.fillStyle=gr;x.fillRect(0,0,64,128);x.fillStyle='#ffffff';\n"
      "            [[.13,4,22,60,44],[.07,30,37,64,58]].forEach(([al,a0,a1,b1,b0])=>{x.globalAlpha=al;x.beginPath();x.moveTo(a0,128);x.lineTo(a1,128);x.lineTo(b1,0);x.lineTo(b0,0);x.fill()});const tx=new THREE.CanvasTexture(c);tx.colorSpace=THREE.SRGBColorSpace;return tx})(),GM=new Map(),\n"
      "          glz=(geo,rx,ry,px,py,pz)=>{if(!GTX)return add(geo,SG[0],px,py,pz,SG[1],false);const key=rx+'x'+ry;if(!GM.has(key)){const tx=GTX.clone();tx.wrapS=tx.wrapT=THREE.RepeatWrapping;tx.repeat.set(rx,ry);tx.needsUpdate=true;GM.set(key,new THREE.MeshStandardMaterial({map:tx,roughness:.3,metalness:.03}))}\n"
      "            const m=new THREE.Mesh(geo,GM.get(key));m.position.set(px,py,pz);m.receiveShadow=true;g.add(m);return m};\n"),
     ("add(new THREE.BoxGeometry(w,.15,.012),SG[0],cx,y0+.15,fz+sg*.006,SG[1],false);", "glz(new THREE.BoxGeometry(w,.15,.012),6,1,cx,y0+.15,fz+sg*.006);"),
     ("add(new THREE.BoxGeometry(.012,.12,.16),SG[0],sx*(BW/2+.004),.19+f*FH,BZ,SG[1],false)", "glz(new THREE.BoxGeometry(.012,.12,.16),1,1,sx*(BW/2+.004),.19+f*FH,BZ)"),
     ("add(new THREE.BoxGeometry(.08,3*FH-.25,.012),SG[0],0,.3+(3*FH-.25)/2,tz+.046,SG[1],false);",
      "glz(new THREE.BoxGeometry(.08,3*FH-.25,.012),1,4,0,.3+(3*FH-.25)/2,tz+.046);/* [schoolglass] three transoms: four panes */[1,2,3].forEach(q=>add(new THREE.BoxGeometry(.08,.012,.018),mul,0,.3+(3*FH-.25)*q/4,tz+.049,{},false));")]
for old, new in E:
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:60]))
    t = t.replace(old, new)
if a.check:
    print('ok', a.colour); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
