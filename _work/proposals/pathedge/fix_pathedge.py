#!/usr/bin/env python3
"""[pathedge] 「中途半端」: 見晴らし公園 (and the big zoo) is walked to by a gravel footpath over the lawn (ZPATH, the [zoo2] runs). Its timber edging was
laid only from one path-width (3.6 m) inside each end of a run to one path-width short of the other end: that kept it out of the square where two runs meet
at a turn, but it was done at every end. So a straight path showed a short length of timber in its middle only (one 3 m piece and a 40 cm block, stopping
well short of the gate and of the flight of steps), and a path with a turn showed none at all.

--variant 1  はしからはしまで: the timber runs the whole way on both sides. Each end stops where the path stops (4 mm short of its bed; 6 mm short of a step,
             a cheek, a coping or the pavement in its way, as before; just short of the top step of a flight down; at the paved-out landing above a wall
             flight). At a turn the two runs' timbers make the corner: the outer one runs round the corner, the inner ones butt 4 mm apart, nothing crosses
             the mouth of the other run. Pieces of about 3 m, of equal length along a side (no short end block). The winter snow banks follow the timber.
--variant 2  なくす: no timber (and no snow bank) along these footpaths at all, as the paths with a turn already were.
The landmark park's own path (lgDraw) already has its timber from end to end: unchanged by either. No random draw is added, removed or reordered.
usage: fix_pathedge.py --variant 1|2 --src IN (--check | -o OUT)   (never writes inside /home/user/name-town/)"""
import argparse, os, sys

# the ZPATH runs' call of wayP (both variants)
CALL_OLD = ("      RS.forEach(([sx,sz,X,y,Z,dx],k)=>{const lx=dx===undefined?sx>sz:dx===1/* [lookoutedge] (later_list 396) along the way it runs, even where it is shorter than wide */,La=(lx?sx:sz)/2,wa=(lx?sz:sx)/2,Wr=(u,v)=>lx?[X+v,Z+u]:[X+u,Z+v],E=zooEnds(Wr,wa,La,y),[a,b]=E(0),[ea,eb]=E(.005),[ka,kb]=E(.035),\n"
            "          b0=Math.max(-La,a+.0025),b1=Math.min(La,b-.0025),e0=Math.max(-La+w,ea+.006),e1=Math.min(La-w,eb-.006);if(b1-b0>=.002)wayP(Wr,-wa,wa,b0,b1,e0,e1,y,.012,'#dedad2','zoo',0x2f0+k,Math.max(e0,ka+.006),Math.min(e1,kb-.006))})}")
CALL_1 = ("      RS.forEach(([sx,sz,X,y,Z,dx,t0,t1],k)=>{const lx=dx===undefined?sx>sz:dx===1/* [lookoutedge] (later_list 396) along the way it runs, even where it is shorter than wide */,La=(lx?sx:sz)/2,wa=(lx?sz:sx)/2,Wr=(u,v)=>lx?[X+v,Z+u]:[X+u,Z+v],E=zooEnds(Wr,wa,La,y),[a,b]=E(0),[ea,eb]=E(.005),[ka,kb]=E(.035),\n"
          "          b0=Math.max(-La,a+.0025),b1=Math.min(La,b-.0025),/* [pathedge] the timber along each side, from end to end (t0, t1: how far in from the run's ends; the paved-out pieces have none) */sd=[0,1].map(i=>t0?[Math.max(-La+t0[i],ea+.006),Math.min(La-t1[i],eb-.006)]:[0,0]);"
          "if(b1-b0>=.002)wayP(Wr,-wa,wa,b0,b1,0,0,y,.012,'#dedad2','zoo',0x2f0+k,ka+.006,kb-.006,sd)})}")
CALL_2 = ("      RS.forEach(([sx,sz,X,y,Z,dx],k)=>{const lx=dx===undefined?sx>sz:dx===1/* [lookoutedge] (later_list 396) along the way it runs, even where it is shorter than wide */,La=(lx?sx:sz)/2,wa=(lx?sz:sx)/2,Wr=(u,v)=>lx?[X+v,Z+u]:[X+u,Z+v],[a,b]=zooEnds(Wr,wa,La,y)(0),\n"
          "          b0=Math.max(-La,a+.0025),b1=Math.min(La,b-.0025);if(b1-b0>=.002)wayP(Wr,-wa,wa,b0,b1,0,0,y,.012,'#dedad2','zoo',0x2f0+k)})}")
NOTE_OLD = "Its paving (wayP): the park paths' decomposed granite with a timber edging, each run stopping short of a flight's foot or a wall's coping in its way (zooEnds) */\n    yield;if(ZPATH.length){"
NOTE_1 = ("Its paving (wayP): the park paths' decomposed granite with a timber edging, each run stopping short of a flight's foot or a wall's coping in its way (zooEnds).\n"
          "       [pathedge] The timber runs the whole way along both sides: each run carries, for its two ends, how far in from the bed's end the timber of its two sides stops\n"
          "       (4 mm; 14 mm at the top of a flight down, so it stays off the top step; at the paved-out landing above the wall flight, where the paving widens). At a turn the run that\n"
          "       comes in covers the square: its timber on the side the other run leaves by stops 8 mm before that run's mouth, its outer one a timber's width and 4 mm before its end;\n"
          "       the run that leaves starts its inner timber 2 mm inside the square and carries its outer one back across the first run's end to the outer corner */\n"
          "    yield;if(ZPATH.length){")
NOTE_2 = "Its paving (wayP): the park paths' decomposed granite, each run stopping short of a flight's foot or a wall's coping in its way (zooEnds); [pathedge] no timber edging along it (none could run through a turn) */\n    yield;if(ZPATH.length){"

# variant 1: the runs carry their ends
S1_OLD = "s1=end==null?(fout?.149:eg(x)):end>.05?.5-NOTD+.0015:.54,\n"
S1_NEW = ("s1=end==null?(fout?.149:eg(x)):end>.05?.5-NOTD+.0015:.54,ul=end>.05&&stairAt(c,x[0],x[1])?.ul,\n"
          "          /* [pathedge] the timber's ends at the run's two ends, for its two sides ([-u side, +u side]) */EW=PK7.tsuchi[4],g0=!gate&&!fin&&lsAt(c,e[0],e[1])?.014:.004,g1=ul?s1-w/2+.004:end==null&&!fout&&lsAt(c,x[0],x[1])?.014:.004,\n")
RUN_OLD = "run=([a,b],p0,p1)=>{if(p1-p0<.002)return;const m=(p0+p1)/2,r=[a?p1-p0:w,a?w:p1-p0,x0+a*m,ty,z0+b*m,a?1:0/* [lookoutedge] the way it runs */],L=RS[RS.length-1],k=a?0:1,K=a?2:4,P=a?4:2;"
RUN_NEW = "run=([a,b],p0,p1,t0,t1)=>{if(p1-p0<.002)return;const m=(p0+p1)/2,r=[a?p1-p0:w,a?w:p1-p0,x0+a*m,ty,z0+b*m,a?1:0/* [lookoutedge] the way it runs */,...(a+b>0?[t0,t1]:[t1,t0])/* [pathedge] its low and its high end */],L=RS[RS.length-1],k=a?0:1,K=a?2:4,P=a?4:2;"
MRG_OLD = ("{const lo=Math.min(L[K]-L[k]/2,r[K]-r[k]/2),hi=Math.max(L[K]+L[k]/2,r[K]+r[k]/2);L[k]=hi-lo;L[K]=(lo+hi)/2}else RS.push(r)};\n"
           "        if(e[0]===-x[0]&&e[1]===-x[1])run(x,-s0,s1);else{run(e,-w/2,s0);run(x,w/2,s1)}")
MRG_NEW = ("{const lo=Math.min(L[K]-L[k]/2,r[K]-r[k]/2),hi=Math.max(L[K]+L[k]/2,r[K]+r[k]/2);/* [pathedge] the joined slab ends as its outer piece does */if(r[K]<L[K])L[6]=r[6];else L[7]=r[7];L[k]=hi-lo;L[K]=(lo+hi)/2}else RS.push(r)};\n"
           "        if(e[0]===-x[0]&&e[1]===-x[1])run(x,-s0,s1,[g0,g0],[g1,g1]);else{/* [pathedge] the turn: which side of each run the other lies on */const so=(e[0]?x[1]:x[0])>0,si=(x[0]?e[1]:e[0])>0;\n"
           "          run(e,-w/2,s0,so?[EW+.004,w+.008]:[w+.008,EW+.004],[g0,g0]);run(x,w/2,s1,si?[-w-.004,-.002]:[-.002,-w-.004],[g1,g1])}")
UL_OLD = "const ul=end>.05&&stairAt(c,x[0],x[1])?.ul;if(ul){const [a,b]=x,tx=b?1:0,tz=a?1:0,p0=w/2+.0005,"
UL_NEW = "if(ul){const [a,b]=x,tx=b?1:0,tz=a?1:0,p0=w/2+.0005,"
# variant 1: wayP takes the edging's run for each side
W1_OLD = "wayP=(W,u0,u1,v0,v1,e0,e1,y,h,c,lm,seed,k0=e0,k1=e1)=>{const k=PV7[lm]||'ilb',"
W1_NEW = "wayP=(W,u0,u1,v0,v1,e0,e1,y,h,c,lm,seed,k0=e0,k1=e1,sd)=>{const SD=sd||[[e0,e1],[e0,e1]]/* [pathedge] where the edging runs along u0's side and along u1's: e0..e1, or as given (sd: then in pieces of equal length, about .3) */,k=PV7[lm]||'ilb',"
W2_OLD = "const ed=e1-e0>.05;if(ed)[[u0-.004,u0+ew],[u1-ew,u1+.004]].forEach(([a,b])=>{for(let v=e0;v<e1-.01;){const l=Math.min(el(),e1-v);st(a,b,v,"
W2_NEW = "[[u0-.004,u0+ew],[u1-ew,u1+.004]].forEach(([a,b],i)=>{const [s0,s1]=SD[i];if(s1-s0>.05)for(let v=s0;v<s1-.01;){const l=Math.min(sd?(s1-s0)/Math.max(1,Math.round((s1-s0)/.3)):el(),s1-v);st(a,b,v,"
W3_OLD = ("if(winter&&ed&&k1-k0>.08){const B=[];[u0+ew/2,u1-ew/2].forEach(uc=>{const L=k1-k0,b=new THREE.CapsuleGeometry(.04,Math.max(.001,L-.08),4,8);if(alZ)b.rotateX(Math.PI/2);else b.rotateZ(Math.PI/2);b.scale(1,.5,1);\n"
          "          const [X,Z]=W(uc,(k0+k1)/2);B.push(b.translate(X,y+h+.004,Z))});const bk=new THREE.Mesh(BGU.mergeGeometries(B,false),new THREE.MeshStandardMaterial({color:'#f2f5f9',roughness:1}));bk.receiveShadow=true;bk.userData.nosnow=1;world.add(bk)}};")
W3_NEW = ("if(winter){const B=[];[u0+ew/2,u1-ew/2].forEach((uc,i)=>{/* [pathedge] each side's bank over its own edging */const p=Math.max(k0,SD[i][0]),r=Math.min(k1,SD[i][1]),L=r-p;if(L<=.08)return;const b=new THREE.CapsuleGeometry(.04,Math.max(.001,L-.08),4,8);if(alZ)b.rotateX(Math.PI/2);else b.rotateZ(Math.PI/2);b.scale(1,.5,1);\n"
          "          const [X,Z]=W(uc,(p+r)/2);B.push(b.translate(X,y+h+.004,Z))});if(B.length){const bk=new THREE.Mesh(BGU.mergeGeometries(B,false),new THREE.MeshStandardMaterial({color:'#f2f5f9',roughness:1}));bk.receiveShadow=true;bk.userData.nosnow=1;world.add(bk)}}};")

EDITS = {1: [(NOTE_OLD, NOTE_1), (S1_OLD, S1_NEW), (RUN_OLD, RUN_NEW), (MRG_OLD, MRG_NEW), (UL_OLD, UL_NEW), (CALL_OLD, CALL_1), (W1_OLD, W1_NEW), (W2_OLD, W2_NEW), (W3_OLD, W3_NEW)],
         2: [(NOTE_OLD, NOTE_2), (CALL_OLD, CALL_2)]}
ap = argparse.ArgumentParser(); ap.add_argument('--src', required=True); ap.add_argument('-o'); ap.add_argument('--check', action='store_true')
ap.add_argument('--variant', type=int, choices=[1, 2], required=True)
a = ap.parse_args()
t = open(a.src, encoding='utf-8').read()
for old, new in EDITS[a.variant]:
    if t.count(old) != 1:
        sys.exit('anchor x%d: %s' % (t.count(old), old[:70]))
if a.check:
    print('ok'); sys.exit()
if not a.o or os.path.abspath(a.o).startswith('/home/user/name-town'):
    sys.exit('give -o outside the main folder')
for old, new in EDITS[a.variant]:
    t = t.replace(old, new)
open(a.o, 'w', encoding='utf-8').write(t)
