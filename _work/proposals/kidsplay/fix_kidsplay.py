#!/usr/bin/env python3
"""[kidsplay] 児童公園: children play on the swing and the slide (the user: 「ブランコとすべり台で遊ぶ動きも作って」).

By day (none at night, none while it snows; in winter in coats, knit caps, scarves and mittens) each 児童公園 has
  - a child on the swing seat by the slide, holding the chains, pumping it high (a 2.85 s pendulum up to 29 degrees: legs out and leaning back on the way
    forward, tucked and leaning in on the way back); now and then it lets the swing die down, rests, and pumps it up again; a tap's push takes over for a while;
  - a child going round the slide (about 14 s a round, at real speed): climbs the ladder rung by rung with a hand on each handrail, crosses the platform,
    sits behind the sit-down bar, leans forward under it and shuffles to the chute's start, slides down (2.2 m/s2 on the 38-degree run, slowing on the exit),
    gets off the exit onto its feet, runs back round the slide's open side to the fence, turns, and side-steps behind the ladder to climb again;
  - a parent on the bench, turning a little toward the child on the slide.
Built on the park of fix_park.py --variant 1 (公園案1): the slide's platform, ladder, handrails, rails, sit-down bar and chute, the swing's seats and chains,
and the bench are those it builds (the bench and the seats are found as built, so the bench may stand anywhere).
Stacking order: main -> fix_park.py --variant 1 -> fix_lmpeople.py -> fix_kidsplay.py.
usage: fix_kidsplay.py --check --src IN  |  fix_kidsplay.py --src IN -o OUT   (OUT never under /home/user/name-town)"""
import argparse, os, sys
MAIN = '/home/user/name-town'
KIDS = r'''
    /* [kidsplay] two children play here by day (nobody at night, nobody while it snows): one on the swing by the slide, pumping it high (legs out and leaning back
       on the way forward, tucked and leaning in on the way back), now and then letting it die down for a rest and pumping it up again; the other goes round the slide:
       climbs the ladder with a hand on each handrail, crosses the platform, sits behind the sit-down bar, ducks under it, slides down (gathering speed on the slope,
       slowing on the exit), stands up off the exit, runs back round the slide's open side to the fence, turns and side-steps behind the ladder to climb again.
       A parent sits on the bench watching, turning a little toward the child on the slide. Everything is placed on the slide and swing as built here: the feet on
       the ground, the rungs and the platform, the hands on the handrails, the side rails, the chute's edges and the chains, the body on the chute's bed.
       In winter they wear coats, knit caps, scarves and mittens. Nothing moves while the town comes down, in the still demo or with reduced motion */
    if(T.time!=='夜'&&!(winter&&T.fx.has('snow'))){
      const KR=q,V=new THREE.Vector3(),UP=new THREE.Vector3(0,1,0),sm=THREE.MathUtils.smoothstep,cl=(x,a,b)=>Math.max(a,Math.min(b,x)),lerp=(a,b,k)=>a+(b-a)*k,
        L3=(a,b,k)=>[lerp(a[0],b[0],k),lerp(a[1],b[1],k),lerp(a[2],b[2],k)],
        /* the slide as built above: platform top PT, the ladder from LF to LT (rungs at sevenths of its height), the chute's level start, 38-degree run and level exit */
        SS=.22,ST=-.26,PT=g+.16,LF=ST-.115,LT=ST-.036,LY=PT-.005,YE=g+.025,C1=ST+.06,A38=38*Math.PI/180,C2=C1+(PT-YE)/Math.tan(A38),C3=C2+.045,
        bedY=t=>t<C1?PT:t<C2?PT-(t-C1)*Math.tan(A38):t<=C3?YE:g,
        /* where the hips run down the chute: HO over the bed (mitred at the bends, as the chute is); sitting, the hips rise as the body leans forward so its seat never sinks */
        HO=winter?.0082:.0075,seatY=pt=>Math.max(HO,(winter?.0155:.0148)-.01*Math.cos(pt)),
        HP=(()=>{const P=[[ST+.04,PT],[C1,PT],[C2,YE],[C3,YE]],N=P.slice(1).map((p,i)=>{const dt=p[0]-P[i][0],dy=p[1]-P[i][1],l=Math.hypot(dt,dy);return [-dy/l,dt/l]});
          return P.map((p,i)=>{const a=N[Math.max(0,i-1)],b=N[Math.min(2,i)],k=1+a[0]*b[0]+a[1]*b[1];return [p[0]+HO*(a[0]+b[0])/k,p[1]+HO*(a[1]+b[1])/k]})})(),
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
        /* a part from joint a to joint b; a two-bone limb from A reaching for B (straight, short of it, if out of reach), its middle joint toward P */
        seg=(m,a,b)=>{m.position.set((a[0]+b[0])/2,(a[1]+b[1])/2,(a[2]+b[2])/2);V.set(b[0]-a[0],b[1]-a[1],b[2]-a[2]).normalize();m.quaternion.setFromUnitVectors(UP,V)},
        ik=(A,B,l1,l2,P)=>{let d=[B[0]-A[0],B[1]-A[1],B[2]-A[2]],n=Math.hypot(...d);const mx=l1+l2-1e-5;if(n>mx){d=d.map(v=>v*mx/n);n=mx}n=Math.max(n,1e-5);
          const u=d.map(v=>v/n),x=(l1*l1-l2*l2+n*n)/(2*n),h=Math.sqrt(Math.max(0,l1*l1-x*x)),pu=P[0]*u[0]+P[1]*u[1]+P[2]*u[2],w=[P[0]-pu*u[0],P[1]-pu*u[1],P[2]-pu*u[2]],wl=Math.hypot(...w)||1;
          return [[A[0]+u[0]*x+w[0]/wl*h,A[1]+u[1]*x+w[1]/wl*h,A[2]+u[2]*x+w[2]/wl*h],[A[0]+d[0],A[1]+d[1],A[2]+d[2]]]},
        /* the pose, every point in one frame (x across, y up, z ahead), o the group's own place in it: hips p, facing yaw (0: +z), leaning forward pt;
           ankles an[e], each shoe pitched fp[e] (toes up); hands hd[e]; knees toward kp and elbows toward ep, each with kw/ew of its own side added (e 0 the left, 1 the right) */
        shd=(p,yaw,pt,e)=>{const sy=Math.sin(yaw),cy=Math.cos(yaw),sd=e?-1:1,sp=Math.sin(pt),cp=Math.cos(pt);return [p[0]+cy*sd*.014+sy*(sp*.036-cp*.002),p[1]+cp*.036+sp*.002,p[2]-sy*sd*.014+cy*(sp*.036-cp*.002)]},
        pose=(k,o,p,yaw,pt,an,fp,hd,kp,ep,kw=0,ew=.5)=>{const r=a=>[a[0]-o[0],a[1]-o[1],a[2]-o[2]],sy=Math.sin(yaw),cy=Math.cos(yaw);k.B.position.set(...r(p));k.B.rotation.set(pt,yaw,0);
          for(let e=0;e<2;e++){const sd=e?-1:1,hip=r([p[0]+cy*sd*.0075,p[1],p[2]-sy*sd*.0075]),[kn,a2]=ik(hip,r(an[e]),.0165,.0165,[kp[0]+cy*sd*kw,kp[1],kp[2]-sy*sd*kw]);seg(k.th[e],hip,kn);seg(k.sh[e],kn,a2);
            const c=Math.cos(fp[e]),s=Math.sin(fp[e]);k.ft[e].position.set(a2[0]+sy*(c*.004+s*.002),a2[1]+s*.004-c*.002,a2[2]+cy*(c*.004+s*.002));k.ft[e].rotation.set(-fp[e],yaw,0,'YXZ');
            const sh=r(shd(p,yaw,pt,e)),[el,h2]=ik(sh,r(hd[e]),.014,.013,[ep[0]+cy*sd*ew,ep[1],ep[2]-sy*sd*ew]);seg(k.ua[e],sh,el);seg(k.fa[e],el,h2);k.hn[e].position.set(...h2)}},
        /* the hands with the arms hanging, swung forward by a (radians; the right one the other way) */
        hang=(p,yaw,pt,a=0)=>[0,1].map(e=>{const s=shd(p,yaw,pt,e),sd=e?-1:1,b=a*sd,sy=Math.sin(yaw),cy=Math.cos(yaw);return [s[0]+cy*sd*.004+sy*.024*Math.sin(b),s[1]-.024*Math.cos(b),s[2]-sy*sd*.004+cy*.024*Math.sin(b)]}),
        /* lot (s,y,t) to the world's frame, and a world spot back to (s,t) */
        WP=(s,y,t)=>{const [x,z]=W(s,t);return [x,ty+y,z]},STo=(x,z)=>[fb*(x-x0)-fa*(z-z0),fa*(x-x0)+fb*(z-z0)],
        PK=[],KD={p:[SS,0,-.4]},clock=f=>{let lt=0;return t=>{const dt=lt&&t>lt?Math.min(.1,(t-lt)/1000):0;lt=t;if(dt)f(dt)}};
      /* ---- the swing: of this park's two seats (the last two built) the one on the slide's side; the child sits on it holding the chains ---- */
      {let sw=null,bs=-1e9;for(let i=world.children.length-1,n=0;i>=0&&n<2;i--){const o=world.children[i],c=o.children[0];if(!c||c.userData.swing!==2)continue;n++;const s=STo(o.position.x,o.position.z)[0];if(s>bs){bs=s;sw=c}}
        if(sw){const k=kid(['#e8553f','#f2b632','#5bb974','#e86f9a'][Math.floor(KR()*4)]);sw.add(k.K);
          /* in the seat's frame (x across, z ahead, the bar at 0): the seat's top 19.4 cm down, the chains 2 cm each side; a swing of 2.85 s (about 2 m of chain), at most 29 degrees */
          const Y=.043-.24+.003,W2=2*Math.PI/2.85,A0=.5;let ps=0,tf=1,tk=0;k.K.position.set(0,Y,0);
          const seat=(th,a)=>{/* a: how hard it pumps (0..1); e: legs out (1) or tucked (0); leaning back with the legs out, in with them tucked */
            const e=a>.02?lerp(.35,.5+.5*Math.sin(ps+.5),a):.35+.1*Math.sin(tk*1.7),pt=lerp(.06,-.3,e),p=[0,Y+.0072,.0025],t1=lerp(-.02,.2,e),t2=t1-lerp(1.58,0,e),
              an=[0,1].map(i=>{const x=i?-.0075:.0075;return [x,p[1]+.0165*(Math.sin(t1)+Math.sin(t2)),p[2]+.0165*(Math.cos(t1)+Math.cos(t2))]}),hy=shd(p,0,pt,0)[1]+.01;
            pose(k,[0,Y,0],p,0,pt,an,[t2+1.33,t2+1.33],[[.019,hy,0],[-.019,hy,0]],[0,.3,1],[0,-.3,-1],0,0);sw.rotation.x=th};
          seat(0,0);PK.push(clock(dt=>{tk+=dt;
            /* a tap's push (the reaction's own swing, laid over this one) takes over: the child stops pumping and lets it swing, then slowly pumps it up again */
            tf=cl(tf+(sw.userData.rxw&&sw.userData.rxw.rotationx?-3:.12)*dt,0,1);
            /* 24 s swinging high, 6 s letting it die down, 3 s at rest, 7 s pumping it up again */
            const c=tk%40,a=(c<24?1:c<30?1-sm(c,24,30):c<33?0:sm(c,33,40))*tf;ps+=W2*dt;seat(-A0*a*Math.sin(ps),a)}))}}
      /* ---- the slide: one round of it, in seconds from the foot of the ladder ---- */
      {const k=kid(['#3d8fd8','#ff922b','#8a6fd6','#e8553f'][Math.floor(KR()*4)]);world.add(k.K);
        /* a sole on level v: 0 the ground behind the ladder, 1-6 the rungs (the shoe's middle over the rung), 7 the platform; between levels, in line */
        const LV=v=>v<=0?[g,-.396]:v>=7?[PT,-.287]:[g+(LY-g)*v/7+.003,LF+(LT-LF)*v/7-.004],LVc=v=>{const a=Math.floor(v),A=LV(a),B=LV(Math.min(7,a+1));return [lerp(A[0],B[0],v-a),lerp(A[1],B[1],v-a)]},
          /* the handrails: up from the ground 3.4 cm out each side, a bend at 7.5 cm, then up to the back posts */
          RL=y=>y<=g+.075?-.379:-.379+(y-g-.075)/(PT+.058-g-.075)*.085,
          /* the run back: round the slide's open side and down to the fence, the corners rounded */
          RP=(()=>{let P=[[SS,.042],[.15,.05],[.12,.02],[.12,-.402]];for(let n=0;n<3;n++){const Q=[P[0]];for(let i=0;i<P.length-1;i++)[.25,.75].forEach(f=>Q.push([lerp(P[i][0],P[i+1][0],f),lerp(P[i][1],P[i+1][1],f)]));Q.push(P[P.length-1]);P=Q}
            const D=[0];for(let i=1;i<P.length;i++)D.push(D[i-1]+Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]));return {P,D,L:D[D.length-1]}})(),
          rpAt=d=>{const {P,D}=RP;let i=1;while(i<D.length-1&&D[i]<d)i++;const f=cl((d-D[i-1])/(D[i]-D[i-1]||1),0,1);return [lerp(P[i-1][0],P[i][0],f),lerp(P[i-1][1],P[i][1],f)]},
          rpYaw=d=>{const a=rpAt(Math.max(0,d-.012)),b=rpAt(Math.min(RP.L,d+.012));return Math.atan2(b[0]-a[0],b[1]-a[1])},
          /* the slide down: a push off the level start, the slope at 2.2 m/s2 from 0.5 m/s, the exit slowing to a stop with the hips 4 mm short of its end */
          sv0=.05,sa=.218,sL=(C2-C1)/Math.cos(A38),sT=(-sv0+Math.sqrt(sv0*sv0+2*sa*sL))/sa,sD=C3-.004-C2,sX=2*sD/(sv0+sa*sT),
          /* the run at 1.7 m/s, speeding up and slowing down over 0.3 s at each end */
          RV2=.17,AC=.3,rT=RP.L/RV2+AC,
          PH=[['climb',3.04],['deck',.6],['sit',.5],['duck',1],['wait',.3],['push',.35],['down',sT],['out',sX],['stand',.8],['turn0',.45],['run',rT],['turn1',.55],['side',1]],LP=PH.reduce((a,b)=>a+b[1],0),
          /* a leg lying along the platform or the chute from the hips at (t,y): straight on from the hips' own slope, raised (about the hip) where the bed rises under it,
             in the air past the exit's end; its ankle (the knee bent up a little) */
          lay=(t,y)=>{let A=t<C1-.001||t>C2+.001?0:-A38;const lo=a=>[.0165,.033].some(l=>{const x=t+l*Math.cos(a),fl=x>C3+.002?g:bedY(x);return y+l*Math.sin(a)<fl+.006});
            if(lo(A)){let a=A,b=Math.PI/2;for(let n=0;n<20;n++){const m=(a+b)/2;if(lo(m))a=m;else b=m}A=b}return [t+.031*Math.cos(A),y+.031*Math.sin(A),A]},
          /* the hands: on the side rails' lower bars beside the shoulders, or on the chute's edges (their tops, 2.9 cm out) beside the hips */
          rail=(th,pt)=>[0,1].map(e=>[SS+(e?-1:1)*.032,PT+.035,Math.min(th+.012+.03*Math.sin(pt),-.231)]),
          edge=th=>{const tt=cl(th+.006,ST+.041,C3-.003);return [0,1].map(e=>[SS+(e?-1:1)*.029,bedY(tt)+.022/(tt>C1&&tt<C2?Math.cos(A38):1),tt])},
          feet=(c,yaw,lift=[0,0],fw=[0,0])=>[0,1].map(e=>{const sd=e?-1:1;return [c[0]+Math.cos(yaw)*sd*.0075+Math.sin(yaw)*fw[e],g+.005+lift[e],c[1]-Math.sin(yaw)*sd*.0075+Math.cos(yaw)*fw[e]]}),
          SH=.0355,climbH=y=>{const hy=Math.min(y+.048,PT+.052);return [0,1].map(e=>[SS+(e?-1:1)*.032,hy,RL(hy)])};
        const go=tau=>{let T0=((tau%LP)+LP)%LP,ph=0;while(T0>PH[ph][1]&&ph<PH.length-1){T0-=PH[ph][1];ph++}const nm=PH[ph][0],u=cl(T0/PH[ph][1],0,1),sd=e=>e?-1:1;
          let P,yaw=0,pt=0,an,fp=[0,0],hd,kp=[0,.4,1],ep=[0,-.6,-1],kw=0;
          if(nm==='climb'){/* eight steps, the right foot first: right 1, left 2, right 3, left 4, right 5, left 6, right onto the platform, left beside it; the hands slide up the rails */
            const n=u*8,i=Math.min(7,Math.floor(n)),w=sm(n-i,.1,.9),Q=[[0,0],[0,1],[2,1],[2,3],[4,3],[4,5],[6,5],[6,7],[7,7]],a=Q[i],b=Q[i+1],mv=a[0]!==b[0]?0:1,arc=Math.sin(Math.PI*w),
              so=[0,1].map(e=>{if(e!==mv){const v=LV(a[e]);return [SS+sd(e)*.0075,v[0],v[1]]}const A=LV(a[e]),B=LV(b[e]),top=b[e]===7;return [SS+sd(e)*.0075,lerp(A[0],B[0],sm(w,0,.65))+(top?.006:.004)*arc,lerp(A[1],B[1],sm(w,.35,1))-(top?.01:.014)*arc]}),
              pv=(a[0]+a[1]+(b[0]-a[0]+b[1]-a[1])*w)/2,c=LVc(pv);
            pt=.22*sm(pv,0,1)*(1-sm(pv,6.2,7));P=[SS,Math.min(c[0]+SH-.005*sm(pv,0,1)*(1-sm(pv,6,7)),Math.min(so[0][1],so[1][1])+SH),c[1]-.017*sm(pv,0,1.2)*(1-sm(pv,6.6,7))];
            an=so.map(s=>[s[0],s[1]+.005,s[2]]);hd=climbH(P[1]);kp=[0,.6,1];kw=.8;ep=[0,-.4,-1]}
          else if(nm==='deck'){/* two short steps onto the platform, the hands sliding along its top side rails */
            const ts=lerp(-.287,-.262,sm(u,0,1));P=[SS,PT+SH,ts];an=[0,1].map(e=>[SS+sd(e)*.0075,PT+.005+.006*Math.sin(Math.PI*cl(u*2-e,0,1)),lerp(-.287,-.262,sm(u,e*.5,.5+e*.5))]);
            const R=climbH(PT+SH);hd=[0,1].map(e=>L3(R[e],[SS+sd(e)*.032,PT+.066,ts+.012],sm(u,0,.4)))}
          else if(nm==='stand'){/* off the exit: a push on the edges takes the hips just past its end, then the feet go down onto the ground in front of it and the child stands up over them */
            const h0=hipAt(C3-.004),l=lay(h0[0],h0[1]),w=sm(u,.15,.5),E=edge(h0[0]),a=sm(u,0,.3);P=[SS,lerp(h0[1]+.006*a,g+SH,sm(u,.3,1)),u<.3?lerp(h0[0],C3+.004,a):lerp(C3+.004,.042,sm(u,.3,1))];pt=.35*Math.sin(Math.PI*sm(u,.1,.9));
            an=[0,1].map(e=>[SS+sd(e)*.0075,lerp(l[1],g+.005,w),lerp(l[0],.042,w)]);fp=[lerp(1.3,0,w),lerp(1.3,0,w)];kp=[0,.3,1];
            const H=hang(P,0,pt);hd=[0,1].map(e=>L3(E[e],H[e],sm(u,.25,.6)))}
          else if(nm==='turn0'||nm==='turn1'){/* a turn on the spot in small steps */
            const c=nm==='turn0'?[SS,.042]:RP.P[RP.P.length-1],y0=nm==='turn0'?0:rpYaw(RP.L),dy=Math.atan2(Math.sin((nm==='turn0'?rpYaw(0):0)-y0),Math.cos((nm==='turn0'?rpYaw(0):0)-y0));
            yaw=y0+dy*sm(u,0,1);P=[c[0],g+SH,c[1]];an=feet(c,yaw,[0,1].map(e=>.005*Math.max(0,Math.sin(Math.PI*(u*2-e)))));hd=hang(P,yaw,0);kp=[Math.sin(yaw),.4,Math.cos(yaw)];ep=[-Math.sin(yaw),-.6,-Math.cos(yaw)]}
          else if(nm==='run'){/* running, about four steps a second, the arms swinging against the legs */
            const tt=u*rT,d=tt<AC?RV2*tt*tt/(2*AC):tt>rT-AC?RP.L-RV2*(rT-tt)**2/(2*AC):RV2*(tt-AC/2),c=rpAt(d),A=.018,ph=Math.PI*d/(2*A),en=sm(d,0,.03)*(1-sm(d,RP.L-.03,RP.L));
            yaw=rpYaw(d);const sw=[0,1].map(e=>Math.cos(ph+e*Math.PI));P=[c[0],g+SH-.004*en+.0015*en*Math.abs(Math.sin(ph)),c[1]];pt=.15*en;
            an=feet(c,yaw,sw.map((v,e)=>.009*en*Math.max(0,-Math.sin(ph+e*Math.PI))),sw.map(v=>A*en*v));hd=hang(P,yaw,pt,.9*en*sw[1]);
            hd.forEach(h=>h[1]+=.006*en);kp=[Math.sin(yaw),.3,Math.cos(yaw)];ep=[-Math.sin(yaw),-.4,-Math.cos(yaw)]}
          else if(nm==='side'){/* four side-steps along behind the ladder, facing it: the left foot leads, the right follows */
            const c0=RP.P[RP.P.length-1],n=u*4,i=Math.min(3,Math.floor(n)),f=n-i,w0=sm(f,0,.5),w1=sm(f,.5,1),dx=(SS-c0[0])/4,tz=lerp(c0[1],LV(0)[1],sm(u,0,1));
            P=[lerp(c0[0],SS,sm(u,0,1)),g+SH,tz];an=[[c0[0]+dx*(i+w0)+.0075,g+.005+.005*Math.sin(Math.PI*w0),tz],[c0[0]+dx*(i+w1)-.0075,g+.005+.005*Math.sin(Math.PI*w1),tz]];const H=hang(P,0,0),R=climbH(P[1]);hd=[0,1].map(e=>L3(H[e],R[e],sm(u,.6,1)))}
          else{/* sitting: down on the platform behind the bar; leaning well forward to pass under it and shuffling to the chute's start, then sitting up a little;
              pushing off, down the slope, along the exit. The hips over the platform or the bed, the legs along it */
            let th,hy;
            if(nm==='sit'){const w=sm(u,0,1);th=lerp(-.262,-.28,w);pt=.25*Math.sin(Math.PI*w);hy=lerp(PT+SH,PT+seatY(pt),w)}
            else if(nm==='duck'){th=lerp(-.28,-.212,sm(u,.3,1));pt=u<.3?.95*sm(u,0,.3):lerp(.95,.26,sm(u,.6,1));hy=PT+seatY(pt)}
            else if(nm==='wait'){th=-.212;pt=.26;hy=PT+seatY(pt)}
            else if(nm==='push'){th=lerp(-.212,C1,u*u);pt=lerp(.26,.05,u);hy=PT+seatY(pt)}
            else if(nm==='down'){const x=sv0*u*sT+.5*sa*(u*sT)**2,h=hipAt(C1+x*Math.cos(A38));th=h[0];hy=h[1];pt=lerp(.05,-.1,sm(u,0,.4))}
            else{const h=hipAt(C2+sD*(1-(1-u)**2));th=h[0];hy=h[1];pt=lerp(-.1,0,u)}
            P=[SS,hy,th];const l=lay(th,hy),fl=l[2]+1.3;kp=[0,1,.25];
            if(nm==='sit'){const w=sm(u,0,1);an=[0,1].map(e=>[SS+sd(e)*.0075,lerp(PT+.005,l[1],w),lerp(-.262,l[0],w)]);fp=[w*fl,w*fl];
              const R=rail(th,pt);hd=[0,1].map(e=>L3([SS+sd(e)*.032,PT+.066,-.25],R[e],w))}
            else{an=[0,1].map(e=>[SS+sd(e)*.0075,l[1],l[0]]);fp=[fl,fl];hd=nm==='duck'?rail(th,pt):nm==='wait'?[0,1].map(e=>L3(rail(th,pt)[e],edge(th)[e],sm(u,0,1))):edge(th)}}
          /* placed: the group on the ground under the hips, in the lot's frame; the parts relative to it */
          const o=[P[0],0,P[2]];k.K.position.set(...WP(P[0],0,P[2]));k.K.rotation.y=ry;pose(k,o,P,yaw,pt,an,fp,hd,kp,ep,kw);KD.p=P};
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
# the 児童公園's drawer ends with the bench and returns; the children go in just before that
EDITS = [(";return true}\n  if(u.k==='shed'){", ";\n" + KIDS.strip('\n') + "\n    return true}\n  if(u.k==='shed'){")]
def apply(t):
    for a, b in EDITS:
        n = t.count(a)
        if n != 1:
            sys.exit('anchor x%d: %r' % (n, a[:70]))
        t = t.replace(a, b)
    if t.count('[kidsplay]') != 1:
        sys.exit('[kidsplay] x%d (already applied?)' % t.count('[kidsplay]'))
    return t
if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('--src', required=True); p.add_argument('-o'); p.add_argument('--check', action='store_true')
    a = p.parse_args(); t = open(a.src, encoding='utf8').read()
    for need in ("[parkjoint]", "sw.userData.swing=2", "benchG("):
        if need not in t:
            sys.exit('not the park of fix_park.py --variant 1: %r missing' % need)
    if a.check:
        apply(t); print('check ok:', a.src); sys.exit()
    if not a.o:
        sys.exit('give -o OUT')
    o = os.path.realpath(a.o)
    if o == MAIN or o.startswith(MAIN + '/'):
        sys.exit('refusing: never write under /home/user/name-town')
    open(a.o, 'w', encoding='utf8').write(apply(t)); print('wrote', a.o)
