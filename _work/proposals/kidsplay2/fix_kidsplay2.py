#!/usr/bin/env python3
"""[kidsplay] 児童公園: children play on the swing and the slide, placed on the park as the body builds it now.

Replaces fix_kidsplay.py (do not stack the two). That patch carried its own copy of the slide's numbers, taken when the slide stood at t -.26;
the body has since moved the slide 60 cm toward the entrance (T=-.2, [B23]), so its child climbed, sat and slid 60 cm behind the real slide, in the air.
Here the park's own code hands its numbers and meshes to the children (KP: the slide's place, platform, rails, ladder foot, rungs, handrails, the chute's
bends and edges; the swing's seats with their boards and chains; the swings' rail; the back fence), so they follow the slide and swing wherever they are built.

By day (none at night, none while it snows; in winter in coats, knit caps, scarves and mittens) each 児童公園 has
  - a child on the swing seat by the slide, sitting on its board, a hand on each chain, pumping it high (a 2.85 s pendulum up to 29 degrees); now and then
    it lets the swing die down, rests, and pumps it up again; a tap's push takes over for a while;
  - a child going round the slide: climbs the ladder rung by rung, leaning in, the hands going up the handrails one after the other (first the one across
    from the stepping foot), the hips rising all the time; crosses the platform, sits behind the sit-down bar,
    leans forward under it and shuffles to the chute's start, slides down (2.2 m/s2 on the run, slowing on the exit), gets off the exit onto its feet,
    and runs back to the ladder: ahead and round in a curve to the middle of the open ground between the slide and the swings' rail, along it, and
    round behind the ladder to its foot, where it puts its hands on the handrails. The run starts from a stand and ends in one (3 m/s2), is slower
    round the curves, the body is turned the way it runs, and each foot stays planted where it landed until it leaves the ground again
    (42 cm steps with a short moment in the air; the foot rolls onto its toes, kicks up behind and swings through; bent arms swing against the legs;
    the body leans with the speed, more while speeding up, back while braking, and into the curves)
    (this replaces the old turn on the spot, run to the fence, turn, side-steps);
  - a parent on the bench, turning a little toward the child on the slide.
Legs and arms (two faults seen on the test page, mended here): a knee always bends to the front of its own leg, never out to the side (climbing, the knees
were pushed 16 mm out each side: bow legs); a foot never comes nearer than 12 mm to its own hip (19 mm running, its toes kept off the ground; it used to pass within 2 mm, and the knee then
jumped to the other side of the leg and back within a frame or two, twice a stride); a limb turns the shortest way from where it pointed the frame before
(placed afresh from straight up, it spun about its own length whenever it passed near straight down, and its flat facets flashed); from rung to rung the foot
goes straight up the ladder's slope (it went up first, past the hip).
No sound, no speech. The colours come from the lot's own generator (q=rng(u.sd), made for this lot and read by nothing after the park), so no draw
of the town's streams is added, removed or reordered. Limit: the turn behind the ladder needs at least 1 m of ground between the ladder's foot and
the back fence (there are 1.15 m now); if the slide were moved nearer the fence than that, the run would touch the fence.
Each anchor must be found exactly once, or the script stops and names it.
--run 1|2|3: how the child runs back (1, the default: steady, 42 cm steps at 1.7 m/s; 2: hurried, 33 cm steps at 1.85 m/s, the arms pumping, leaning more;
3: a small child's pattering dash, 25 cm steps at 1.9 m/s, low quick feet, the hands held out, more bounce). The round's length follows the run's.
usage: fix_kidsplay2.py [--run N] --check --src IN  |  fix_kidsplay2.py [--run N] --src IN -o OUT   (OUT never under /home/user/name-town)"""
import argparse, os, sys
MAIN = '/home/user/name-town'
# --run: top speed, step, foot lift, hip bob, lean, arm swing, hands out (1 the steady run, 2 hurried, 3 a small child's pattering dash)
RUNS = {1: '[.17,.042,.022,.003,.1,.75,0]', 2: '[.185,.033,.019,.0035,.16,1,0]', 3: '[.19,.025,.013,.004,.12,.55,.007]'}
KIDS = r'''
    /* [kidsplay] two children play here by day (nobody at night, nobody while it snows): one on the swing by the slide, pumping it high (legs out and leaning back
       on the way forward, tucked and leaning in on the way back), now and then letting it die down for a rest and pumping it up again; the other goes round the slide:
       climbs the ladder with a hand on each handrail, crosses the platform, sits behind the sit-down bar, ducks under it, slides down (gathering speed on the slope,
       slowing on the exit), stands up off the exit and runs back to the ladder: off ahead, round in a curve to the open ground between the slide and the swings' rail,
       along it, and round behind the ladder to its foot, every step planted where it lands. A parent sits on the bench watching, turning a little toward the child on
       the slide. Everything is placed on the slide and the swing as built above (KP: their own numbers and meshes), so the children move with them if they are moved.
       In winter they wear coats, knit caps, scarves and mittens. Nothing moves while the town comes down, in the still demo or with reduced motion.
       The colours are drawn from this lot's own stream (q), which nothing reads after the park */
    if(T.time!=='夜'&&!(winter&&T.fx.has('snow'))){
      const KR=q,V=new THREE.Vector3(),V0=new THREE.Vector3(),QS=new THREE.Quaternion(),sm=THREE.MathUtils.smoothstep,cl=(x,a,b)=>Math.max(a,Math.min(b,x)),lerp=(a,b,k)=>a+(b-a)*k,
        L3=(a,b,k)=>[lerp(a[0],b[0],k),lerp(a[1],b[1],k),lerp(a[2],b[2],k)],
        /* the slide as built above: the platform's top PT with its rails GH high on posts e4 out, the ladder's foot at LF, the chute's bends CP (its level start from C0 to C1,
           the run down to C2, the level exit to C3) with their mitres CM */
        {S:SS,T:ST,PT,GH,e4,LF,ye:YE,P:CP,M:CM}=KP.sl,C0=CP[0][0],C1=CP[1][0],C2=CP[2][0],C3=CP[3][0],TA=(PT-YE)/(C2-C1),AS=Math.atan(TA),HX=e4-.002,
        bedY=t=>t<C1?PT:t<C2?PT-(t-C1)*TA:t<=C3?YE:g,
        /* where the hips run down the chute: HO over the bed (mitred at the bends, as the chute is); sitting, the hips rise as the body leans forward so its seat never sinks */
        HO=winter?.0082:.0075,seatY=pt=>Math.max(HO,(winter?.0155:.0148)-.01*Math.cos(pt)),HP=CP.map((p,i)=>[p[0]+HO*CM[i][0],p[1]+HO*CM[i][1]]),
        hipAt=t=>{let i=0;while(i<2&&t>HP[i+1][0])i++;const f=(t-HP[i][0])/(HP[i+1][0]-HP[i][0]);return [lerp(HP[i][0],HP[i+1][0],f),lerp(HP[i][1],HP[i+1][1],f)]},
        /* a child about 1.1 m tall (hips 35 cm up standing); its parts are placed each frame in its group's frame */
        kid=col=>{const K=new THREE.Group();K.userData.person=1;const M=(geo,c,p=K)=>{const m=new THREE.Mesh(geo,mat(c));m.castShadow=true;p.add(m);return m},
            cap=(r,l,c,p)=>M(new THREE.CapsuleGeometry(r,l,2,7),c,p),SKIN='#f1c9a5',pa=winter?'#3b4252':mix(col,'#2b2e36',.55),sl=T.season==='夏',
            kc=winter?['#d84a3a','#f2efe6','#3d6fb0','#e8c34a'][Math.floor(KR()*4)]:null,B=new THREE.Group(),two=f=>[f(),f()];B.rotation.order='YXZ';K.add(B);
          cap(winter?.0152:.0145,.022,col,B).position.y=.021;M(SPH(.0175,12,10),SKIN,B).position.y=.055;
          if(winter){M(new THREE.SphereGeometry(.0182,14,6,0,Math.PI*2,0,Math.PI*.5),kc,B).position.y=.057;M(SPH(.005,6,5),kc,B).position.y=.0755;M(new THREE.TorusGeometry(.0108,.0042,5,14).rotateX(Math.PI/2),kc,B).position.y=.04}
          else{const h=M(new THREE.SphereGeometry(.0181,14,8,0,Math.PI*2,0,Math.PI*.56),'#2b2420',B);h.position.y=.0555;h.rotation.x=-.5}
          return {K,B,ua:two(()=>cap(.0039,.014,col)),fa:two(()=>cap(.004,.013,sl?SKIN:col)),hn:two(()=>M(SPH(.0047,8,6),winter?kc:SKIN)),
            th:two(()=>cap(.006,.0165,pa)),sh:two(()=>cap(.0053,.0165,sl?SKIN:pa)),ft:two(()=>M(new THREE.BoxGeometry(.009,.006,.016),winter?'#5a4636':'#f4f4f0'))}},
        /* a part from joint a to joint b: turned the shortest way from where it pointed the frame before, so it never spins about its own length (its flat facets would flash);
           a two-bone limb from A reaching for B (straight, short of it, if out of reach), its middle joint toward P */
        seg=(m,a,b)=>{m.position.set((a[0]+b[0])/2,(a[1]+b[1])/2,(a[2]+b[2])/2);V.set(b[0]-a[0],b[1]-a[1],b[2]-a[2]).normalize();V0.set(0,1,0).applyQuaternion(m.quaternion);m.quaternion.premultiply(QS.setFromUnitVectors(V0,V)).normalize()},
        ik=(A,B,l1,l2,P)=>{let d=[B[0]-A[0],B[1]-A[1],B[2]-A[2]],n=Math.hypot(...d);const mx=l1+l2-1e-5;if(n>mx){d=d.map(v=>v*mx/n);n=mx}n=Math.max(n,1e-5);
          const u=d.map(v=>v/n),x=(l1*l1-l2*l2+n*n)/(2*n),h=Math.sqrt(Math.max(0,l1*l1-x*x)),pu=P[0]*u[0]+P[1]*u[1]+P[2]*u[2],w=[P[0]-pu*u[0],P[1]-pu*u[1],P[2]-pu*u[2]],wl=Math.hypot(...w)||1;
          return [[A[0]+u[0]*x+w[0]/wl*h,A[1]+u[1]*x+w[1]/wl*h,A[2]+u[2]*x+w[2]/wl*h],[A[0]+d[0],A[1]+d[1],A[2]+d[2]]]},
        /* the pose, every point in one frame (x across, y up, z ahead), o the group's own place in it: hips p, facing yaw (0: +z), leaning forward pt;
           ankles an[e], each shoe pitched fp[e] (toes up); hands hd[e]; elbows toward ep with ew of their own side added (e 0 the left, 1 the right).
           A knee bends to the front of its own leg (the leg's line turned a quarter round the body's side axis: ahead of a leg that hangs, over one stretched ahead, under one kicked up behind),
           never out to the side, and whichever way the leg points it has one place only. An ankle that would pass within 12 mm of its hip passes under it instead: a leg folded
           up to the hip has no such place, and its knee would jump from one frame to the next */
        shd=(p,yaw,pt,e)=>{const sy=Math.sin(yaw),cy=Math.cos(yaw),sd=e?-1:1,sp=Math.sin(pt),cp=Math.cos(pt);return [p[0]+cy*sd*.014+sy*(sp*.036-cp*.002),p[1]+cp*.036+sp*.002,p[2]-sy*sd*.014+cy*(sp*.036-cp*.002)]},
        pose=(k,o,p,yaw,pt,an,fp,hd,ep,ew=.5)=>{const r=a=>[a[0]-o[0],a[1]-o[1],a[2]-o[2]],sy=Math.sin(yaw),cy=Math.cos(yaw);k.B.position.set(...r(p));k.B.rotation.set(pt,yaw,0);
          for(let e=0;e<2;e++){const sd=e?-1:1,hip=r([p[0]+cy*sd*.0075,p[1],p[2]-sy*sd*.0075]),A=r(an[e]),dx=A[0]-hip[0],dz=A[2]-hip[2],hh=dx*dx+dz*dz;if(hh<.000144)A[1]=Math.min(A[1],hip[1]-Math.sqrt(.000144-hh));
            const dy=A[1]-hip[1],[kn,a2]=ik(hip,A,.0165,.0165,[-sy*dy,cy*dz+sy*dx,-cy*dy]);seg(k.th[e],hip,kn);seg(k.sh[e],kn,a2);
            const c=Math.cos(fp[e]),s=Math.sin(fp[e]);k.ft[e].position.set(a2[0]+sy*(c*.004+s*.002),a2[1]+s*.004-c*.002,a2[2]+cy*(c*.004+s*.002));k.ft[e].rotation.set(-fp[e],yaw,0,'YXZ');
            const sh=r(shd(p,yaw,pt,e)),[el,h2]=ik(sh,r(hd[e]),.014,.013,[ep[0]+cy*sd*ew,ep[1],ep[2]-sy*sd*ew]);seg(k.ua[e],sh,el);seg(k.fa[e],el,h2);k.hn[e].position.set(...h2)}},
        /* the hands with the arms hanging, swung forward by a (radians; the right one the other way) */
        hang=(p,yaw,pt,a=0)=>[0,1].map(e=>{const s=shd(p,yaw,pt,e),sd=e?-1:1,b=a*sd,sy=Math.sin(yaw),cy=Math.cos(yaw);return [s[0]+cy*sd*.004+sy*.024*Math.sin(b),s[1]-.024*Math.cos(b),s[2]-sy*sd*.004+cy*.024*Math.sin(b)]}),
        /* lot (s,y,t) to the world's frame */
        WP=(s,y,t)=>{const [x,z]=W(s,t);return [x,ty+y,z]},
        /* where the child stands: TS behind the ladder's foot, DB just on the platform, DF at its middle; sits at SB, shuffles under the bar to SF; lands on its feet at TE, past the exit */
        TS=LF-.021,DB=ST-.027,DF=ST-.002,SB=ST-.02,SF=ST+.048,TE=C3+.024,
        PK=[],KD={p:[SS,0,TS]},clock=f=>{let lt=0;return t=>{const dt=lt&&t>lt?Math.min(.1,(t-lt)/1000):0;lt=t;if(dt)f(dt)}};
      /* ---- the swing: of this park's two seats the one on the slide's side; the child sits on its board holding the chains ---- */
      {const st=KP.seats.reduce((a,b)=>b.s>a.s?b:a),sw=st.sw,k=kid(['#e8553f','#f2b632','#5bb974','#e86f9a'][Math.floor(KR()*4)]);sw.add(k.K);
        /* in the seat's frame (x across, z ahead, the pivot at 0): the board's top Y, a hand on each chain CX out; a swing of 2.85 s (about 2 m of chain), at most 29 degrees */
        const Y=st.board.position.y+st.board.geometry.parameters.height/2,CX=Math.abs(st.chain.position.x)-.001,W2=2*Math.PI/2.85,A0=.5;let ps=0,tf=1,tk=0;k.K.position.set(0,Y,0);
        const seat=(th,a)=>{/* a: how hard it pumps (0..1); e: legs out (1) or tucked (0); leaning back with the legs out, in with them tucked */
          const e=a>.02?lerp(.35,.5+.5*Math.sin(ps+.5),a):.35+.1*Math.sin(tk*1.7),pt=lerp(.06,-.3,e),p=[0,Y+.0072,.0025],t1=lerp(-.02,.2,e),t2=t1-lerp(1.58,0,e),
            an=[0,1].map(i=>{const x=i?-.0075:.0075;return [x,p[1]+.0165*(Math.sin(t1)+Math.sin(t2)),p[2]+.0165*(Math.cos(t1)+Math.cos(t2))]}),hy=shd(p,0,pt,0)[1]+.01;
          pose(k,[0,Y,0],p,0,pt,an,[t2+1.33,t2+1.33],[[CX,hy,0],[-CX,hy,0]],[0,-.3,-1],0);sw.rotation.x=th};
        seat(0,0);PK.push(clock(dt=>{tk+=dt;
          /* a tap's push (the reaction's own swing, laid over this one) takes over: the child stops pumping and lets it swing, then slowly pumps it up again */
          tf=cl(tf+(sw.userData.rxw&&sw.userData.rxw.rotationx?-3:.12)*dt,0,1);
          /* 24 s swinging high, 6 s letting it die down, 3 s at rest, 7 s pumping it up again */
          const c=tk%40,a=(c<24?1:c<30?1-sm(c,24,30):c<33?0:sm(c,33,40))*tf;ps+=W2*dt;seat(-A0*a*Math.sin(ps),a)}))}
      /* ---- the slide: one round of it, in seconds from the foot of the ladder ---- */
      {const k=kid(['#3d8fd8','#ff922b','#8a6fd6','#e8553f'][Math.floor(KR()*4)]);world.add(k.K);
        /* a sole on level v: 0 the ground behind the ladder, 1-6 the rungs (the shoe's middle over the rung), 7 the platform; between levels, in line */
        const RG=KP.rungs,LV=v=>v<=0?[g,TS]:v>=7?[PT,DB]:[RG[v-1][0]+.003,RG[v-1][1]-.004],LVc=v=>{const a=Math.floor(v),A=LV(a),B=LV(Math.min(7,a+1));return [lerp(A[0],B[0],v-a),lerp(A[1],B[1],v-a)]},
          /* the handrails: up from the ground to the bend hb, then up to where they run into the back posts ht */
          [hb,ht]=KP.hand,RL=y=>y<=hb[1]?hb[2]:lerp(hb[2],ht[2],(y-hb[1])/(ht[1]-hb[1])),
          /* the run back, as a line on the ground: from the landing 15 cm straight on, round to the left (a half circle) into the open ground between the slide and the swings' rail,
             back along the slide, and round behind the ladder (a half circle that keeps 34 cm from the back fence's line) to come up straight to the standing spot. Its radius is
             the room behind the ladder, at most what puts the way back midway between the slide's posts and the rail. at(d): the spot d along it; tan(d): the way it heads there
             (turning left, so it falls from 0 to -2 pi); k(d): how sharply it bends */
          RP=(()=>{const tc=TS-.014,ta=TE+.015,r=Math.min((SS-e4-KP.railS)/4+e4/2,tc-KP.fenceB-.034),d1=.015,d2=d1+Math.PI*r,d3=d2+ta-tc,d4=d3+Math.PI*r,arc=(c,a)=>[SS-r+r*Math.cos(a),c+r*Math.sin(a)];
            return {L:d4+.014,at:d=>d<=d1?[SS,TE+d]:d<d2?arc(ta,(d-d1)/r):d<=d3?[SS-2*r,ta-(d-d2)]:d<d4?arc(tc,Math.PI+(d-d3)/r):[SS,tc+d-d4],
              tan:d=>d<=d1?0:d<d2?-(d-d1)/r:d<=d3?-Math.PI:d<d4?-Math.PI-(d-d3)/r:-2*Math.PI,k:d=>d>d1&&d<d2||d>d3&&d<d4?1/r:0}})(),
          /* the body turns a little ahead of and behind the line's own turning (over 12 cm each way), so it never starts or stops turning at once */
          rpAt=RP.at,rpYaw=d=>(RP.tan(d-.012)+2*RP.tan(d)+RP.tan(d+.012))/4,
          /* its pace: from a stand up to 1.7 m/s and down to a stand again (3 m/s2), slower round the curves (2.5 m/s2 sideways at most); in 4 mm pieces, the speed at each piece's end and the time to it */
          /* [run] the way it runs: top speed RV2, step SL, how high the swinging foot lifts LFT, how much the hips bob BOB, the lean at a stand-still pace LEAN,
             how far the arms swing ARM (radians) and how much further out than hanging the hands are held at speed AOX */
          [RV2,SL,LFT,BOB,LEAN,ARM,AOX]=/*RUN*/,RS=(()=>{const n=Math.ceil(RP.L/.004),ds=RP.L/n,v=[0],t=[0];for(let i=1;i<n;i++)v.push(Math.min(RV2,Math.sqrt(.25/Math.max(RP.k(i*ds),1e-6)),Math.sqrt(v[i-1]**2+.6*ds)));v.push(0);
            for(let i=n-1;i>0;i--)v[i]=Math.min(v[i],Math.sqrt(v[i+1]**2+.6*ds));for(let i=0;i<n;i++)t.push(t[i]+2*ds/(v[i]+v[i+1]));return {v,t,ds,T:t[n]}})(),
          /* how far along it is at time tt, and how fast */
          runAt=tt=>{const {v,t}=RS;let i=0;while(i<t.length-2&&t[i+1]<tt)i++;const x=cl(tt-t[i],0,t[i+1]-t[i]),a=(v[i+1]-v[i])/(t[i+1]-t[i]);return [i*RS.ds+v[i]*x+a*x*x/2,v[i]+a*x]},
          /* its steps: SL long (the first two and the last two shorter), the right foot first. Step k lands with the hips at D[k], the foot at F[k] a third of a step ahead of them,
             stands until the hips are as far past it, and then both feet are in the air for the last third of the step; the last two land side by side at the standing spot */
          ST2=(()=>{const m=Math.max(1,Math.round(RP.L/SL-2.1)),w=[.35,.7,...Array(m).fill(1),.7,.35],uu=RP.L/(m+2.1),D=[0],F=[0];w.forEach((x,i)=>{D.push(i===w.length-1?RP.L:D[i]+x*uu);F.push(i>w.length-3?RP.L:D[i+1]+.32*x*uu)});return {D,F,n:w.length}})(),
          /* foot e with the hips at d: [how far along the line it is, how far through its swing (0 while it stands), how far through its stand (1 while it swings)] */
          footAt=(e,d)=>{const {D,F,n}=ST2;let k=e?1:2;while(k<=n&&d>=D[k])k+=2;if(k>n)return [RP.L,0,0];const a=k>2?F[k-2]:0,l0=k>2?D[k-2]:0,d0=k>1?l0+.64*(D[k-1]-l0):0;
            if(d<=d0)return [a,0,d0>l0?(d-l0)/(d0-l0):0];const w=(d-d0)/(D[k]-d0);return [lerp(a,F[k],sm(w,0,1)),w,1]},
          /* the hands of a runner: the upper arms swung forward by a (the right one the other way), the forearms bent up by bd, the hands ao out from the shoulders */
          arms=(p,yaw,pt,a,bd,ao)=>[0,1].map(e=>{const s=shd(p,yaw,pt,e),sd=e?-1:1,b=a*sd,f=.014*Math.sin(b)+.0125*Math.sin(b+bd),sy=Math.sin(yaw),cy=Math.cos(yaw);return [s[0]+cy*sd*ao+sy*f,s[1]-.014*Math.cos(b)-.0125*Math.cos(b+bd),s[2]-sy*sd*ao+cy*f]}),
          /* the slide down: a push off the level start, the slope at 2.2 m/s2 from 0.5 m/s, the exit slowing to a stop with the hips 4 mm short of its end */
          sv0=.05,sa=.218,sL=(C2-C1)/Math.cos(AS),sT=(-sv0+Math.sqrt(sv0*sv0+2*sa*sL))/sa,sD=C3-.004-C2,sX=2*sD/(sv0+sa*sT),
          PH=[['climb',3.04],['deck',.6],['sit',.5],['duck',1],['wait',.3],['push',.35],['down',sT],['out',sX],['stand',.8],['run',RS.T],['grab',.45]],LP=PH.reduce((a,b)=>a+b[1],0),
          /* a leg lying along the platform or the chute from the hips at (t,y): lowered (about the hip, at most to the run's slope) until it rests 6 mm over the bed under it,
             so it tips over the start's edge as the hips come to it; level along the exit and in the air past its end; its ankle (the knee bent up a little) */
          lay=(t,y)=>{let A=-AS*(1-sm(t,C2-.02,C2+.001));const lo=a=>[.0165,.033].some(l=>{const x=t+l*Math.cos(a),fl=x>C3+.002?g:bedY(x);return y+l*Math.sin(a)<fl+.006});
            if(lo(A)){let a=A,b=Math.PI/2;for(let n=0;n<20;n++){const m=(a+b)/2;if(lo(m))a=m;else b=m}A=b}return [t+.031*Math.cos(A),y+.031*Math.sin(A),A]},
          /* the hands: on the side rails' lower bars beside the shoulders, or on the tops of the chute's edges beside the hips */
          rail=(th,pt)=>[0,1].map(e=>[SS+(e?-1:1)*HX,PT+GH/2,Math.min(th+.012+.03*Math.sin(pt),ST+.029)]),
          edge=th=>{const tt=cl(th+.006,C0+.001,C3-.003);return [0,1].map(e=>[SS+(e?-1:1)*KP.edge[1],bedY(tt)+KP.edge[0]/(tt>C1&&tt<C2?Math.cos(AS):1),tt])},
          SH=.0355,HH=.04,HZ=.008,PTC=.36,climbH=y=>{const hy=Math.min(y+.048,PT+GH-.018);return [0,1].map(e=>[SS+(e?-1:1)*HX,hy,RL(hy)])};
        const go=tau=>{let T0=((tau%LP)+LP)%LP,ph=0;while(T0>PH[ph][1]&&ph<PH.length-1){T0-=PH[ph][1];ph++}const nm=PH[ph][0],u=cl(T0/PH[ph][1],0,1),sd=e=>e?-1:1;
          let P,yaw=0,pt=0,bank=0,an,fp=[0,0],hd,ep=[0,-.6,-1];
          if(nm==='climb'){/* eight steps, the right foot first: right 1, left 2, right 3, left 4, right 5, left 6, right onto the platform, left beside it. With each foot the other side's hand
              goes up its handrail (off it, up, and on again), then the hand of its own side, one holding while the other moves; the hips rise all the time, faster in the middle of each step, close to the ladder, the body leaning in;
              the knees come up straight ahead, between the stringers */
            const n=u*8,i=Math.min(7,Math.floor(n)),f=n-i,w=sm(f,.1,.9),Q=[[0,0],[0,1],[2,1],[2,3],[4,3],[4,5],[6,5],[6,7],[7,7]],a=Q[i],b=Q[i+1],mv=a[0]!==b[0]?0:1,arc=Math.sin(Math.PI*w),
              so=[0,1].map(e=>{if(e!==mv){const v=LV(a[e]);return [SS+sd(e)*.0075,v[0],v[1]]}const A=LV(a[e]),B=LV(b[e]);
                /* onto the platform: up first, then ahead, over its edge; from rung to rung: straight up the ladder's slope, drawn back 14 mm to pass the rung between */
                return b[e]===7?[SS+sd(e)*.0075,lerp(A[0],B[0],sm(w,0,.65))+.006*arc,lerp(A[1],B[1],sm(w,.35,1))-.01*arc]:[SS+sd(e)*.0075,lerp(A[0],B[0],w)+.004*arc,lerp(A[1],B[1],w)-.014*arc]}),
              lv=j=>(Q[j][0]+Q[j][1])/2,pv=lerp(lv(i),lv(i+1),.5*f+.5*sm(f,0,1)),c=LVc(pv),
              /* where the hands hold after step j: a little over the shoulders as they are then (at most the handrail's top) */
              hold=j=>j<0?g+SH+.048:Math.min(LVc(lv(j+1))[0]+SH+HH,PT+GH-.018);
            pt=PTC*sm(pv,0,1)*(1-sm(pv,6.2,7));P=[SS,Math.min(c[0]+SH-.005*sm(pv,0,1)*(1-sm(pv,6,7)),Math.min(so[0][1],so[1][1])+SH),c[1]-HZ*sm(pv,0,1.2)*(1-sm(pv,6.6,7))];
            an=so.map(s=>[s[0],s[1]+.005,s[2]]);hd=[0,1].map(e=>{const hw=e===mv?sm(f,.5,1):sm(f,.05,.55),y=lerp(hold(i-1),hold(i),hw);return [SS+sd(e)*HX,y,RL(y)-.005*Math.sin(Math.PI*hw)]});ep=[0,-.4,-1]}
          else if(nm==='deck'){/* two short steps onto the platform, the hands sliding along its top side rails */
            const ts=lerp(DB,DF,sm(u,0,1));P=[SS,PT+SH,ts];an=[0,1].map(e=>[SS+sd(e)*.0075,PT+.005+.006*Math.sin(Math.PI*cl(u*2-e,0,1)),lerp(DB,DF,sm(u,e*.5,.5+e*.5))]);
            const R=climbH(PT+SH);hd=[0,1].map(e=>L3(R[e],[SS+sd(e)*HX,PT+GH-.004,ts+.012],sm(u,0,.4)))}
          else if(nm==='stand'){/* off the exit: a push on the edges takes the hips just past its end, then the feet go down onto the ground in front of it and the child stands up over them */
            const h0=hipAt(C3-.004),l=lay(h0[0],h0[1]),w=sm(u,.15,.5),E=edge(h0[0]),a=sm(u,0,.3);P=[SS,lerp(h0[1]+.006*a,g+SH,sm(u,.3,1)),u<.3?lerp(h0[0],C3+.004,a):lerp(C3+.004,TE,sm(u,.3,1))];pt=.35*Math.sin(Math.PI*sm(u,.1,.9));
            an=[0,1].map(e=>[SS+sd(e)*.0075,lerp(l[1],g+.005,w),lerp(l[0],TE,w)]);fp=[lerp(1.3,0,w),lerp(1.3,0,w)];
            const H=hang(P,0,pt);hd=[0,1].map(e=>L3(E[e],H[e],sm(u,.25,.6)))}
          else if(nm==='run'){/* running back: the hips along the line, turned the way it runs, lowest in the middle of each stand and highest in the air; leaning forward with the speed, more
              while it gathers speed and back while it brakes, and into the curves; each foot stays where it landed, rolls up onto its toes, kicks up behind and swings through with the knee lifted;
              the arms bent, swinging against the legs */
            const tt=u*RS.T,[d,v]=runAt(tt),ac=(runAt(tt+.15)[1]-runAt(tt-.15)[1])/.3,c=rpAt(d),en=sm(v,0,.6*RV2),{D}=ST2;let j=1;while(j<ST2.n&&d>=D[j])j++;const us=(d-D[j-1])/(D[j]-D[j-1]);
            yaw=rpYaw(d);P=[c[0],g+SH-.005*en-BOB*en*Math.cos(2*Math.PI*(us-.3)),c[1]];pt=en*(LEAN+.1*v/RV2+.4*ac);bank=.5*v*v*(rpYaw(d-.01)-rpYaw(d+.01))/.02/.98;
            an=[0,1].map(e=>{const [fd,w,st]=footAt(e,d),c2=rpAt(fd),y=rpYaw(fd),ax=c2[0]+Math.cos(y)*sd(e)*.0075,az=c2[1]-Math.sin(y)*sd(e)*.0075,hh=(ax-P[0]-Math.cos(yaw)*sd(e)*.0075)**2+(az-P[2]+Math.sin(yaw)*sd(e)*.0075)**2;fp[e]=-en*(.5*sm(st,.6,1)*(1-sm(w,.5,1))+.6*Math.sin(Math.PI*w)*(1-w));
              /* on its toes the ankle rises just so much that the toe stays on the ground */
              let ay=g+.005+LFT*en*Math.sin(Math.PI*Math.pow(w,.75))+Math.max(0,.012*Math.sin(-fp[e])-.005*(1-Math.cos(fp[e])));
              /* swinging through, the foot passes at least 19 mm under its hip, its toes let down no further than the ground */
              if(hh<.000361){const lo=P[1]-Math.sqrt(.000361-hh);if(lo<ay){ay=lo;fp[e]=Math.max(fp[e],-Math.asin(cl((ay-g-.005)/.012,0,1)))}}
              return [ax,ay,az]});
            hd=arms(P,yaw,pt,-ARM*en*Math.cos(Math.PI*(j-1+us)),.15+1.3*en,.004+AOX*en);ep=[-Math.sin(yaw),-.4,-Math.cos(yaw)]}
          else if(nm==='grab'){/* at the foot of the ladder: a hand up onto each handrail */
            P=[SS,g+SH,TS];an=[0,1].map(e=>[SS+sd(e)*.0075,g+.005,TS]);const H=hang(P,0,0),R=climbH(P[1]);hd=[0,1].map(e=>L3(H[e],R[e],sm(u,0,1)))}
          else{/* sitting: down on the platform behind the bar; leaning well forward to pass under it and shuffling to the chute's start, then sitting up a little;
              pushing off, down the slope, along the exit. The hips over the platform or the bed, the legs along it */
            let th,hy;
            if(nm==='sit'){const w=sm(u,0,1);th=lerp(DF,SB,w);pt=.25*Math.sin(Math.PI*w);hy=lerp(PT+SH,PT+seatY(pt),w)}
            else if(nm==='duck'){th=lerp(SB,SF,sm(u,.3,1));pt=u<.3?.95*sm(u,0,.3):lerp(.95,.26,sm(u,.6,1));hy=PT+seatY(pt)}
            else if(nm==='wait'){th=SF;pt=.26;hy=PT+seatY(pt)}
            else if(nm==='push'){th=lerp(SF,C1,u*u);pt=lerp(.26,.05,u);hy=PT+seatY(pt)}
            else if(nm==='down'){const x=sv0*u*sT+.5*sa*(u*sT)**2,h=hipAt(C1+x*Math.cos(AS));th=h[0];hy=h[1];pt=lerp(.05,-.1,sm(u,0,.4))}
            else{const h=hipAt(C2+sD*(1-(1-u)**2));th=h[0];hy=h[1];pt=lerp(-.1,0,u)}
            P=[SS,hy,th];const l=lay(th,hy),fl=l[2]+1.3;
            if(nm==='sit'){const w=sm(u,0,1);an=[0,1].map(e=>[SS+sd(e)*.0075,lerp(PT+.005,l[1],w),lerp(DF,l[0],w)]);fp=[w*fl,w*fl];
              const R=rail(th,pt);hd=[0,1].map(e=>L3([SS+sd(e)*HX,PT+GH-.004,ST+.01],R[e],w))}
            else{an=[0,1].map(e=>[SS+sd(e)*.0075,l[1],l[0]]);fp=[fl,fl];hd=nm==='duck'?rail(th,pt):nm==='wait'?[0,1].map(e=>L3(rail(th,pt)[e],edge(th)[e],sm(u,0,1))):edge(th)}}
          /* placed: the group on the ground under the hips, in the lot's frame; the parts relative to it */
          const o=[P[0],0,P[2]];k.K.position.set(...WP(P[0],0,P[2]));k.K.rotation.y=ry;pose(k,o,P,yaw,pt,an,fp,hd,ep);k.B.rotation.z=bank;KD.p=P};
        go(0);let clk=0;PK.push(clock(dt=>{clk+=dt;go(clk)}))}
      /* ---- the parent on the bench (the one just built here), sitting as the town's seated people do, turning a little toward the child on the slide ---- */
      {let b=null;for(let i=world.children.length-1;i>=0&&!b;i--)if(world.children[i].userData.bench)b=world.children[i];
        if(b){const col=winter?['#5a6b7d','#7a4a3a','#3d4a5c'][Math.floor(KR()*3)]:['#c9a27a','#6b8fb3','#b5656b','#7aa07a'][Math.floor(KR()*4)],sc=.8,p=new THREE.Group(),r0=b.rotation.y;p.userData.person=1;p.userData.sit=1;
          const yb=b.position.y+.054,lg=mat(mix(col,'#2b2e36',.55)),L=yb-(ty+g)+.012*sc;p.position.set(b.position.x+Math.sin(r0)*.013,yb,b.position.z+Math.cos(r0)*.013);p.rotation.y=r0;
          [-1,1].forEach(e=>{const th=new THREE.Mesh(new THREE.CylinderGeometry(.012*sc,.012*sc,.055*sc,6).rotateX(Math.PI/2),lg);th.position.set(e*.014*sc,.012*sc,.022*sc);const sh=new THREE.Mesh(new THREE.CylinderGeometry(.011*sc,.012*sc,L,6),lg);sh.position.set(e*.014*sc,.012*sc-L/2,.048*sc);th.castShadow=sh.castShadow=true;p.add(th,sh)});
          const bo=new THREE.Mesh(new THREE.CapsuleGeometry(.033*sc,.045*sc,3,8),mat(col));bo.position.set(0,.062*sc,-.004*sc);const h=new THREE.Mesh(SPH(.032*sc,10,8),mat('#f1c9a5'));h.position.set(0,.148*sc,0);bo.castShadow=h.castShadow=true;p.add(bo,h);world.add(p);
          PK.push(clock(dt=>{const [x,,z]=WP(KD.p[0],0,KD.p[2]),a=Math.atan2(x-p.position.x,z-p.position.z),d=Math.atan2(Math.sin(a-r0),Math.cos(a-r0));p.rotation.y+=(r0+cl(d,-.35,.35)-p.rotation.y)*Math.min(1,dt*1.5)}))}}
      anim.push(t=>{if(RV||PRE||!t)return;for(const f of PK)f(t)})}
'''
M = '/* [kidsplay] */'
EDITS = [
    # the park's ground and fence: the record the children read, with the back fence's line
    ("const g=.008,FC='#4c8a5c';\n    const r0f=RVT;RVT=rvNew(RVOB);[.035,.065].forEach(y=>{Bx(.868,.008,.008,0,g+y,-.43,FC,false);",
     "const g=.008,FC='#4c8a5c';/* [kidsplay] what the children below read of the park as it is built: the back fence's line, the swing's seats, the swings' rail, the slide */const KP={fenceB:-.43,seats:[],rungs:[]};\n    const r0f=RVT;RVT=rvNew(RVOB);[.035,.065].forEach(y=>{Bx(.868,.008,.008,0,g+y,-.43,FC,false);"),
    # each swing seat: its group, board and a chain
    ("st.position.y=.043-H;st.receiveShadow=true;sw.add(st)});", "st.position.y=.043-H;st.receiveShadow=true;sw.add(st);" + M + "KP.seats.push({s,sw,board:st,chain:sw.children[0]})});"),
    # the swings' guard rail: its open side
    ("const RC='#e6b422',RF=.01,RS=.01,R0=-.415;", "const RC='#e6b422',RF=.01,RS=.01,R0=-.415;" + M + "KP.railS=RS;"),
    # the ladder's handrails: the bend and the top
    ("rod(hb,[S+e*e4,PT+GH-.012,T-e4],.0035,PC,8);", "{const ht=[S+e*e4,PT+GH-.012,T-e4];rod(hb,ht,.0035,PC,8);" + M + "KP.hand=[hb,ht]}"),
    # the six rungs
    ("for(let k=1;k<7;k++){const f=k/7;rod([S-.025,g+(LY-g)*f,LF+(LT-LF)*f],[S+.025,g+(LY-g)*f,LF+(LT-LF)*f],.003,'#f2c230',5)}",
     "for(let k=1;k<7;k++){const f=k/7;rod([S-.025,g+(LY-g)*f,LF+(LT-LF)*f],[S+.025,g+(LY-g)*f,LF+(LT-LF)*f],.003,'#f2c230',5);" + M + "KP.rungs.push([g+(LY-g)*f,LF+(LT-LF)*f])}"),
    # the chute's edges: how high over the bed, how far out
    ("[-1,1].forEach(e=>nr(pf(.022,.008,.006,S+e*.029),'#e0402f'));", "[-1,1].forEach(e=>nr(pf(.022,.008,.006,S+e*.029),'#e0402f'));" + M + "KP.edge=[.022,.029];"),
    # the slide's own numbers, at the end of its block
    ("[-1,1].forEach(e=>Cy(.004,ye-.006-g,6,S+e*.02,g,t3-.018,PC,false))}", "[-1,1].forEach(e=>Cy(.004,ye-.006-g,6,S+e*.02,g,t3-.018,PC,false));" + M + "KP.sl={S,T,PT,GH,e4,LF,ye,P,M}}"),
    # the 児童公園's drawer ends with the bench and returns; the children go in just before that
    (";return true}\n  if(u.k==='shed'){", ";\n" + KIDS.strip('\n') + "\n    return true}\n  if(u.k==='shed'){"),
]
def apply(t, run=1):
    if '[kidsplay]' in t:
        sys.exit('[kidsplay] is already in the source (fix_kidsplay.py or this patch applied?)')
    for a, b in EDITS:
        n = t.count(a)
        if n != 1:
            sys.exit('anchor x%d: %r' % (n, a[:90]))
        t = t.replace(a, b)
    if t.count('/*RUN*/') != 1:
        sys.exit('/*RUN*/ x%d' % t.count('/*RUN*/'))
    return t.replace('/*RUN*/', RUNS[run])
if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('--src', required=True); p.add_argument('-o'); p.add_argument('--check', action='store_true'); p.add_argument('--run', type=int, choices=[1, 2, 3], default=1)
    a = p.parse_args(); t = open(a.src, encoding='utf8').read()
    if a.check:
        apply(t, a.run); print('ok'); sys.exit()
    if not a.o:
        sys.exit('give -o OUT')
    o = os.path.realpath(a.o)
    if o == MAIN or o.startswith(MAIN + '/'):
        sys.exit('refusing: never write under /home/user/name-town')
    open(a.o, 'w', encoding='utf8').write(apply(t, a.run)); print('wrote', a.o)
