#!/usr/bin/env python3
"""煙突: a wood-stove chimney in use is warm at its top, so snow does not settle there.
v1: the solid cap becomes an open flue: a square collar round a dark opening, kept free of snow (the stack below is as before).
v3: as v2, with the smoke a little denser and greyer, so it shows against snow by day.
v2: as v1, and thin pale smoke rises from it and drifts downwind (the town's one wind), except in summer when the stove is not lit."""
import argparse,os,sys
MAIN=os.path.realpath('/home/user/name-town/index.html')
OLD="if(o.chim){box(.09,.3,.09,x0-w*.25,zt+.05,z0-d*.2,'#9a5f48');box(.12,.04,.12,x0-w*.25,zt+.35,z0-d*.2,'#5b3b30')}"
V1=("if(o.chim){/* a wood-stove chimney in use: its top is warm, so the collar and the open flue keep no snow */const hx=x0-w*.25,hz=z0-d*.2;box(.09,.28,.09,hx,zt+.05,hz,'#9a5f48');"
    "const cg=new THREE.Group();cg.userData.nosnow=1;cg.position.set(hx,zt+.33,hz);world.add(cg);"
    "const sq=(s,h)=>{h.moveTo(-s,-s);h.lineTo(s,-s);h.lineTo(s,s);h.lineTo(-s,s);h.closePath();return h},col=sq(.06,new THREE.Shape());col.holes.push(sq(.035,new THREE.Path()));"
    "const cm=new THREE.Mesh(new THREE.ExtrudeGeometry(col,{depth:.06,bevelEnabled:false}).rotateX(-Math.PI/2),mat('#5b3b30'));cm.castShadow=cm.receiveShadow=true;cg.add(cm);"
    "const fl=new THREE.Mesh(new THREE.PlaneGeometry(.07,.07).rotateX(-Math.PI/2),mat('#241b17'));fl.position.y=.03;cg.add(fl)")
SMOKE=(";if(T.season!=='夏'){/* thin smoke from the lit stove: soft puffs that rise, widen and thin out as they drift downwind */"
    "const sm=new THREE.SpriteMaterial({map:smokeTex(),color:night?'#9aa0ad':'#e9ecef',transparent:true,depthWrite:false,opacity:0}),wd=T.wind,ph=(hx*7.3+hz*3.1)%1;"
    "for(let k=0;k<5;k++){const s=new THREE.Sprite(sm.clone());s.userData.nosnow=1;cg.add(s);"
    "anim.push(t=>{const u=((t*.00016+k/5+ph)%1+1)%1,rise=.05+u*.42,dr=u*u*.22;s.position.set(wd[0]*dr,rise,wd[1]*dr);s.scale.setScalar(.05+u*.16);s.material.opacity=.42*Math.sin(Math.PI*Math.min(1,u*1.15))*(1-u*.5)})}}}")
HELP_OLD="const mat=(c,o={})=>{"
HELP_NEW=("/* a soft round puff for chimney smoke, painted once */let SMK=null;const smokeTex=()=>{if(SMK)return SMK;const c=document.createElement('canvas');c.width=c.height=64;const g=c.getContext('2d'),r=g.createRadialGradient(32,32,2,32,32,31);"
    "r.addColorStop(0,'rgba(255,255,255,.9)');r.addColorStop(.5,'rgba(255,255,255,.45)');r.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=r;g.fillRect(0,0,64,64);SMK=new THREE.CanvasTexture(c);return SMK};\n  const mat=(c,o={})=>{")
ap=argparse.ArgumentParser();ap.add_argument('--src',default=MAIN);ap.add_argument('-o');ap.add_argument('--variant',default='1',choices=['1','2','3']);ap.add_argument('--check',action='store_true');a=ap.parse_args()
s=open(a.src,encoding='utf-8').read()
SM=SMOKE if a.variant!='3' else SMOKE.replace("color:night?'#9aa0ad':'#e9ecef'","color:night?'#b4b9c4':'#9ea4ad'").replace('s.material.opacity=.42*','s.material.opacity=.7*').replace('s.scale.setScalar(.05+u*.16)','s.scale.setScalar(.06+u*.2)')
E=[(OLD,V1+('}' if a.variant=='1' else SM))]+([(HELP_OLD,HELP_NEW)] if a.variant!='1' else [])
for o,n in E:
  if s.count(o)!=1:sys.exit('anchor count %d: %s'%(s.count(o),o[:50]))
  s=s.replace(o,n)
if a.check:print('check ok');sys.exit()
if not a.o:sys.exit('need -o')
if os.path.realpath(a.o)==MAIN:sys.exit('refusing to write main')
open(a.o,'w',encoding='utf-8').write(s);print('wrote',a.o)
