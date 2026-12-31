#!/usr/bin/env python3
"""[hallfix] three fixes on the city hall (市役所), each a --part:

  pillar   「柱がどこにもつながっていない」: the porte-cochère's two square columns stopped at y .20, level with the foot of the fascia, while the canopy's slab
           starts at .245 and the fascia stands 2 mm in front of them - from the side each column ended in the air, 45 mm under the slab. They now run up
           2 mm into the slab (top .247), so they carry it.
  planter  「花壇のちらつき・駐車場のその場所を緑に」:
           - the two tree planters of the plaza: the kerb was a solid box (top .060) with the lawn's box (top .062) set in it, so the kerb's hidden top lay
             2 mm under the whole lawn and flickered through it from afar. The kerb is now four walls round the lawn (as the winter planter already is):
             nothing lies under the lawn's top any more.
           - the car park's front planter (x .32-.59, z .895-.965) stood 1 mm above the paving inside the asphalt sheet, its left side in the same plane as
             the asphalt's side (x .32, y .021-.024). Behind and in front of it the asphalt led nowhere (the way in from the street is x .62-.94).
             Its place (x .32-.596, z .86-.965: the user's line, 12/31, 4 cm behind the hedge; a first version ran back to z .5) is now a raised lawn bed - a kerb with the grass on top, built as the strip beside the drive is, in the
             plot's own lawn colour, snowed over in winter as that strip is - with the hedge along its front; the asphalt is trimmed to an L (the bays'
             aisle and the way in), and the 24 mm of asphalt that ran in front of the planter is the plot's paving again.
  flag     「国旗をタップで揺らしたい」: the flag was a flat box that only yawed with the wind. Its cloth is now a plane of its own (14 x 2 squares) with the red
           disc painted on it (one texture, both faces: the disc stays on the cloth, nothing to z-fight), the same size, place and colours as before.
           A tap on the cloth, the pole or its ball lets the wind take it for about 8 s, after a film of a real flag the user sent: the cloth hangs away from the pole on a slant that deepens as the
           wind drops and lifts as it fills, one big slow billow running to the free edge with its crests on the slant; it swells over 1.2 s and dies away over 2.5 s and the cloth settles flat. (The first version rose in .2 s: "too sudden"; the second swung the
           whole flag from side to side: "I cannot picture how the wind blows" - no swing now, only waves carried downwind.) Other taps on the hall behave as before; at night the flag is still taken down.

No seeded random draw is added, removed or moved.
usage: fix_hallfix.py (--check | -o OUT) --src IN [--part pillar,planter,flag]   (never writes inside /home/user/name-town/)"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
ap.add_argument('--part', default='pillar,planter,flag')
a = ap.parse_args(); parts = [p for p in a.part.split(',') if p]
if not parts or any(p not in ('pillar', 'planter', 'flag') for p in parts):
    sys.exit('--part: a comma list of pillar, planter, flag')
E = {'pillar': [
    ("[-1,1].forEach(e=>B(.05,CH-.065,.05,'#f9f9f7',EX+e*(CW/2-.045),.02,Z1+CD-.05));",
     "[-1,1].forEach(e=>B(.05,CH-.018,.05,'#f9f9f7',EX+e*(CW/2-.045),.02,Z1+CD-.05))/* [hallfix] the columns run up 2 mm into the canopy's slab (they stopped at the fascia's foot, 45 mm under it) */;")],
  'planter': [
    ("else{B(sq,.04,sq,kerb,px,.02,pz);B(sq-.04,.042,sq-.04,lawn(px,pz),px,.02,pz,{},false)}",
     "else{/* [hallfix] the kerb is four walls round the lawn: no face of it lies under the lawn's top (2 mm under it, it flickered through) */[[0,1],[0,-1],[1,0],[-1,0]].forEach(([e,f])=>B(e?.02:sq,.04,e?sq-.04:.02,kerb,px+e*(sq/2-.01),.02,pz+f*(sq/2-.01)));B(sq-.04,.042,sq-.04,lawn(px,pz),px,.02,pz,{},false)}"),
    ("asph(PX0,PX1,PZ0,.9888);",
     "asph(PX0,PX1,PZ0,.86);asph(.596,PX1,.86,.9888)/* [hallfix] an L: the bays and their aisle, then the way in from the street */;"),
    ("/* the car park's front: a hedged planter on the asphalt, left of its way in from the street (x .62-.94) */{const p0=PX0,p1=.59,L=p1-p0;B(L,.049,.07,kerb,(p0+p1)/2,.021,.93);const m=hedgeM(L-.012,.065,.056);m.position.set((p0+p1)/2,.07,.93);g.add(m)}",
     "/* [hallfix] the car park's front, left of its way in from the street (x .62-.94): a raised lawn bed 1 m deep (kerb, then the grass on top, as the strip beside the drive: the user's line, 4 cm behind the hedge), the hedge along it */{const p0=PX0,p1=.596,cx=(p0+p1)/2,z0=.86,z1=.965,cz=(z0+z1)/2;B(p1-p0,.03,z1-z0,kerb,cx,.02,cz);B(p1-p0-.03,.004,z1-z0-.03,lawn(cx,cz),cx,.05,cz,{},false);const m=hedgeM(.225,.065,.056)/* within the lawn */;m.position.set(cx,.054,.93);g.add(m)}")],
  'flag': [
    ("const flag=(fx,fz,fy,L=.5)=>{add(new THREE.CylinderGeometry(.006,.009,L,6),'#c8ccd1',fx,fy+L/2,fz);add(new THREE.SphereGeometry(.011,8,6),'#d6b24a',fx,fy+L+.005,fz);\n"
     "            /* flags are taken down at sunset: at night only the bare pole stands (in the evening it still flies) */if(night)return;\n"
     "            const fl=B(.15,.1,.004,'#ffffff',.08,0,0,{},false),pv=new THREE.Group();fl.userData.nosnow=1;pv.position.set(fx,fy+L-.115,fz);fl.parent.add(pv);pv.add(fl);/* it hangs from the pole (pv) and streams downwind */\n"
     "            [.0035,-.0035].forEach(o=>{const d=new THREE.Mesh(new THREE.CircleGeometry(.028,24),mat('#d23b3b',{side:THREE.DoubleSide}));d.position.set(0,0,o);fl.add(d)});\n",
     "const flag=(fx,fz,fy,L=.5)=>{const pole=[add(new THREE.CylinderGeometry(.006,.009,L,6),'#c8ccd1',fx,fy+L/2,fz),add(new THREE.SphereGeometry(.011,8,6),'#d6b24a',fx,fy+L+.005,fz)];\n"
     "            /* flags are taken down at sunset: at night only the bare pole stands (in the evening it still flies) */if(night)return;\n"
     "            /* [hallfix] the cloth: a plane of its own (14 x 6 squares, so a tap can ripple it: rxHFlag), the red disc painted on it - one sheet for both faces, the disc always on the cloth.\n"
     "               Its bounds are given room for the billow and the droop, so a tap finds it while it moves; the cloth, the pole and its ball carry userData.hflag (the cloth) for the tap */\n"
     "            const cv=document.createElement('canvas');cv.width=192;cv.height=128;{const c=cv.getContext('2d');c.fillStyle='#ffffff';c.fillRect(0,0,192,128);c.fillStyle='#d23b3b';c.beginPath();c.arc(96,64,.028/.1*128,0,7);c.fill()}\n"
     "            const tx=new THREE.CanvasTexture(cv);tx.colorSpace=THREE.SRGBColorSpace;tx.anisotropy=4;const fg=new THREE.PlaneGeometry(.15,.1,14,6).translate(.08,.05,0);fg.boundingBox=new THREE.Box3(new THREE.Vector3(.005,-.12,-.04),new THREE.Vector3(.155,.1,.04));fg.boundingSphere=fg.boundingBox.getBoundingSphere(new THREE.Sphere());\n"
     "            const fl=new THREE.Mesh(fg,new THREE.MeshStandardMaterial({color:'#ffffff',map:tx,flatShading:false/* smooth, so a ripple shades as cloth, not as folded facets; flat at rest all the same */,roughness:.85,metalness:0,side:THREE.DoubleSide})),pv=new THREE.Group();fl.receiveShadow=true;pv.userData.nosnow=1;pv.position.set(fx,fy+L-.115,fz);g.add(pv);pv.add(fl);/* it hangs from the pole (pv) and streams downwind */\n"
     "            [fl,...pole].forEach(m=>{m.userData.hflag=fl});\n"),
    ("      if(k==='castle'){const F=[];top&&top.traverse(o=>{if(o.userData.flag)F.push(o)});",
     "      if(k==='hall'){/* [hallfix] a tap on the national flag (its cloth, pole or ball): the cloth flutters; anywhere else on the hall goes on as before */const q=up.find(o=>o.userData.hflag);if(q){rxHFlag(q.userData.hflag);return {bb:rxBB([q.userData.hflag])}}}\n"
     "      if(k==='castle'){const F=[];top&&top.traverse(o=>{if(o.userData.flag)F.push(o)});"),
    ("    function rxJet(jt){",
     "    /* [hallfix] 市役所の国旗: the cloth flutters for about 3 s - a wave runs from the pole to the free edge, growing toward the edge (the pole's side stays put), a smaller\n"
     "       quicker one over it, and the flag swings a little more in the wind - then it settles flat. The cloth's own points are moved and given back as they were;\n"
     "       a tap while it flutters carries it on (the strength is eased, the wave's phase runs on the clock) */\n"
     "    function rxHFlag(fl){const P=fl.geometry.attributes.position,B=fl.userData.p0||(fl.userData.p0=P.array.slice()),\n"
     "      /* wind on the cloth, after a film of a real flag on a pole (the user's, 12/31): the pole holds the hoist edge; the cloth hangs away from it on a downward slant, the free corner\n"
     "         lowest, and the slant deepens when the wind drops and lifts when it fills again (the wind breathes, w); one big slow billow runs from the pole to the free edge with its crests\n"
     "         on the slant (upper hoist to lower fly), a smaller fold riding on it at the same speed, both growing toward the free edge; drooping, the cloth draws in toward the pole */\n"
     "      put=(e,t)=>{const w=.6+.4*Math.sin(t*1.1+1.3*Math.sin(t*.47)),th=e*(.28+.5*(1-w)),ct=Math.cos(th),st=Math.sin(th),bw=e*(.45+.55*w);for(let i=0;i<P.count;i++){const x=B[i*3],d=x-.005,u=d/.15,v=B[i*3+1]/.1-.5;P.setXYZ(i,.005+d*ct,B[i*3+1]-d*st,bw*(.025*Math.pow(Math.max(0,u),1.2)*Math.sin(4.2*u-5*t+2.2*v)+.008*u*Math.sin(9*u-10.7*t-1.5*v+1)))}P.needsUpdate=true;fl.geometry.computeVertexNormals()};\n"
     "      rxGo(fl,()=>({c:rxEase(a=>rxBump(a,0,1.2,5.5,8),8,8),f(dt,n){const on=this.c.step(dt,n);put(on?this.c.c:0,n/1000);return on},end(){put(0,0)}}),e=>e.c.go(performance.now()))}\n"
     "    function rxJet(jt){")]}
t = open(a.src, encoding='utf-8').read()
for p in ('pillar', 'planter', 'flag'):
    if p not in parts:
        continue
    for old, new in E[p]:
        if t.count(old) != 1:
            sys.exit('anchor x%d (%s): %s' % (t.count(old), p, old[:60]))
        t = t.replace(old, new)
if a.check:
    print('ok', ','.join(parts)); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
