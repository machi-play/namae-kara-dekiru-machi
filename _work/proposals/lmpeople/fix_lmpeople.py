#!/usr/bin/env python3
"""[lmpeople] people at the landmarks that had none (user, 12/31: "put people at the lookout park and such places"; then: "people who only stand
are not needed: they may stay still for long, but make them move"; then, of the lookout's steps: "the lookout park's people should be able to come down from here too").
Each landmark gives its visitors' ways on its own floors (lmNet: points, the straight walks between them (a tree), the points one stands at; lmWalk: one visitor
between two spots). Where the street walkers are made, the visitors are made with the walkers' own fig() (same body, arms, coat in winter, a straw hat on some
summer days; children as the schoolchildren) and moved by a small routine of their own: one stands 6-20 s at a spot turned to what it looks at (a slow look left
and right), picks another spot, turns, walks there point by point at a walker's pace with the walkers' leg and arm swing (the swing follows its speed: eased
starts and stops, no sliding), and stands again. A way is taken only while nobody stands on it or is walking it, so two never meet and one at a time is on a
flight of steps; on steps the pace is .7 and the height follows the treads. It waits rather than step into a street walker, and a street walker strolling in a
landmark's grounds keeps 11 cm off the visitors' ways (one test added in stroll(); the walkers' per-frame code is not touched).
Ways are clear of rails, benches, lamps, beds and each other, and off the way in. Clothes, pauses, paces and choices come from a private stream
(rng(T.seed^0x1a9e0)); no stream of the town's gains or loses a draw. A tap gives the person card.
Parts (--part, default all):
  lookout   the wooden deck (the lookout the town builds, LKOPT.v 1) and the paving below, three visitors: on the deck at the telescope and along the rail over
            the view; below in front of the rest house (or beside it), inside the gate, under a tree, beside the steps (those that are free in the park's
            layout); between the two only by the steps. Also where the deck is the short one (the way in passing its end)
  fountain  two along the middle paving ring between the benches (left, back), one between that ring and the basin's rim (right); none on the way in
  tower     one to the left of the way in at the front of the plaza, one along its right side (two: the user found three too many there)
  park      two grown-ups on the paved square, two children on the sand (by the slide's foot, in front of the swings)
usage: fix_lmpeople.py (--check | -o OUT) --src IN [--part lookout,fountain,tower,park]"""
import argparse, os, sys
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
ap.add_argument('--part', default='lookout,fountain,tower,park')
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
COMMON = [
 ("if(s&&s.len>.1){s.p=[w.x,w.z];",
  "if(s&&s.len>.1&&/* [lmpeople] not along or across a way of the landmark's visitors (11 cm off them: the two never meet) */!lmW.some(e=>{for(let k=0;k<s.K;k++)if(sd(s.f[k*3],s.f[k*3+2],...e)<.0121)return true})){s.p=[w.x,w.z];"),
 ("p.add(b,h);par.add(p);return p};",
  "\n      /* [lmpeople] the visitors' ways on a landmark's floors, in par's frame. lmNet: n the points [x, y, z, the point looked at from there (x, z), 1 on a flight of steps], e the straight walks between two of them"
  " (they make a tree: one way from any point to any other), s the points one stands at (the rest are only passed), at where each visitor starts; kid: children. lmWalk: one visitor between two spots p [x, z, looked at (x, z), its floor's height if not y]."
  " The figures are made and moved where the street walkers are (the block marked [lmpeople] there) */"
  "\n      const lmNet=(par,n,e,s,at,kid)=>(par.userData.lmp??=[]).push({n,e,s,at,kid}),lmWalk=(par,y,p,kid)=>lmNet(par,p.map(s=>[s[0],s[4]??y,s[1],s[2],s[3]]),[[0,1]],[0,1],[0],kid);"),
 ("        /* on a morning: three or four schoolchildren in a line, the first one leading */",
  "        /* [lmpeople] the visitors at the landmarks (their ways: lmNet): each a walker's figure with a routine of its own. m.w: how long it still stands (ms), turned to what it looks at with a slow look left and right;"
  " then it picks another spot of its landmark (m.pa: the points on the way there), turns and walks there point by point (s: its speed, eased; slower over the last 3 cm; it waits while a street walker is in its next step) and stands 6-20 s."
  " A way is taken only while nobody stands on it or has it ahead (N.h: who holds each point, from setting out until past it): so two never meet on a way, and one at a time is on a flight of steps; with no way free it looks again in 1.5 s."
  " On steps (both ends marked) it goes at .7 of its pace and its height follows the treads: level on each, and down or up to the next over the 2.5 cm of the lower tread next to the riser (as a foot comes down past the edge, or is lifted to it), so its feet are never inside a tread."
  " Legs and arms swing as the walkers' do, by how fast it goes, and the body rides low with them. lmW: every walk of every way [x, z, x, z]: a street walker strolling in a landmark's grounds keeps 11 cm off them (in stroll) */"
  "\n        const lmW=[];{const q=rng(T.seed^0x1a9e0),V=new THREE.Vector3(),LM=[],RT=[],dif=(a,b)=>Math.atan2(Math.sin(a-b),Math.cos(a-b)),way=(nb,a,b,f)=>{if(a===b)return [];for(const k of nb[a])if(k!==f){const p=way(nb,k,b,a);if(p)return [k,...p]}};"
  "world.updateMatrixWorld(true);world.traverse(o=>{if(o.userData.lmp)RT.push(o)});"
  "\n          RT.forEach(o=>o.userData.lmp.forEach(r=>{const at=(x,y,z)=>{world.worldToLocal(o.localToWorld(V.set(x,y,z)));return [V.x,V.y,V.z]},cs=S==='冬'&&!r.kid?CW:CC,"
  "\n              N={n:r.n.map(s=>[...at(s[0],s[1],s[2]),...at(s[3]??s[0],s[1],s[4]??s[2]),s[5]]),nb:r.n.map((_,i)=>r.e.flatMap(e=>e[0]===i?[e[1]]:e[1]===i?[e[0]]:[])),s:r.s,h:[]};r.e.forEach(([i,j])=>lmW.push([N.n[i][0],N.n[i][2],N.n[j][0],N.n[j][2]]));"
  "\n            r.at.forEach(i=>{const f=fig(cs[Math.floor(q()*cs.length)],r.kid?.56+q()*.06:.76+q()*.08,r.kid?{kid:q()<.5?'#c0392b':'#2b2b30'}:S==='冬'?{coat:['#d84a3a','#f2efe6','#e8c34a','#5a8ac0'][Math.floor(q()*4)]}:S==='夏'&&day&&q()<.35?{hat:1}:{}),"
  "p=N.n[i];f.g.traverse(m=>{if(m.isMesh)m.castShadow=true});"
  "\n              LM.push(N.h[i]={...f,N,i,pa:[],x:p[0],y:p[1],z:p[2],w:1000+q()*12000,v:(.1275+q()*.0375)/1000,s:0,ph:0,amp:0,yaw:Math.atan2(p[3]-p[0],p[5]-p[2]),lk:q()*6})})}));"
  "\n          let lt=0;if(LM.length)anim.push(t=>{const dt=lt?Math.max(0,Math.min(60,t-lt)):0;lt=t;for(const m of LM){const N=m.N,a=N.n[m.i];let b,dx,dz,d=0,ty,ts=0;"
  "\n            if(m.w>0){ty=Math.atan2(a[3]-m.x,a[5]-m.z)+.2*Math.sin(t*.0005+m.lk);if((m.w-=dt)<=0){const c=N.s.filter(k=>k!==m.i).map(k=>way(N.nb,m.i,k)).filter(p=>!p.some(k=>N.h[k]));"
  "\n                if(c.length){m.pa=c[c.length>1?Math.floor(q()*c.length):0];m.pa.forEach(k=>N.h[k]=m);m.ph=1/* its first step shows at once */}else m.w=1500}}"
  "\n            else{b=N.n[m.pa[0]];dx=b[0]-m.x;dz=b[2]-m.z;d=Math.hypot(dx,dz);"
  "\n              if(d<.002){N.h[m.i]=null;m.i=m.pa.shift();m.x=b[0];m.y=b[1];m.z=b[2];d=0;ty=m.yaw;if(!m.pa.length)m.w=6000+q()*14000}"
  "\n              else{ty=Math.atan2(dx,dz);const hx=m.x+dx/d*.07,hz=m.z+dz/d*.07;if(Math.abs(dif(ty,m.yaw))<.35&&!P.some(o=>o.g.visible&&Math.abs(o.y-m.y)<.1&&Math.hypot(o.x-hx,o.z-hz)<.11))ts=m.v*(a[6]&&b[6]?.7:1)*Math.min(1,(m.pa.length>1?1:d/.03)+.08)}}"
  "\n            m.yaw+=dif(ty,m.yaw)*Math.min(1,dt/350);m.s+=(ts-m.s)*Math.min(1,dt/200);"
  "\n            if(d){const st=Math.min(d,m.s*dt);let f=Math.max(0,1-(d-st)/Math.hypot(b[0]-a[0],b[2]-a[2]));if(a[6]&&b[6]){f=Math.max(0,Math.min(1,(f-(b[1]<a[1]?.5:.045))*2.2));f*=f*(3-2*f)}m.x+=dx/d*st;m.z+=dz/d*st;m.ph+=st/(.03*m.sc);m.y=a[1]+(b[1]-a[1])*f}"
  "\n            m.amp+=(.55*Math.min(1,m.s/m.v)-m.amp)*Math.min(1,dt/120);const g=m.amp*Math.sin(m.ph);m.legs[0].rotation.x=g;m.legs[1].rotation.x=-g;m.arms[0].rotation.x=-g*.8;m.arms[1].rotation.x=g*.8;"
  "\n            m.g.position.set(m.x,m.y-.05*m.sc*(1-Math.cos(g)),m.z);m.g.rotation.y=m.yaw}})}\n")]
P = {
 'lookout': [
  ("(wide?[cx-.27,cx+.27]:[cx]).forEach(x=>bench(x,.5,0,dy));scope(cx,.8,dy);",
   "/* [lmpeople] three visitors, on the deck and on the paving below, going between the two by the steps. N a point, J a walk from a to b, S a spot joined to a."
   " On the deck (H: in front of the steps, clear of the benches): at the telescope's eyepieces (3 mm off the plank joint down the middle) and along the rail over the view, 2 cm off it"
   " (o: the end spot, 13 cm from the side rail, kept off the plank joints, every .24); the ways to the rail pass between a bench and the telescope (K), on the short deck round the one bench, by either side."
   " The steps: the deck's edge, each tread's middle, the paving at their foot. Below (G: the paving in front of the steps): in front of the rest house or beside it, inside the gate, under a tree looking up at it, beside the steps looking out:"
   " the first of each that is off the way in from the gate, on the paving short of the deck, 18 cm from a tree's trunk, clear of the lamps and the rest house, and reached from G in a straight line (ln: 25 points along it) clear of all those; the spots before it are 16 cm from that line, and it from theirs */"
   "{const n=[],e=[],s=[],N=(x,y,z,lx,lz,st)=>n.push([x,y,z,lx,lz,st])-1,J=(a,b)=>(e.push([a,b]),b),S=(a,x,z,lx,lz,y=dy)=>s.push(J(a,N(x,y,z,lx,lz)));let o=(dr-dl)/2-.13;if(Math.abs((o+.12)%.24-.12)<.03)o-=.045;"
   "const H=N(cx+.003,dy,wide?.42:.4);if(wide){S(H,cx+.003,.715,cx,2);[-1,1].forEach(d=>{const K=J(H,N(cx+d*.17,dy,.64));S(K,cx+d*.14,.86,cx+d*.14,2);S(K,cx+d*o,.86,cx+d*o,2)})}"
   "else[-1,1].forEach(d=>{const K=J(J(H,N(cx+d*.24,dy,.4)),N(cx+d*.24,dy,.6));if(d>0)S(K,cx+.003,.715,cx,2);S(K,cx+d*o,.86,cx+d*o,2)});"
   "const nd=s.length,G=J([[dy,.0275],[.1,-.0275],[.06,-.0825],[.02,-.1375]].reduce((a,[y,z])=>J(a,N(cx,y,dz0+z,cx,2,1)),H),N(cx,.02,0)),tr=[...corner,...edge],lp=pick([[-.82,.1],[.82,.1]],.06),sd=gu>0?1:-1,gs=[],ln=(x,z)=>Array.from({length:25},(_,k)=>[cx+(x-cx)*k/24,z*k/24]),"
   "ok=(x,z)=>Math.abs(x)<.86&&z>-.86&&z<.13&&!tr.some(([a,b])=>Math.hypot(x-a,z-b)<.18)&&!lp.some(([a,b])=>Math.hypot(x-a,z-b)<.08)&&!(side&&Math.abs(x-side[0])<.29&&Math.abs(z-side[1])<.29);"
   "[side?[[side[0],side[1]+.36],[side[0]-Math.sign(side[0])*.36,side[1]]].map(p=>[...p,...side]):[],[1,-1].map(d=>[...toV(gu-sd*d*.38,.62),cx,.6]),"
   "tr.filter(p=>p[1]<.2).map(([a,b])=>{const l=Math.hypot(a-cx,b);return [a+(cx-a)/l*.22,b-b/l*.22,a,b]}),[-1,1].map(d=>[cx+d*.3,.02,cx+d*.3,2])]"
   ".forEach(c=>{const p=c.find(([x,z])=>clear(x,z,.05)&&Math.hypot(x-cx,z)>.2&&ln(x,z).every(([a,b])=>ok(a,b)&&!gs.some(g=>Math.hypot(a-g[0],b-g[1])<.16))&&!gs.some(g=>ln(g[0],g[1]).some(([a,b])=>Math.hypot(a-x,b-z)<.16)));if(p){gs.push(p);S(G,...p,.02)}});"
   "lmNet(vg,n,e,s,[s[0],s[wide?2:1],s[nd]??s[nd-1]])}")],
 'fountain': [
  ("        /* benches, flower beds, lamps, a few strollers */",
   "        /* [lmpeople] the strollers: two along the middle paving ring (top .047) between the benches, on the left and at the back, one on the right between that ring and the basin's rim"
   " (the inner ring, top .049; along a line between its joints); all look at the fountain; nobody on the way in at the front */"
   "\n        {const A=(d,r)=>[Math.cos(d*Math.PI/180)*r,Math.sin(d*Math.PI/180)*r,0,0];lmWalk(g,.047,[A(152,.62),A(186,.62)]);lmWalk(g,.047,[A(287,.62),A(253,.62)]);lmWalk(g,.047,[A(9,.62),[...A(9,.5),.049]])}\n")],
 'tower': [
  ("        lant(-.42,.62);lant(.42,.62);lant(-.55,-.2);lant(.55,-.2);",
   "\n        /* [lmpeople] on the plaza's tiles (top .064), looking up at the tower: one to the left of the way in at the front (clear of the lantern, the corner bed and the leg's footing),"
   " one along the right side between the footing and the bench; every spot between the paving's joint lines */"
   "\n        lmWalk(g,.064,[[-.35,.85,0,0],[-.35,.55,0,0]]);lmWalk(g,.064,[[.55,.65,0,0],[.55,.15,0,0]]);")],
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
R = [(o, n) if o.startswith('if(') else (o, n + o) if o.startswith('        /*') else (o, o + n) for o, n in (COMMON if parts else []) + [x for p in parts for x in P[p]]]
for o, n in R:
    if t.count(o) != 1:
        sys.exit('anchor x%d: %s' % (t.count(o), o[:50]))
    t = t.replace(o, n)
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
open(a.o, 'w', encoding='utf-8').write(t)
