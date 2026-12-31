#!/usr/bin/env python3
"""[lmpeople] people at the landmarks that had none (user, 12/31: "put people at the lookout park and such places"; then: "people who only stand
are not needed: they may stay still for long, but make them move").
Each landmark lists a few short routes on its own floor (lmWalk: two spots, each with the point to look at from it). Where the street walkers are made,
one figure per route is made with the walkers' own fig() (same body, arms, coat in winter, a straw hat on some summer days; children as the schoolchildren)
and moved by a small routine of its own: it stands 6-20 s at a spot turned to what it looks at (a slow look left and right), turns, walks to the other spot
at a walker's pace with the walkers' leg and arm swing (the swing follows its speed: eased starts and stops, no sliding), and stands again.
It waits rather than step into a street walker. Routes are straight, on one floor, clear of rails, benches, lamps, beds and each other, and off the way in.
Clothes, pauses and paces come from a private stream (rng(T.seed^0x1a9e0)); no stream of the town's gains or loses a draw. A tap gives the person card.
Parts (--part, default all):
  lookout   the wooden deck (the lookout the town builds, LKOPT.v 1): one between the telescope and the middle of the deck, one along each half of the rail
            over the view (the rail ones only where the deck is wide enough)
  fountain  two along the middle paving ring between the benches (left, back), one between that ring and the basin's rim (right); none on the way in
  tower     one each side of the way in at the front of the plaza, one along its right side
  park      two grown-ups on the paved square, two children on the sand (by the slide's foot, in front of the swings)
usage: fix_lmpeople.py (--check | -o OUT) --src IN [--part lookout,fountain,tower,park]"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
ap.add_argument('--part', default='lookout,fountain,tower,park')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
COMMON = [
 ("p.add(b,h);par.add(p);return p};",
  "\n      /* [lmpeople] a visitor's route on this landmark's floor, in par's frame: p the spots [x,z, the point looked at from there (x,z), its floor's height if not y]; kid: a child."
  " The figures are made and moved where the street walkers are (the block marked [lmpeople] there) */"
  "\n      const lmWalk=(par,y,p,kid)=>(par.userData.lmp??=[]).push({y,p,kid});"),
 ("        /* on a morning: three or four schoolchildren in a line, the first one leading */",
  "        /* [lmpeople] the visitors at the landmarks (their routes: lmWalk): each a walker's figure with a routine of its own. m.w: how long it still stands (ms); then it turns to the other spot,"
  " walks there (s: its speed, eased; slower over the last 3 cm; it waits while a street walker is in its next step) and stands 6-20 s, turned to what it looks at with a slow look left and right."
  " Legs and arms swing as the walkers' do, by how fast it goes, and the body rides low with them */"
  "\n        {const q=rng(T.seed^0x1a9e0),V=new THREE.Vector3(),LM=[],RT=[],dif=(a,b)=>Math.atan2(Math.sin(a-b),Math.cos(a-b));world.updateMatrixWorld(true);world.traverse(o=>{if(o.userData.lmp)RT.push(o)});"
  "\n          RT.forEach(o=>o.userData.lmp.forEach(r=>{const at=(x,y,z)=>{world.worldToLocal(o.localToWorld(V.set(x,y,z)));return [V.x,V.y,V.z]},cs=S==='冬'&&!r.kid?CW:CC,"
  "\n              f=fig(cs[Math.floor(q()*cs.length)],r.kid?.56+q()*.06:.76+q()*.08,r.kid?{kid:q()<.5?'#c0392b':'#2b2b30'}:S==='冬'?{coat:['#d84a3a','#f2efe6','#e8c34a','#5a8ac0'][Math.floor(q()*4)]}:S==='夏'&&day&&q()<.35?{hat:1}:{}),"
  "\n              p=r.p.map(s=>[...at(s[0],s[4]??r.y,s[1]),...at(s[2],r.y,s[3])]);f.g.traverse(m=>{if(m.isMesh)m.castShadow=true});"
  "\n            LM.push({...f,p,i:0,x:p[0][0],y:p[0][1],z:p[0][2],w:1000+q()*12000,v:(.1275+q()*.0375)/1000,s:0,ph:0,amp:0,yaw:Math.atan2(p[0][3]-p[0][0],p[0][5]-p[0][2]),lk:q()*6})}));"
  "\n          let lt=0;if(LM.length)anim.push(t=>{const dt=lt?Math.max(0,Math.min(60,t-lt)):0;lt=t;for(const m of LM){const a=m.p[m.i],b=m.p[(m.i+1)%m.p.length],dx=b[0]-m.x,dz=b[2]-m.z,d=Math.hypot(dx,dz);let ty,ts=0;"
  "\n            if(m.w>0){m.w-=dt;if(m.w<=0)m.ph=1/* its first step shows at once */;ty=Math.atan2(a[3]-m.x,a[5]-m.z)+.2*Math.sin(t*.0005+m.lk)}"
  "\n            else if(d<.002){m.i=(m.i+1)%m.p.length;m.x=b[0];m.y=b[1];m.z=b[2];m.w=6000+q()*14000;ty=m.yaw}"
  "\n            else{ty=Math.atan2(dx,dz);const hx=m.x+dx/d*.07,hz=m.z+dz/d*.07;if(Math.abs(dif(ty,m.yaw))<.35&&!P.some(o=>o.g.visible&&Math.abs(o.y-m.y)<.1&&Math.hypot(o.x-hx,o.z-hz)<.11))ts=m.v*Math.min(1,d/.03+.08)}"
  "\n            m.yaw+=dif(ty,m.yaw)*Math.min(1,dt/350);m.s+=(ts-m.s)*Math.min(1,dt/200);"
  "\n            if(m.w<=0){const st=Math.min(d,m.s*dt);m.x+=dx/d*st;m.z+=dz/d*st;m.ph+=st/(.03*m.sc);m.y=b[1]+(a[1]-b[1])*Math.min(1,(d-st)/Math.hypot(b[0]-a[0],b[2]-a[2]))}"
  "\n            m.amp+=(.55*Math.min(1,m.s/m.v)-m.amp)*Math.min(1,dt/120);const g=m.amp*Math.sin(m.ph);m.legs[0].rotation.x=g;m.legs[1].rotation.x=-g;m.arms[0].rotation.x=-g*.8;m.arms[1].rotation.x=g*.8;"
  "\n            m.g.position.set(m.x,m.y-.05*m.sc*(1-Math.cos(g)),m.z);m.g.rotation.y=m.yaw}})}\n")]
P = {
 'lookout': [
  ("(wide?[cx-.27,cx+.27]:[cx]).forEach(x=>bench(x,.5,0,dy));scope(cx,.8,dy);",
   "/* [lmpeople] on the deck: one between the telescope's eyepieces and the deck's middle (3 mm off the plank joint down the middle; between the benches where there are two, short of the bench where there is one),"
   " and where the deck is wide enough one along each half of the rail over the view, 2 cm off it, between 14 cm from the telescope and 13 cm from the side rail (o: its end spot kept off the plank joints, every .24) */"
   "{let o=(dr-dl)/2-.13;if(Math.abs((o+.12)%.24-.12)<.03)o-=.045;lmWalk(vg,dy,[[cx+.003,.715,cx,2],[cx+.003,wide?.42:.6,cx,-2]]);if(o>=.2)[-1,1].forEach(e=>lmWalk(vg,dy,[[cx+e*o,.86,cx+e*o,2],[cx+e*.14,.86,cx+e*.14,2]]))}")],
 'fountain': [
  ("        /* benches, flower beds, lamps, a few strollers */",
   "        /* [lmpeople] the strollers: two along the middle paving ring (top .047) between the benches, on the left and at the back, one on the right between that ring and the basin's rim"
   " (the inner ring, top .049; along a line between its joints); all look at the fountain; nobody on the way in at the front */"
   "\n        {const A=(d,r)=>[Math.cos(d*Math.PI/180)*r,Math.sin(d*Math.PI/180)*r,0,0];lmWalk(g,.047,[A(152,.62),A(186,.62)]);lmWalk(g,.047,[A(287,.62),A(253,.62)]);lmWalk(g,.047,[A(9,.62),[...A(9,.5),.049]])}\n")],
 'tower': [
  ("        lant(-.42,.62);lant(.42,.62);lant(-.55,-.2);lant(.55,-.2);",
   "\n        /* [lmpeople] on the plaza's tiles (top .064), looking up at the tower: one each side of the way in at the front (clear of the lanterns, the corner beds and the legs' footings),"
   " one along the right side between the footing and the bench; every spot between the paving's joint lines */"
   "\n        lmWalk(g,.064,[[-.35,.85,0,0],[-.35,.55,0,0]]);lmWalk(g,.064,[[.35,.55,0,0],[.35,.85,0,0]]);lmWalk(g,.064,[[.55,.65,0,0],[.55,.15,0,0]]);")],
 'park': [
  ("        /* round low-poly trees */",
   "        /* [lmpeople] two grown-ups on the paved square, off the way in and clear of the bench, the lamp and the flower boxes, watching the play areas;"
   " two children on the sand, one by the foot of the slide, one in front of the swings (outside the swinging seat's reach) */"
   "\n        lmWalk(g,GP,[[.38,.25,.38,-1],[.38,-.04,-.46,-.6]]);lmWalk(g,GP,[[.08,.2,-.46,-.6],[.26,.14,.42,-.5]]);lmWalk(g,GS,[[-.28,-.18,-.46,-.6],[-.2,-.38,-.46,-.6]],1);lmWalk(g,GS,[[.14,-.2,.42,-.5],[.34,-.22,.42,-.5]],1);\n")],
}
parts = [p for p in a.part.split(',') if p]
for p in parts:
    if p not in P:
        sys.exit('unknown part %s (have: %s)' % (p, ','.join(P)))
R = [(o, n + o) if o.startswith('        /*') else (o, o + n) for o, n in (COMMON if parts else []) + [x for p in parts for x in P[p]]]
for o, n in R:
    if t.count(o) != 1:
        sys.exit('anchor x%d: %s' % (t.count(o), o[:50]))
    t = t.replace(o, n)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
