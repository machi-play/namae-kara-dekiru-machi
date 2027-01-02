#!/usr/bin/env python3
"""りんご園の実をつむ人の腕 (the arms of the apple orchard's pickers), on top of fix_appletree2.py --variant C.

Before: every visitor's arm was one stick from the shoulder, pointed by vaim, which also stretched it (scale.y) to whatever length the aim had.
A picker's arm on the basket's side was aimed in turn at an apple (.07 to .1 from the shoulder) and down at the basket (.035): it grew to
three times its length and shrank back every pick. Its other arm was built aimed up (.088 long, twice a hanging arm) and never moved again,
and it rose past the brim of the straw hat (.033 from the head's axis at the brim's height, inside its .036). The basket floated by the hip,
held by nothing.

Rebased on [peoplelook] (smooth, rounder people): the arms' parts are capsules and the hand and shoulder balls, shared and smooth as theirs, and the
visitors' legs end in the same rounded foot.

Here every orchard visitor has arms of two rigid parts, an upper arm (.033) and a forearm (.031) with a hand, turned only at the shoulder
and the elbow (vik: two-bone reach, the elbow out, down and back); no part is ever scaled. Each shoulder is a ball (r .008) round the joint,
set .022 from the body's axis so that it is half inside the body: the upper arm's root never leaves it, so the arm stays joined to the body at
every angle (next_week 27, picture 518: with the joint .025 out and no ball the raised arm's root stood clear of the body, a gap and a step).
The body above the hips is a joint of its own (tq),
so a picker can lean in a little from the hips, and from the ankles with its feet kept where they stand. A basket hangs by its handle from
the hand that holds it (the walker's too). A picker reaches only for apples of its tree it can touch with that lean (at most .15 from the
hips, .014 from the ankles) and whose hat then keeps clear of every apple of the tree; the hand goes up to the apple's near side, twists it
off (the apple leaves the tree as before and comes down in the hand), brings it down to the basket, which the other hand lifts in front,
lets it go, and the arm comes back down to its side. Between picks it looks up into the tree for the next one. Each picked apple grows back
5.5 s after it was taken. Tapping a picker still shows its card, which follows it.

The third visitor of a plot, who in autumn carries a basket from one tree to the next and back, only looked round at each tree and walked on. Now it picks
too (with the same reach): at each of its two trees one hand takes an apple on its side of the row, and every stop ends with a pick before it turns to go
(one in each stay, two in a stay of 14.5 s or more). Where its hand reaches none, the tree gets one hanging there, as the pickers' side has (drawn from a
stream of its own, rng(o.sd+n*31+8); no draw of the town's is added, removed or moved). A tree with nothing in its reach it does not walk to (it stays and
picks at the other); with nothing at either it carries no basket. An apple belongs to the one figure that picks it (a.by), and a picker that has to change
its place keeps out of the walker's stops and of the other pickers' places.

The harvest basket on the ground of the plots without the stand was a solid block with five apples lying on its top; four of them lay low enough to count as
flat on the ground in the town's making and were there from the start, while the fifth, higher, came down alone from the sky. It is a hollow basket now (a
wall with an inside and a floor, as the hand basket), the apples in it, the top one above the rim, and one made thing: it comes down whole.

  --variant 1  つんでかごへ: one hand picks (the one with the nearest apple within reach), the other holds the basket; a pause of 2 to 3.5 s.
  --variant 2  ときどき持ちかえ: as 1, but now and then (about one pick in three) it passes the basket to the picking hand in front of it
               and picks with the other hand; pauses of 2.5 to 7.5 s, and during the longer ones it looks round further.

usage: fix_pickarm.py --check [--src IN] | --variant 1|2 [--src IN] -o OUT    (never writes into /home/user/name-town/)
IN: the output of fix_appletree2.py --variant C (the merge49 chain), or main (fix_appletree2 --variant C is applied first, with what it
applies before it)."""
import argparse, os, sys
sys.path.insert(0, '/home/user/proposals/applewalk')
import fix_appletree2  # noqa: E402

MAIN = '/home/user/name-town/index.html'
MAIN_DIR = os.path.dirname(MAIN)


def rep(t, a, b):
    n = t.count(a)
    if n != 1:
        sys.exit('anchor x%d: %s' % (n, a[:90]))
    return t.replace(a, b)


def js(s):
    """one line of JS from the readable source below (indentation and line breaks dropped)"""
    return ''.join(x.strip() for x in s.strip().split('\n'))


# the helpers: vaim (an arm aimed and stretched) gives way to vik (two rigid parts reaching a point)
HELP = ("vaim=(m,[a,b,d])=>{const l=Math.hypot(a,b,d);m.quaternion.setFromUnitVectors(VY,VD.set(a,b,d).divideScalar(l));m.scale.y=l},",
        js("""
/* [pickarm] vik(A,d,pl,tw): the arm A (A.u its upper arm from the shoulder, A.el its forearm from the elbow, lengths A.L, both along +y) reaches
 d from its shoulder (in the shoulder's frame), its elbow bent toward pl, the forearm turned tw about itself; never longer than it is.
 Returns the hand's place (shared, use at once) */
VE=new THREE.Vector3(),VH=new THREE.Vector3(),VQ=new THREE.Quaternion(),VT=new THREE.Quaternion(),VAP=new THREE.Vector3(),
/* VPL(e): where the elbow of the arm on side e bends: out, down and back */
VPL=e=>new THREE.Vector3(e*.8,-.5,-.55),
vik=(A,d,pl,tw=0)=>{const [L0,L1]=A.L,l=Math.min(L0+L1-.0005,Math.max(.012,d.length())),u=VD.copy(d).normalize(),a=(L0*L0-L1*L1+l*l)/(2*l),h=Math.sqrt(Math.max(0,L0*L0-a*a));
VE.copy(pl).addScaledVector(u,-pl.dot(u)).normalize().multiplyScalar(h).addScaledVector(u,a);VH.copy(u).multiplyScalar(l);
A.u.quaternion.setFromUnitVectors(VY,VD.copy(VE).divideScalar(L0));VQ.setFromUnitVectors(VY,VD.copy(VH).sub(VE).divideScalar(L1));
A.el.quaternion.copy(A.u.quaternion).invert().multiply(VQ).multiply(VT.setFromAxisAngle(VY,tw));return VH},"""))

NOTE = (" the hips, the shoulders and the neck are joints (lg, sh with the arms am, hd); its feet at its origin */",
        " the hips, the shoulders and the neck are joints (lg, sh with the arms am, hd); its feet at its origin. [pickarm] the body above the hips is a"
        " joint too (tq, holding the head and the shoulders); an arm is an upper arm and a forearm with a hand, of fixed lengths (vik); a basket"
        " (bk) hangs by its handle from a hand, its origin where the hand grips it */")

JOINT = ("J=(px,py,pz)=>{const j=new THREE.Group();j.position.set(px,py,pz);g.add(j);return j};",
         "J=(px,py,pz,par=g)=>{const j=new THREE.Group();j.position.set(px,py,pz);par.add(j);return j};")

TORSO = ("M(pG('vb',()=>new THREE.CylinderGeometry(.019,.024,.066,10)),col,0,.081,0);const hd=J(0,.114,0);",
         "const tq=J(0,.052,0);M(pG('vb',()=>new THREE.CylinderGeometry(.019,.024,.066,10)),col,0,.029,0,tq);const hd=J(0,.062,0,tq);")

# [peoplelook] gave the town's people a rounded foot at the end of each leg; the orchard's visitors get the same (the leg's colour, one geometry with the leg)
FEET = ("M(pG('vl',()=>new THREE.CylinderGeometry(.008,.009,.052,8)),'#4a4540',0,-.026,0,j);",
        "M(pG('vl',()=>BGU.mergeGeometries([new THREE.CylinderGeometry(.008,.009,.052,8),pFoot(.0092,.009,.0112,.004,-.026,.052)])),'#4a4540',0,-.026,0,j);")

ARMS = ("const sh=[-1,1].map(e=>J(e*.021,.105,0)),am=sh.map((j,i)=>{const m=M(pG('va',()=>new THREE.CylinderGeometry(.005,.0065,1.04,7).translate(0,.5,0)),col,0,0,0,j),e=i*2-1;vaim(m,opt.reach?[e*.009,.08,.035]:[e*.009,-.043,.012]);return m});",
        js("""
/* the shoulder: a ball round the joint, half inside the body; the upper arm's root (r .006) stays inside it (r .008) at every angle, so no gap or step
 opens between the arm and the body however the arm is raised. The arm's two parts are round (capsules, as the town's people's arms: the elbow a ball where they meet), the hand a ball;
 each shape is made once and shared (pG), shaded smooth as the rest of the figure */
const sh=[-1,1].map(e=>{const j=J(e*.022,.0535,0,tq);M(pG('vs',()=>new THREE.SphereGeometry(.008,10,7)),col,0,0,0,j);return j}),am=sh.map((j,i)=>{const A={L:[.033,.031],u:J(0,0,0,j)};A.el=J(0,A.L[0],0,A.u);
M(pG('vu',()=>new THREE.CapsuleGeometry(.006,A.L[0],2,8).translate(0,A.L[0]/2,0)),col,0,0,0,A.u);M(pG('vf',()=>new THREE.CapsuleGeometry(.0052,A.L[1]-.004,2,8).translate(0,A.L[1]/2-.002,0)),col,0,0,0,A.el);
M(pG('vn',()=>new THREE.SphereGeometry(.0062,10,7)),'#f1c9a5',0,A.L[1],0,A.el);return A}),
/* the arms hang a little bent by the sides; the basket's hand (+x) holds it by the handle */
rest=i=>vik(am[i],VAP.set((i*2-1)*.015,-.054,i&&opt.bk?.017:.01),VPL(i*2-1));rest(0);rest(1);"""))

BASKET = ("if(opt.bk){M(new THREE.CylinderGeometry(.022,.016,.022,7),'#b9884c',.036,.055,.016);g.add(aMesh(aG(.011,opt.bk,q()*6.28).translate(.03,.07,.016)));g.add(aMesh(aG(.011,opt.bk,q()*6.28).translate(.043,.069,.02)))}return {g,hd,lg,sh,am}",
          js("""
let bk=null;if(opt.bk){/* the basket (a 30 cm 手かご): its body (open at the top: a wall with an inside and a floor, turned as one shape; the two apples lie on its floor, below the rim), a handle across it front to back, two apples; hung from the +x hand */
bk=J(0,0,0);M(new THREE.LatheGeometry([[0,-.043],[.015,-.043],[.02,-.019],[.0175,-.019],[.0135,-.039],[0,-.039]].map(([x,y])=>new THREE.Vector2(x,y)),8),'#b9884c',0,0,0,bk);M(new THREE.TorusGeometry(.0195,.0017,4,10,Math.PI).rotateY(Math.PI/2),'#9a6d38',0,-.019,0,bk);
bk.add(aMesh(aG(.0085,opt.bk,q()*6.28).translate(-.006,-.0305,.004)));bk.add(aMesh(aG(.0085,opt.bk,q()*6.28).translate(.006,-.0305,-.004)));
tq.updateMatrix();bk.position.copy(sh[1].position).add(VH).applyMatrix4(tq.matrix).y-=.004}return {g,hd,lg,sh,am,tq,bk}"""))

# the note on the helpers loses vaim
HELP_NOTE = ("vE(x): 0 to 1, eased; vaim(m,d): the arm m (a unit along y from its shoulder) reaches d from the shoulder;", "vE(x): 0 to 1, eased;")

# the trees' crown clumps go with their places (CLs[k][2]), so a picker's hat can keep out of the leaves, and the tree's id for the town's making (CLs[k][3])
CLUMPS = ("CL=oc(x,z,GY);CLs.push([x,z]);", "CL=oc(x,z,GY);CLs.push([x,z,CL,RVT]);")

OLD_PICK_HEAD = "if(autumn&&k!==1){/* [appletree] it reaches for the two real apples of its tree nearest its old reach"
OLD_PICK_TAIL = "V.hd.rotation.x=(-.16+.34*e)*(1-gl)-.02*gl;V.hd.rotation.y=sg*(n%2?.32:-.32)*gl})}"

PICK = """
const PK=autumn?(()=>{/* [pickarm] what a figure needs to pick an apple: V standing at a place beside a tree and facing ry, set by st(x,z,ry,n) (as built: where it stands, at its tree) */
let RY=ry,CLt=CLs[ti][2]||[],APt=AP[ti]||[];const TP=4.8,B0=V.g.position.clone(),V3=(x=0,y=0,z=0)=>new THREE.Vector3(x,y,z),
TM=new THREE.Matrix4(),IM=new THREE.Matrix4(),HM=new THREE.Matrix4(),WV=V3(),
st=(x,z,y,n)=>{B0.x=x;B0.z=z;V.g.rotation.y=RY=y;CLt=CLs[n][2]||[];APt=AP[n]||[]},
/* pose(a,s,px,py): leaning a from the hips and s forward from the ankles (both feet stay put, the legs slope back), the head pitched px (up < 0)
 and turned py; returns the town <- body matrix */
pose=(a,s,px,py)=>{const th=Math.asin(Math.min(.3,s/.052));V.g.position.set(B0.x+Math.sin(RY)*s,B0.y-.052*(1-Math.cos(th)),B0.z+Math.cos(RY)*s);
V.lg.forEach(l=>l.rotation.x=th);V.tq.rotation.x=a;V.hd.rotation.x=px;V.hd.rotation.y=py;V.g.updateMatrix();V.tq.updateMatrix();V.hd.updateMatrix();return TM.multiplyMatrices(V.g.matrix,V.tq.matrix)},
/* hand i to P (body frame); gp, wp: a town point in the body frame, and back */vik2=(i,P,tw=0)=>{WV.copy(P).applyMatrix4(IM.copy(V.tq.matrix).invert()).sub(V.sh[i].position);return vik(V.am[i],WV,VPL(i*2-1),tw)},
gp=P=>P.clone().applyMatrix4(IM.copy(V.g.matrix).invert()),wp=P=>P.clone().applyMatrix4(V.g.matrix),
/* look(P): the head's pitch and turn toward the town point P (body pose TM) */
look=P=>{WV.copy(P).applyMatrix4(IM.copy(TM).invert()).sub(VAP.set(0,.085,0));return [Math.max(-.6,Math.min(.5,-Math.atan2(WV.y,Math.hypot(WV.x,WV.z)))),Math.max(-.75,Math.min(.75,Math.atan2(WV.x,WV.z)))]},
/* the straw hat's outline (head frame: its brim at .034, apex .056) and how far it keeps from the tree's apples and leaves */
HS=[...Array(14)].map((_,i)=>V3(Math.sin(i*.4488)*.036,.034,Math.cos(i*.4488)*.036)).concat([...Array(7)].map((_,i)=>V3(Math.sin(i*.8976)*.018,.045,Math.cos(i*.8976)*.018)),[V3(0,.056,0)]),
hatIn=(Q=APt.map(a=>[a.p,a.r]),lv=CLt)=>{HM.multiplyMatrices(TM,V.hd.matrix);let m=1e9;HS.forEach(h=>{WV.copy(h).applyMatrix4(HM);Q.forEach(([p,r])=>{m=Math.min(m,WV.distanceTo(p)-r)});lv.forEach(c=>{m=Math.min(m,sdF(c[5],WV))})});return m},
/* fit(a,i): the least lean with which hand i touches apple a (the hand .9 of the apple's radius short of its centre) and the hat, looking at it,
 keeps .003 clear of every apple, and goes no more than .003 further into the leaves than standing up straight (some stand with the crown down to their hat); the arm, reaching it, keeps .002 clear of the hat and the head, and out of the body (a six-sided prism, r .024 to .019); null if none */
fit=(a,i)=>{pose(0,0,0,0);const h0=Math.min(0,hatIn([]))-.003;for(const [ln,s] of [[0,0],[.05,0],[.05,.008],[.1,.008],[.1,.014],[.15,.014]]){pose(ln,s,0,0);pose(ln,s,...look(a.p));
const S=V.sh[i].position.clone().applyMatrix4(TM),T=a.p.clone().sub(S),d=T.length()-.9*a.r;T.setLength(d).add(S);
if(d>V.am[i].L[0]+V.am[i].L[1]-.002||hatIn(undefined,[])<.003||hatIn([])<h0)continue;vik2(i,gp(T));const E=VE.clone().add(V.sh[i].position).applyMatrix4(TM),Hc=V3(0,.023,0).applyMatrix4(HM),AS=[...Array(15)].map((_,k)=>k<5?S.clone().lerp(E,.6+k*.1):E.clone().lerp(T,(k-5)/9));
IM.copy(TM).invert();if(AS.every(p=>{const b=p.clone().applyMatrix4(IM),f=Math.atan2(b.x,b.z),m=((f%%1.0472)+1.0472)%%1.0472-.5236;return p.distanceTo(Hc)>=.0305&&(b.y>.07||Math.hypot(b.x,b.z)>=(.024-.005*b.y/.066)*.866/Math.cos(m)+.0065)})&&hatIn(AS.map(p=>[p,.0065]),[])>=.002)return {a,i,ln,s,T,e:d+ln*.1+s,m:null}}return null},
/* tg(ok): for each hand the two apples easiest to reach from here, of those no other figure picks (by) and ok lets through */
tg=(ok=()=>true)=>[0,1].map(i=>APt.filter(a=>(!a.by||a.by===V)&&ok(a)).map(a=>fit(a,i)).filter(Boolean).sort((x,y)=>x.e-y.e).slice(0,2)),
/* hold(x): the apple of the reach x is this figure's to pick from now on, and no other's; the apple it brings down, in that hand */
hold=x=>{if(!x.m){x.a.by=V;x.m=aMesh(aG(x.a.r,x.a.c,x.a.y));x.m.position.y=V.am[x.i].L[1]+.004+x.a.r*.6;x.m.visible=false;V.am[x.i].el.add(x.m)}return x},
/* places in the body's own frame (feet at the origin, facing +z): the hand at its side, the basket held at the side, lifted in front, the hand over it,
 the basket in the middle as it is passed */
R=e=>V3(e*.04,.049,.01),BS=e=>V3(e*.04,.051,.017),BF=e=>V3(e*.004,.074,.043),DP=e=>V3(e*.008,.072,.041),BC=V3(0,.09,.047),UP=V3(0,.004,0),
bz=(a,c,b,u)=>a.clone().multiplyScalar((1-u)*(1-u)).addScaledVector(c,2*u*(1-u)).addScaledVector(b,u*u),
/* hands(hp,HP,tw,BK,GO): the hand hp at HP (turned tw), the other holding the basket's handle (GO from its middle) with the basket at BK; the body as last posed */
hands=(hp,HP,tw,BK,GO=V3())=>{vik2(1-hp,UP.clone().add(GO).add(BK));V.bk.position.copy(V.sh[1-hp].position).add(VH).applyMatrix4(V.tq.matrix).sub(UP).sub(GO);vik2(hp,HP,tw)},
/* rest(hp): standing or walking upright, the hand hp at its side, the basket at the other */
rest=hp=>{V.tq.updateMatrix();hands(hp,R(hp*2-1),0,BS(1-hp*2))},
/* pick(x,ts): ts seconds into the pick x (TP long): the hand goes up to the apple (1.3), twists it off (the apple leaves the tree at 1.85 and is in the hand), brings it
 down over the basket the other hand lifts in front (3.4), lets it go (3.6) and comes back to its side. Returns what the eyes follow (a town point) and how much */
pick=(x,ts)=>{const ep=x.i*2-1,f=vE(ts/1.1)*(1-vE((ts-2)/1.1));pose(x.ln*f,x.s*f,0,0);
const Tg=gp(x.T),Tp=Tg.clone().add(V3(0,-.006*vE((ts-1.7)/.4),0)),dp=DP(ep).add(V3(0,-.003*Math.sin(Math.PI*Math.min(1,Math.max(0,(ts-3.4)/.4))),0));
hands(x.i,ts<1.3?bz(R(ep),V3(ep*.03,.085,.065),Tg,vE(ts/1.3)):ts<2.1?Tp:ts<3.4?bz(Tp,V3(ep*.05,.115,.075),DP(ep),vE((ts-2.1)/1.3)):ts<3.8?dp:bz(DP(ep),V3(ep*.04,.07,.04),R(ep),vE((ts-3.8)/1)),
1.1*vE((ts-1.3)/.45)*(1-vE((ts-2.1)/1.2)),bz(BS(-ep),V3(-ep*.034,.07,.05),BF(-ep),vE((ts-2.3)/1)*(1-vE((ts-3.8)/.9))));x.m.visible=ts>1.85&&ts<3.6;
return [x.a.p.clone().lerp(wp(BF(-ep)),vE((ts-2.4)/.8)),vE(ts/.7)*(1-vE((ts-3.9)/1))]},
/* grown(QS,T): QS the picks of a round T long, each [when its apple leaves the tree, the apple]; gives (u,el): the apples as they are at u of the round, el seconds
 after the figure began (a pick before that has not been): each one picked is gone from the tree, and grows back from 4 s after, over 1.5 s */
grown=(QS,T)=>{const AU=[...new Set(QS.map(p=>p[1]))];return (u,el)=>AU.forEach(a=>{let g=1e9;QS.forEach(([q,b])=>{const d=((u-q)%%T+T)%%T;if(b===a&&d<=el&&d<g)g=d});aSc(a,g===1e9?1:vE((g-4)/1.5))})};
return {TP,V3,st,pose,wp,look,tg,hold,R,BS,BC,UP,bz,hands,rest,pick,grown}})():null;
if(PK&&k!==1){/* [pickarm %(tag)s] %(what)s */
const {TP,V3,st,pose,wp,look,tg,hold,R,BS,BC,UP,bz,hands,pick,grown}=PK,SW=%(sw)s;
/* a picker that can reach no apple from where it stands (that side of its tree bare) would only stand and look: it goes round the trunk, at the same distance
 and facing it, to the nearest place with an apple in reach (a little to either side first, then the tree's other side); if its tree has none anywhere,
 it goes to the nearest tree of the plot that has one and that no other visitor starts at; if there is none at all it stays. It keeps out of the places where
 the walker stops (its side of its two trees, .13 round) and where another picker stands (.08) */
let TG=tg(),at=[vx,vz,ry,ti];if(!(TG[0].length+TG[1].length)){const [tx0,tz0]=CLs[ti],R0=Math.hypot(vx-tx0,vz-tz0),a0=Math.atan2(vx-tx0,vz-tz0),
busy=new Set([...Array(nV)].map((_,n)=>((n*2+ord)%%CLs.length)^(n>>1))),ok=()=>TG[0].length+TG[1].length,[wx,wz]=DW(0,.17),
NO=PS.concat([0,1].map(e=>{const c=CLs[((2+ord)%%CLs.length)^e];return [c[0]+wx,c[1]+wz,.13]})),
ord2=CLs.map((_,n)=>n).filter(n=>n===ti||!busy.has(n)&&CLs[n]).sort((a,b)=>Math.hypot(CLs[a][0]-tx0,CLs[a][1]-tz0)-Math.hypot(CLs[b][0]-tx0,CLs[b][1]-tz0));
out:for(const n of ord2)for(const da of n===ti?[.5,-.5,1,-1,Math.PI,Math.PI+.5,Math.PI-.5]:[0,Math.PI,.5,-.5,Math.PI+.5,Math.PI-.5]){
const c=[CLs[n][0]+Math.sin(a0+da)*R0,CLs[n][1]+Math.cos(a0+da)*R0,a0+da+Math.PI,n];if(NO.some(([x,z,d])=>Math.hypot(c[0]-x,c[1]-z)<d))continue;st(...c);TG=tg();if(ok()){at=c;break out}}
st(...at)}PS.push([at[0],at[1],.08]);
/* the round: twelve picks (each: its hand h, the apple x, its start t, whether the basket is passed first, the pause w after it), then again;
 the first pick passes the basket if the round ends with the other hand picking, so each round starts as the last one ended */
const h0=TG[1].length&&(!TG[0].length||TG[1][0].e<=TG[0][0].e)?1:0,CY=[],LP=new Map(),w0=1+r()*4;
if(TG[0].length+TG[1].length){let h=h0;const SQ=[];for(let n=0;n<12;n++){const sw=%(swr)s;if(sw)h=1-h;SQ.push([h,sw])}SQ[0][1]=h!==h0;
let t=w0;SQ.forEach(([h,sw])=>{const x=TG[h].reduce((b,f)=>(LP.get(f.a)??-1e9)<(LP.get(b.a)??-1e9)?f:b),w=%(w)s;CY.push({h,x:hold(x),t,sw,w});LP.set(x.a,t+(sw?SW:0)+1.85);t+=(sw?SW:0)+TP+w})}
const T=CY.length?CY[CY.length-1].t+(CY[CY.length-1].sw?SW:0)+TP+CY[CY.length-1].w-w0:1,GR=grown(CY.map(c=>[c.t+(c.sw?SW:0)+1.85,c.x.a]),T),
hS=CY.length&&CY[0].sw?1-h0:h0/* the picking hand before the first pick */,
/* the head as it looks round the tree for the next apple: up into the leaves, slowly from side to side */
scan=u=>[-.26-.08*Math.sin(u*.9),sg*%(scan)s*Math.tanh(2*Math.sin(2*Math.PI*u/%(scp)s))/Math.tanh(2)];
/* F(s): the figure s seconds after it stood up whole; as built it is already at F(0) */const F=s=>{const u=CY.length&&s>=w0?w0+(s-w0)%%T:-1,c=u<0?null:CY.reduce((b,x)=>x.t<=u?x:b,CY[0]),t=c?u-c.t:0,ts=c&&c.sw?t-SW:t;
let lk=null,lw=0;CY.forEach(z=>z.x.m.visible=false);
if(c&&ts<0){/* passing the basket: the holder lifts it to the middle, the picking hand takes the handle beside its hand, carries it to its own side,
 and the other hand goes down to its side */const ho=c.h,hn=1-ho,a1=vE(t),a2=vE((t-1.4)/1);lk=wp(BC);lw=vE(t/.6)*(1-vE((t-2)/.6));pose(0,0,0,0);
if(t<1.4)hands(hn,bz(R(hn*2-1),V3(hn*.09-.045,.075,.05),V3(0,0,.005).add(BC).add(UP),a1),0,bz(BS(ho*2-1),V3(ho*.068-.034,.075,.052),BC,a1),V3(0,0,-.005*a1));
else hands(ho,bz(V3(0,0,-.005).add(BC).add(UP),V3(ho*.09-.045,.075,.05),R(ho*2-1),a2),0,bz(BC,V3(hn*.068-.034,.075,.052),BS(hn*2-1),a2),V3(0,0,.005*(1-a2)))}
else if(c)[lk,lw]=pick(c.x,ts);else{pose(0,0,0,0);PK.rest(hS)}
GR(u,s-w0);const sc=scan(s),lq=lk?look(lk):sc;V.hd.rotation.x=sc[0]+(lq[0]-sc[0])*lw;V.hd.rotation.y=sc[1]+(lq[1]-sc[1])*lw};F(0);vgo(V.g,F)}"""

# the pickers' places in a plot, kept so that no two stand in one
PLACES = ("const WK=[]/* [applewalk 案2] points along the walkers' lanes */,", "const WK=[]/* [applewalk 案2] points along the walkers' lanes */,PS=[]/* [pickarm] where the pickers stand (x, z, how far to keep off) */,")

# the walker: in autumn it carries a basket between two trees. It only looked round at each and walked on; now it picks at each
WALK_PLAN = ("B=[N2[0]+dx,N2[1]+dz],[nx,nz]=DW(0,k%2?-.06:.06),len=",
             js("""
B=[N2[0]+dx,N2[1]+dz],/* [pickarm] in autumn the walker picks too: at each of its two trees one hand (HP: the one that reaches an apple at more of them as they are; the basket is
 in the other, and the free arm is the one that swings) takes an apple on its own side of the row (.06 or more out from it) that no picker takes, and every stop ends with a pick. Where none
 is in reach from its place, the tree gets one there (a little to that hand's side), hanging under the leaves as those on the pickers' side do (its draws from a stream of its own; part of the tree
 for the town's making). A tree where it still reaches none it does not walk to: it stays at the other one; with none at either it carries no basket, a visitor
 strolling as in the other seasons. WX: its stops (the place, the apples) */
WS=PK?[[A,ti],[B,ti^1]].map(([S,n])=>{const c=[S[0],S[1],ry,n],[tx,tz]=CLs[n],X=()=>{PK.st(...c);return PK.tg(a=>DW(a.p.x-tx,a.p.z-tz)[1]>.06)};return {c,n,X,x:X()}}):[],
HP=WS.filter(w=>w.x[1].length).length>WS.filter(w=>w.x[0].length).length?1:0,
HA=Math.sign(DW(Math.cos(ry),-Math.sin(ry))[0])*(HP*2-1)/* that hand's side along the row */,
WX=WS.map(({c,n,X,x})=>{const [tx,tz,CL,id]=CLs[n],al=DW(c[0]-tx,c[1]-tz)[0],Q=rng(o.sd+n*31+8),r0=RVT;RVT=id;
for(const d of [.025,.04,.01,.055]){if(x[HP].length)break;fruitOn(CL,[['p',al+HA*d,.108,-1]],FC,.016,tx,tz,Q,AP[n]);x=X()}RVT=r0;return x[HP].length&&[c,x[HP].map(PK.hold)]}).filter(Boolean),one=WX.length===1;
if(PK){if(one)[A,B].forEach(S=>S.splice(0,2,WX[0][0][0],WX[0][0][1]));if(WX.length){PK.st(...WX[0][0]);PK.pose(0,0,0,0);PK.rest(HP)}else V.bk.visible=false}
const [nx,nz]=DW(0,k%2?-.06:.06),len="""))
# its way between the two trees swings in toward the row halfway; in autumn it keeps to the lane for longer at each end (the swing squared), so its head passes clear
# of the apples it picks (.108 to .118 out from the row, up to .06 along from where it stands)
WALK_PATH = ("at=f=>[A[0]+(B[0]-A[0])*f+nx*Math.sin(Math.PI*f),A[1]+(B[1]-A[1])*f+nz*Math.sin(Math.PI*f)]",
             "sw=f=>Math.sin(Math.PI*f)**(PK?2:1),at=f=>[A[0]+(B[0]-A[0])*f+nx*sw(f),A[1]+(B[1]-A[1])*f+nz*sw(f)]")
WALK_SWING = ("V.sh[0].rotation.x=-.6*th;if(!autumn)V.sh[1].rotation.x=.6*th;", "V.sh[HP].rotation.x=(HP?.6:-.6)*th;if(!autumn)V.sh[1].rotation.x=.6*th;")
# the apples of a tree can be added to later (H), from another stream (Q), and a hanging one can be on the other side of the row (a slot's fourth entry -1)
FRUIT1 = ("const fruitOn=(CL,SL,cols,r,tx,tz)=>{const U=new THREE.Vector3(),O=new THREE.Vector3(),H=[],V3=", "const fruitOn=(CL,SL,cols,r,tx,tz,Q=q,H=[])=>{const U=new THREE.Vector3(),O=new THREE.Vector3(),V3=")
FRUIT2 = ("const [kd,A,B]=SL[f]||[],cl=CL[f%CL.length],a0=q()*6.28,e0=q(),yw=q()*6.28;", "const [kd,A,B,sd=1]=SL[f]||[],cl=CL[f%CL.length],a0=Q()*6.28,e0=Q(),yw=Q()*6.28;")
FRUIT3 = ("DW(A+.008*(e0-.5),-B-.01*a0/6.28+.01*t)", "DW(A+.008*(e0-.5),sd*(-B-.01*a0/6.28+.01*t))")
WALK_TIME = ("vgo(V.g,s=>{const u=(s-w0+P)%P,t1=Tt+Tw,t2=t1+Tt+Sb,t3=t2+Tt,t4=t3+Tw;let f=0,y=ry,d=0;",
             js("""
/* [pickarm] the picks: in each stay one, ending .8 s before it turns to go, and in a stay of 14.5 s or more another 7.4 s before that one; with one stop only, it stays
 there (the stay at its own tree, over and over). It begins 6.5 to 8 s before the end of a stay, so before its first walk it picks */
const t1=Tt+Tw,t2=t1+Tt+Sb,t3=t2+Tt,t4=t3+Tw,W0=PK?6+w0/4:w0,WP=[];[[t4+Tt,P],[t1+Tt,t2]].forEach(([a,b],i)=>{if(i<WX.length)for(let j=b-a>=14.5?1:0,n=0;j>=0;j--,n++)WP.push({t:b-.8-PK.TP-j*7.4,x:WX[i][1][n%WX[i][1].length],c:WX[i][0]})});
const GR=WX.length&&PK.grown(WP.map(c=>[c.t+1.85,c.x.a]),one?Sa:P);
vgo(V.g,s=>{const u=one?t4+Tt+(s+Sa-W0)%Sa:(s-W0+P)%P;let f=0,y=ry,d=0;"""))
WALK_PICK = ("V.hd.rotation.x=-(autumn?.08:.28+.06*Math.sin(s*.7))*m;V.hd.rotation.y=sg*(autumn?.4:.34)*w*m})}",
             "V.hd.rotation.x=-(autumn?.08:.28+.06*Math.sin(s*.7))*m;V.hd.rotation.y=sg*(autumn?.4:.34)*w*m;" + js("""
if(GR){const c=WP.find(c=>u>=c.t&&u<c.t+PK.TP),{x:hx,y:hy}=V.hd.rotation;WP.forEach(c=>c.x.m.visible=false);
if(c){PK.st(...c.c);const [lk,lw]=PK.pick(c.x,u-c.t),lq=PK.look(lk);V.hd.rotation.x=hx+(lq[0]-hx)*lw;V.hd.rotation.y=hy+(lq[1]-hy)*lw}else PK.rest(HP);GR(u,s)}})}"""))

# the harvest basket on the ground of the other plots: it was a solid block with the apples lying on its top; four of them lay low enough to count as flat on the
# ground for the town's making (they were there from the start) while the middle one, higher, came down alone from the sky
BASKET_GROUND = ("basket=(x,y0,z,fc)=>{put(new THREE.CylinderGeometry(.05,.038,.035,8).translate(x,y0+.0175,z),'#b9884c');for(let k=0;k<5;k++){const a=k*1.26;apple(x+Math.cos(a)*.024*(k?1:0),y0+.035+(k?.007:.016),z+Math.sin(a)*.024*(k?1:0),.017,fc)}};",
                 js("""
/* [pickarm] hollow, as the pickers' hand basket: a wall 3 mm thick with an inside and a floor, turned as one shape, open at the top; four apples on its floor and one
 resting on them, its top above the rim. One made thing for the town's making: it comes down whole, its apples in it */
basket=(x,y0,z,fc)=>rvAs(RVOB,()=>{put(new THREE.LatheGeometry([[0,0],[.038,0],[.05,.038],[.047,.038],[.036,.006],[0,.006]].map(([a,b])=>new THREE.Vector2(a,b)),16).translate(x,y0,z),'#b9884c');
for(let k=0;k<5;k++){const a=k*1.5708+.7854,d=k?.0228:0;apple(x+Math.cos(a)*d,y0+(k?.0196:.0385),z+Math.sin(a)*d,.016,fc)}});"""))

VARIANTS = {
    1: dict(tag='案1', what='つんでかごへ: one hand reaches up, twists an apple off, brings it down to the basket the other hand lifts in front, lets it go,'
            ' and rests a moment looking up into the tree for the next one', sw='0', swr='false', w='2+r()*1.5', scan='.42', scp='5.5'),
    2: dict(tag='案2', what='ときどき持ちかえ: as 案1, but about one pick in three it first passes the basket to the picking hand in front of it and'
            ' picks with the other hand; the pauses are longer and vary, and it looks round further during them', sw='2.6',
            swr='n>0&&TG[1-h].length>0&&r()<.34', w='2.5+r()*5', scan='.62', scp='6.5'),
}


def apply(t, v):
    if '[appletree2' not in t:
        t = fix_appletree2.apply(t, 'C')
    if '[appletree2 C]' not in t:
        sys.exit('needs fix_appletree2 --variant C')
    if '[pickarm' in t:
        sys.exit('already has [pickarm]')
    for a, b in (HELP_NOTE, HELP, NOTE, JOINT, TORSO, FEET, ARMS, BASKET, CLUMPS, PLACES, BASKET_GROUND, FRUIT1, FRUIT2, FRUIT3):
        t = rep(t, a, b)
    i = t.index(OLD_PICK_HEAD)
    if t.count(OLD_PICK_HEAD) != 1 or t.count(OLD_PICK_TAIL) != 1 or t.index(OLD_PICK_TAIL) < i:
        sys.exit('anchor: the picker of [appletree]')
    j = t.index(OLD_PICK_TAIL) + len(OLD_PICK_TAIL)
    t = t[:i] + js(PICK % VARIANTS[v]) + t[j:]
    for a, b in (WALK_PLAN, WALK_PATH, WALK_SWING, WALK_TIME, WALK_PICK):
        t = rep(t, a, b)
    return t


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--src', default=MAIN)
    p.add_argument('--variant', type=int, choices=sorted(VARIANTS))
    p.add_argument('-o')
    p.add_argument('--check', action='store_true')
    a = p.parse_args()
    t = open(a.src, encoding='utf-8').read()
    if a.check:
        for v in sorted(VARIANTS):
            u = apply(t, v)
            assert 'vaim' not in u and '[pickarm 案%d]' % v in u, v
            print('check ok', v)
        return
    if not (a.o and a.variant):
        sys.exit('give --variant 1|2 and -o OUT')
    o = os.path.realpath(a.o)
    if os.path.commonpath([o, os.path.realpath(MAIN_DIR)]) == os.path.realpath(MAIN_DIR):
        sys.exit('refusing: never write into ' + MAIN_DIR)
    open(o, 'w', encoding='utf-8').write(apply(t, a.variant))
    print('wrote', o)


if __name__ == '__main__':
    main()
