#!/usr/bin/env python3
"""[tunnelline] three things that showed at every tunnel, road and railway, bored or not (user, 12/31: "a white line shows on both
sides", and of a brown sliver on the arch "from one direction this thing shows, what is it?").
 - the pale hairline along both edges of the road inside, from the mouth to the end. The dark film over the road floats 6.5 mm above it and
   stopped 4 mm short of the lining, and the lining's wall went down behind it to below the road. So from above one saw, between the dark road
   and the dark wall, a strip of road and of the wall's foot that the film did not cover. (Only widening the film turns it into a dark line:
   the wall's foot, already dark, is then darkened a second time.) Now the film's outer 3 cm slope down to 2.5 mm over the floor and end on
   the lining itself, and the lining stands on that edge (its foot a tenth of a millimetre under it), so under the film there is only road, and
   above its edge only wall. In a railway bore the same over the ballast.
 - a dark hairline across the hilltop in line with the bore's end (and, dotted, along the row of lamps), seen from the side or from behind,
   longer and further back with the deeper bore: the end wall, the lining and the lamps are hidden inside the hill, but a face seen exactly
   edge-on can leak through what stands in front of it, one sample of a pixel in four. A dead end's inside can only be seen from in front of
   the hill's face, so for every other eye it is now not drawn at all (decided per frame from the eye's place; a bore through a hill is
   seen from both sides and is left as it was).
 - the brown sliver on the arch: the arch trim's opening was 3 mm wider than the lining, a slot all round the mouth. With the eye in the
   plane of one of the lining's flat panels one looked down that slot, behind the lining, at the earth of the hill the bore is cut through
   (the brown), and lower down at the headwall's inside and the floor's edge (a dotted pale line down the jamb). The trim's opening is now
   2 mm narrower than the lining, so the lining ends inside the trim and nothing is open behind it (the opening is 10 mm narrower, of 700).
Nothing new is drawn (the film has two more strips a row); no random draw is touched.
Order: after tunnelfade/fix_tunnelfade.py when both are used (tunnelfade rewrites the film's line and expects the body's own); alone on the
body it works the same.
usage: fix_tunnelline.py (--check | -o OUT) --src IN"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
R = [("const film=(w,oB,oF,y,aF,rgb,M=8)=>{const pos=[],col=[],idx=[];for(let j=0;j<=M;j++){const o=oB+(oF-oB)*j/M,a=aF(o);[-w,w].forEach(u=>{pos.push(u,y,o);col.push(rgb[0],rgb[1],rgb[2],a)})}",
      "/* [tunnelline] its outer 3 cm slope down to ye at the walls, where the lining stands on its edge: no strip of road or of the wall's foot shows uncovered beside it */\n"
      "    const film=(w,oB,oF,y,ye,aF,rgb,M=8)=>{const pos=[],col=[],idx=[];for(let j=0;j<=M;j++){const o=oB+(oF-oB)*j/M,a=aF(o);[[-w,ye],[.03-w,y],[w-.03,y],[w,ye]].forEach(([u,h])=>{pos.push(u,h,o);col.push(rgb[0],rgb[1],rgb[2],a)})}"),
     ("for(let j=0;j<M;j++){const a=j*2;idx.push(a,a+2,a+1,a+1,a+2,a+3)}", "for(let j=0;j<M;j++)for(let k=0;k<3;k++){const a=j*4+k;idx.push(a,a+4,a+1,a+1,a+4,a+5)}"),
     ("emit('film',film(r-.01,oB,D,rail?.066:.0065,",
      "emit('film',film(r-.006,oB,D,rail?.066:.0065,(rail?.04:0)+.0025/* [tunnelline] out to the lining, its edge 2.5 mm over the road (the ballast) */,"),
     ("const lining=(r,hs,oB,oF,colF,M=8)=>{const P=archP(r,hs,-.004),", "const lining=(r,hs,yf,oB,oF,colF,M=8)=>{const P=archP(r,hs,yf),"),
     ("emit('lin',lining(r-.006,hs,oB,oF,colF,bore?26:10));if(!thru)emit('lin',capGeo(",
      "{const g=lining(r-.006,hs,(rail?.04:0)+.0024/* [tunnelline] the walls stand on the film's edge (a tenth of a millimetre under it), not behind it */,oB,oF,colF,bore?26:10);"
      "g.userData.dead=!thru;/* [tunnelline] a dead end's inside is drawn only for an eye in front of the hill's face (tunHide) */emit('lin',g)}if(!thru)emit('lin',capGeo("),
     ("    const tMesh=(parts,parent,k,F)=>{",
      "    /* [tunnelline] the inside of a dead-end bore (lining, end wall, lamps) can be seen only from in front of the hill's face. From anywhere else it is not drawn at all:"
      " a face seen exactly edge-on, as the end wall is from every eye in its plane, can leak through what stands in front of it as a hairline (over the hilltop, across the bore's end) */\n"
      "    const tunHide=(m,F)=>{const pg=new THREE.BufferGeometry();pg.setAttribute('position',new THREE.Float32BufferAttribute([0,0,0,0,0,1],3));F(pg);"
      "const A=pg.attributes.position,p0=new THREE.Vector3().fromBufferAttribute(A,0),ax=new THREE.Vector3().fromBufferAttribute(A,1).sub(p0),E=new THREE.Vector3();\n"
      "      m.onBeforeRender=(r,s,cam)=>{m.geometry.setDrawRange(0,m.worldToLocal(E.setFromMatrixPosition(cam.matrixWorld)).sub(p0).dot(ax)>0?Infinity:0)}};\n"
      "    const tMesh=(parts,parent,k,F)=>{"),
     ("else{const m=new THREE.Mesh(BGU.mergeGeometries(gs,false),TMAT[kd]);m.userData.nosnow=1;if(RVT)m.userData.rvStill=1;if(kd==='film')m.renderOrder=1;parent.add(m)}});",
      "else{const m=new THREE.Mesh(BGU.mergeGeometries(gs,false),TMAT[kd]);m.userData.nosnow=1;if(RVT)m.userData.rvStill=1;if(kd==='film')m.renderOrder=1;if(gs.some(g=>g.userData.dead))tunHide(m,F);parent.add(m)}});"),
     ("im.userData.nosnow=1;if(RVT)im.userData.rvStill=1;im.computeBoundingSphere();parent.add(im)});",
      "im.userData.nosnow=1;if(RVT)im.userData.rvStill=1;im.computeBoundingSphere();if(parts.some(([kd,g])=>kd==='lin'&&g.userData.dead))tunHide(im,F);parent.add(im)});"),
     ("emit('#bdb6aa',ext(ringShape(r-.003,r+.034,hs,y0-.004),D-.004,D+.01));",
      "emit('#bdb6aa',ext(ringShape(r-.008/* [tunnelline] 2 mm inside the lining (r-.006), which ends in the trim: no slot round the mouth to see behind the lining through */,r+.034,hs,y0-.004),D-.004,D+.01));")]
for o, n in R:
    if t.count(o) != 1:
        sys.exit('anchor x%d: %s' % (t.count(o), o[:50]))
    t = t.replace(o, n)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
