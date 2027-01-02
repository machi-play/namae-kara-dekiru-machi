#!/usr/bin/env python3
"""[seams] joints that show on one continuous surface (user, 12/31: "remove the step here", "remove the joint lines",
"also look for other places that are one surface but show a seam", "align the side of here and here").

--part roadline
  What the line was: every plot (a street cell, a lawn, a square) has a top slab 8 cm thick, a box. Where two plots stand at the same
  height their tops meet edge to edge, exactly, but both boxes still had their side faces standing in the joint, hidden under the surface
  (their top edge had been let down 2 mm so that they would not show). Seen at a slant such a face lies almost edge-on to the eye, and the
  graphics card's depth test cannot hold a nearly edge-on face 2 mm under another surface: one sample of a pixel in four lets it through, and
  it is lit as a wall facing away from the sun. That is the thin dark hairline straight across the carriageway from kerb to kerb (and, fainter,
  between two lawns): no gap, no step, no shadow, just a hidden wall leaking through. It never showed right under the camera, only to the sides.
  Fix: where the next plot has a whole top slab at the same height, the side face in the joint is not built at all. With nothing standing in
  the joint the two tops share one edge and the surface is unbroken. (Next to water, a basin, a stair notch, a landmark's floor or a bridge the
  face is kept as it was.) Fewer triangles, nothing new drawn.

--part pavejoint
  The same hidden wall in the pavements: a street's pavement is one box per street cell (and at a crossroads four corner slabs with a
  footway between them on a side with no road), all 3.5 cm high and butting end to end, each with its end face standing in the joint:
  a faint line across the pavement at every cell line and beside every corner slab.
  Fix: an end face is not built where the next piece stands against it at the same height (the next street cell's pavement unless a
  dropped kerb reaches that end, a crossroads' corner slab, the footway between two corner slabs). Ends that show are kept: at a
  dropped kerb, a bridge, a level crossing, a change of level, the town's edge.

--part drivejoint
  The two hairlines across the hospital's drive lanes, in line with the plot's edge (user's picture: the lanes either side of the lawn strip).
  The hospital lays its own asphalt (the car park's way in and the ambulance lane) up to the edge of the street's pavement and from there a
  3 mm wedge down over the dropped kerb on to the carriageway. Asphalt and wedge meet in one line at the same height, but each still had
  its 3 mm end face standing in that joint: the same hidden wall as above, leaking through as a dark line from lane kerb to lane kerb.
  Fix: neither end face is built; the wedge's top simply runs on from the asphalt's top.

--part jog
  "Align the side of here and here": beside the ambulance lane's outer side, across the forecourt, runs a 4 cm kerb (x .92-.96 of the
  hospital's frame); where the forecourt ends and the hospital's own plot begins (a cell line) the pale strip beside the lane is suddenly
  8 cm wide: there it is the hospital's floor slab (code: the landmark's site floor, the pale paving the whole hospital stands on, level
  with the ground; it reaches to the plot's edge at x 1.0), so the strip's lawn-side edge jumped 4 cm sideways at the cell line.
  The floor slab stays exactly as it is (low, level with the ground). The forecourt's kerb is laid 8 cm wide instead, out to the same
  plot line, so the pale strip has one straight lawn-side edge from the street's pavement to the hospital; its ends are the box's own
  square ends (against the pavement's inner face and on the floor slab's edge), nothing overlaps and no top shares a plane with another.

--part laneslab
  "Do not make this higher than what is round it": the piece of the street's pavement between the hospital's two drive lanes (at the
  street end of the lawn strip) was ordinary pavement, 3.5 cm high, between two 4 cm pieces already lowered to the lanes' kerbs' 2 cm,
  so it stood 1.5 cm proud of the kerbs it joins (it did so before this script too). Where two such lowered kerb pieces of level ways in
  face each other along one pavement, the pavement between them is now laid with them as one piece at their height (2 cm, their colour):
  one top from lane to lane, level with the lanes' kerbs, no step and no joint in it.

  Also in this part ("the part that gets lower is a little out of line"): the lowered piece beside a level way in was always 4 cm wide,
  but across a forecourt the ambulance lane's outer kerb runs out to the plot's line (8 cm, part jog), so the step up to the full pavement
  stood 4 cm inside the kerb's outer edge. Where that kerb reaches the plot's line the lowered piece now ends on the plot's line too.

--part lanecolour
  "Can just these parts match the hospital's colour?": the lowered pieces of the street's pavement in front of the hospital were the
  dropped kerbs' grey ('#d2d2cd', greyer still in the cobbled town), so a colour joint showed at the plot's line against the hospital's
  own kerbs ('#dcdcd8') and walk ('#d2ccc1'). Each lowered piece now takes the colour of the hospital piece it continues, as that piece
  has it (not greyed in the cobbled town): the pieces beside and between the lanes the kerbs' colour, the piece at the walk's street end
  the walk's own colour. The ordinary pavement beyond is unchanged. (Written against the base that already has parts roadline, pavejoint.)

No random draw is added, removed or moved.
usage: fix_seams.py (--check | -o OUT) --src IN [--part roadline ...]   (default: every part)"""
import argparse, os, sys
PARTS = {
 'roadline': [
  ("const seamCap=(c,w,h,d,NT)=>{const g=new THREE.BoxGeometry(w,h,d),P=g.attributes.position;[[0,1,0],[4,-1,0],[16,0,1],[20,0,-1]].forEach(([s,a,b])=>{const n=C[c.i+a]?.[c.j+b];",
   "const seamCap=(c,w,h,d,NT)=>{const g=new THREE.BoxGeometry(w,h,d),P=g.attributes.position,cut=[];[[0,1,0],[4,-1,0],[16,0,1],[20,0,-1]].forEach(([s,a,b])=>{const n=C[c.i+a]?.[c.j+b];"),
  ("for(let k=s;k<s+4;k++)if(P.getY(k)>0)P.setY(k,P.getY(k)-(winter?.01:.002))});return g};",
   "/* [seams] the next plot has a whole top slab at this height: no side face is built in the joint at all (hidden 2 mm under the surface it leaked through as a dark hairline across the street) */if(!n.wet&&!n.bsn&&!notchOf(n)){cut.push(s/4);return}\n"
   "        for(let k=s;k<s+4;k++)if(P.getY(k)>0)P.setY(k,P.getY(k)-(winter?.01:.002))});if(cut.length)g.setIndex([...g.index.array].filter((v,k)=>!cut.includes(Math.floor(k/6))));return g};"),
 ],
 'pavejoint': [
  ("    const lgPave=(c,al,s,x0,ty,z0)=>{",
   "    /* [seams] a pavement piece with no end face where the next piece stands against it at the same height (cut: the box's faces left out, 0 +x, 1 -x, 4 +z, 5 -z);\n"
   "       pvFlush: street cell q carries the pavement of a street along d on at this height on side s, full height at its end e (a crossroads always: its corner slab) */\n"
   "    const pvBox=(w,h,d,x,y,z,col,cut)=>{const g=new THREE.BoxGeometry(w,h,d);if(cut.length)g.setIndex([...g.index.array].filter((v,k)=>!cut.includes(Math.floor(k/6))));put(TR(g,x,y+h/2,z),col,{},false)},\n"
   "      pvFlush=(q,d,s,e,ty)=>!!q&&q.t==='road'&&!q.rail&&Math.abs(topY(q)-ty)<.001&&(q.dir==='x'||q.dir===d&&!(KC.get(q)||[]).some(k=>k.s===s&&(e<0?k.a0<-.496&&Math.min(.5,k.a1)+.5>(k.lv?.0005:.02):k.a1>.496&&.5-Math.max(-.5,k.a0)>(k.lv?.0005:.02))/* a kerb cut at that end, as lgPave takes them */));\n"
   "    const lgPave=(c,al,s,x0,ty,z0)=>{"),
  ("seg=(a,b,h,col)=>{if(b-a<.004)return;const m=(a+b)/2;box(al?b-a:.13,h,al?.13:b-a,x0+(al?m:s*.435),ty,z0+(al?s*.435:m),pvC(col),{},0,false)};",
   "seg=(a,b,h,col)=>{if(b-a<.004)return;const m=(a+b)/2,cut=[];if(h===.035){if(a<=-.5&&pvFlush(C[c.i-(al?1:0)]?.[c.j-(al?0:1)],c.dir,s,1,ty))cut.push(al?1:5);if(b>=.5&&pvFlush(C[c.i+(al?1:0)]?.[c.j+(al?0:1)],c.dir,s,-1,ty))cut.push(al?0:4)}pvBox(al?b-a:.13,h,al?.13:b-a,x0+(al?m:s*.435),ty,z0+(al?s*.435:m),pvC(col),cut)};"),
  ("if(rd(C[c.i+a]?.[c.j+b]))return;box(a?.13:FW,.035,a?FW:.13,x0+a*.435,ty,z0+b*.435,pvC('#dcdcd8'),{},0,false)});",
   "if(rd(C[c.i+a]?.[c.j+b]))return;pvBox(a?.13:FW,.035,a?FW:.13,x0+a*.435,ty,z0+b*.435,pvC('#dcdcd8'),a?[4,5]:[0,1]/* [seams] its ends stand against the corner slabs */)});"),
  ("[[1,1],[1,-1],[-1,1],[-1,-1]].forEach(([a,b])=>box(.13,.035,.13,x0+a*.435,ty,z0+b*.435,pvC('#dcdcd8'),{},0,false))}}",
   "[[1,1],[1,-1],[-1,1],[-1,-1]].forEach(([a,b])=>{/* [seams] no face toward the pavement of the street that leaves on either side, nor toward this cell's footway */const cut=[];if(pvFlush(C[c.i+a]?.[c.j],'i',b,-a,ty))cut.push(a>0?0:1);if(pvFlush(C[c.i]?.[c.j+b],'j',a,-b,ty))cut.push(b>0?4:5);if(!rd(C[c.i+a]?.[c.j]))cut.push(b>0?5:4);if(!rd(C[c.i]?.[c.j+b]))cut.push(a>0?1:0);pvBox(.13,.035,.13,x0+a*.435,ty,z0+b*.435,pvC('#dcdcd8'),cut)})}}"),
 ],
 'laneslab': [
  ("let p=-.5;cs.forEach(([a,b,h])=>{a=Math.max(a,p);",
   "/* [seams] the pavement between two level ways in (the hospital's lanes) is one piece with their lowered kerb pieces, at their height */for(let k=0;k+1<cs.length;k++)if(cs[k][3]&&cs[k+1][3]&&cs[k][2]&&cs[k][2]===cs[k+1][2]){cs.splice(k,2,[cs[k][0],cs[k+1][1],cs[k][2],1,cs[k][4]]);k--}\n      let p=-.5;cs.forEach(([a,b,h])=>{a=Math.max(a,p);"),
  ("[[sp3[0],sp3[1],0],[sp3[0]-.04,sp3[0],.02],[sp3[1],sp3[1]+.04,.02]].forEach(([p,r,h])=>",
   "[[sp3[0],sp3[1],0],[sp3[0]-.04,sp3[0],.02],[sp3[1],vr>S/2+.5&&S/2-sp3[1]<.085?S/2/* [seams] out to the plot's line, as the kerb across the forecourt there */:sp3[1]+.04,.02]].forEach(([p,r,h])=>"),
 ],
 'lanecolour': [
  ("...(sp.wk||[]).filter(w=>w[5]).map(w=>[w[0],w[1],w[2],1])", "...(sp.wk||[]).filter(w=>w[5]).map(w=>[w[0],w[1],w[2],1,w[4]/* [seams] its colour */])"),
  ("KC.get(q).push({s,a0:Math.min(...e),a1:Math.max(...e),h:sp3[2]})", "KC.get(q).push({s,a0:Math.min(...e),a1:Math.max(...e),h:sp3[2],col:sp3[4]})"),
  ("a1:Math.max(m(p),m(r)),h,lv:1}))", "a1:Math.max(m(p),m(r)),h,lv:1,col:'#dcdcd8'/* [seams] the landmark's kerbs' colour */}))"),
  (".map(k=>[Math.max(-.5,k.a0),Math.min(.5,k.a1),k.h??.012,k.lv])", ".map(k=>[Math.max(-.5,k.a0),Math.min(.5,k.a1),k.h??.012,k.lv,k.col])"),
  ("if(h)seg(a,b,h,'#d2d2cd');p=b})", "if(h){/* [seams] a lowered piece that continues a landmark's kerb or walk is drawn in that piece's own colour */const k=cs.find(k=>k[0]<=a&&k[1]>=b);seg(a,b,h,k&&k[4]||'#d2d2cd',!!(k&&k[4]))}p=b})"),
  ("seg=(a,b,h,col)=>{if(b-a<.004)return;", "seg=(a,b,h,col,raw)=>{if(b-a<.004)return;"),
  ("pvC(col),cut)};", "raw?col:pvC(col),cut)};"),
 ],
 'drivejoint': [
  ("ge.rotateX(-Math.PI/2);add(ge,asph,0,.02,0,{roughness:.9},false)});",
   "ge.rotateX(-Math.PI/2);/* [seams] where a wedge runs on from it the asphalt has no end face at the plot's edge (the two tops share that edge; a face under it showed as a dark line across the lane) */const Q=ge.attributes.position.array,K=[];for(let k=0;k<Q.length;k+=9)if(FD===null||[2,5,8].some(e=>Math.abs(Q[k+e]-PE)>1e-5))K.push(...Q.subarray(k,k+9));const gq=new THREE.BufferGeometry();gq.setAttribute('position',new THREE.Float32BufferAttribute(K,3));gq.computeVertexNormals();add(gq,asph,0,.02,0,{roughness:.9},false)});"),
  ("ge.setIndex([0,3,2,0,2,1,4,0,1,4,1,5,4,5,2,4,2,3,4,3,0,5,1,2]);",
   "ge.setIndex([0,3,2,0,2,1,4,5,2,4,2,3,4,3,0,5,1,2])/* [seams] no back face: the wedge's top runs on from the asphalt's */;"),
 ],
 'jog': [
  ("B(.04,.02,PE+.26,kb,.72,.02,(PE-.26)/2);if(FD)B(.04,.02,FD,kb,.94,.02,PZ+FD/2);",
   "B(.04,.02,PE+.26,kb,.72,.02,(PE-.26)/2);if(FD)B(.08,.02,FD,kb,.96,.02,PZ+FD/2)/* [seams] 8 cm wide, out to the plot's line: its lawn-side edge runs on straight from the floor slab's */;"),
 ],
}
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
ap.add_argument('--part', action='append', choices=sorted(PARTS))
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
for p in (a.part or sorted(PARTS)):
    for o, n in PARTS[p]:
        if t.count(o) != 1:
            sys.exit('%s: anchor x%d: %s' % (p, t.count(o), o[:60]))
        t = t.replace(o, n)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
