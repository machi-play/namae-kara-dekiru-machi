#!/usr/bin/env python3
"""[lmpeople] people inside the landmarks move as people do there: strollers stop longest before something to look at (the zoo's animals, the arcade's shops), keep apart
and pass each other on the left; plaza people keep near their spot; seated people turn a little, the band sways, the bell ringer strikes now and then holding the rope in its hands;
empty parks/schools/hospitals get visitors who walk out of a house door along the pavement and in, and back; arcade shoppers come and go through either gate; children ride the
park's swing; no visitors at the zoo/farm at night and early morning, nor at a school at night.
usage: fix_lmpeople.py [--check] [--src IN] [-o OUT]   (default src: /home/user/name-town/index.html)"""
import sys, os, argparse, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser()
ap.add_argument('--src', default='/home/user/name-town/index.html')
ap.add_argument('-o', '--out', default=os.path.join(HERE, 'pk', 'b1.html'))
ap.add_argument('--check', action='store_true')
a = ap.parse_args()
s = open(a.src, encoding='utf-8').read()
MODULE = r'''    /* [lmpeople] the people in the landmarks move as people do there. Whoever stands in a landmark's lot (a stroller, a visitor, a shopper, a traveller, a worker) walks slowly about
       the very ground they stand on (their own paving, path or platform, at its own height), turning to face where they go, legs swinging. Most stops are before something worth
       looking at (an animal behind its fence, a shop front, the fountain: a wide stretch of the ground's edge, not a lamp post or a bench) and last a while, longest at the zoo;
       each picks a spot that nobody else stands at or is heading for, follows a slower walker a little behind at its pace and passes one coming the other way on the left; at the
       zoo two walk together and now and then talk, in the arcade two stand chatting. On a plaza (the heart garden, the fountain, the station, the city hall) people keep near their
       own spot: a few small steps, a pause, a turn to look another way. At the temple some go up to the main hall and bow. People sitting (benches, the baths, the reader) only turn
       a little where they sit, the band sways, and the bell ringer now and then strikes the bell. A park, a school or a hospital with nobody in it gets a few visitors (at the school
       children), in when the town is built, each where nobody else is: nobody appears or vanishes.
       A zoo (or petting farm) has no visitors at night or in the early morning, nor a school at night.
       Where one may walk is read from what is built: the lot is cut into 2 cm squares; a square is open when its top surface is at the
       walker's own height and of the same kind (paving or earth, lawn, never water) and nothing stands on it up to head height (a fence, a wall, a kerb, a bench, a tree, an animal,
       someone standing still); the open ground is shrunk by a body's width, so a walker never touches anything, and walkers keep a body's width apart. Nothing moves while the town
       is coming down, in the still demo or with reduced motion; speeds, routes and pauses come from the town's own seed */
    yield*(function*(){if(!LMW.length)return;world.updateMatrixWorld(true);
      const h=.02,IW=new THREE.Matrix4().copy(world.matrixWorld).invert(),MW=new THREE.Matrix4(),MI=new THREE.Matrix4(),V=new THREE.Vector3(),bx=new THREE.Box3(),cl=new THREE.Color(),c2=new THREE.Color(),HS={h:0,s:0,l:0},
        R=rng(T.seed^0x1a9e0f),VIS={park:[4,.8],school:[3,.62],hospital:[2,.8]},CC=['#ff922b','#4dabf7','#e86f9a','#69db7c','#9775fa','#ffd43b','#e07a5f','#3d78b0'],
        /* how long a stop before something to look at lasts (s); the plazas */
        PZ={zoo:[16,30],arcade:[6,12],tower:[6,12],castle:[4,9]},PLZ={heart:1,fountain:1,station:1,hall:1},
        /* the kind of a surface: 1 paving, earth, wood or snow; 2 lawn; 3 water */
        kind=c=>{c.getHSL(HS);return HS.s>.25&&HS.h>.47&&HS.h<.72?3:HS.s>.18&&HS.h>.17&&HS.h<=.47?2:1},
        /* a visitor: a standing figure, its soles at its origin */
        fig=(col,sc)=>{const p=new THREE.Group();p.userData.person=1;const lg=mat(mix(col,'#2b2e36',.55));[-1,1].forEach(e=>{const l=new THREE.Mesh(new THREE.CylinderGeometry(.011*sc,.012*sc,.05*sc,6),lg);l.position.set(e*.014*sc,.025*sc,0);l.castShadow=true;p.add(l)});
          const b=new THREE.Mesh(new THREE.CapsuleGeometry(.033*sc,.045*sc,3,8),mat(col));b.position.y=.085*sc;const hd=new THREE.Mesh(SPH(.032*sc,10,8),mat('#f1c9a5'));hd.position.y=.168*sc;b.castShadow=hd.castShadow=true;p.add(b,hd);return p},
        lots=[],mov=new Set(),
        job=(L,Y)=>{let j=L.J.find(j=>Math.abs(j.Y-Y)<.004);if(!j){const m=L.n*L.n;j={L,Y,sY:new Float32Array(m).fill(-1e9),sC:new Uint8Array(m),ob:new Float32Array(m).fill(-1e9),wt:new Uint8Array(m)};L.J.push(j)}return j};
      for(const r of LMW){const S=r.ref.S||2,n=Math.round(S/h),L={k:r.ref.lm,S,n,x0:WX(r.ref.gi-1),z0:WX(r.ref.gj-1),fr:r.fo.r,y:r.y,J:[],ws:[],idle:[],cand:[],sw:[],bg:null,pre:null};lots.push(L);
        const ps=[],skip=new Set();r.roots.forEach(o=>o.traverse(q=>{if(q.userData.crowd)q.userData.crowd.forEach(p=>skip.add(p));if(q.userData.bell&&q.userData.sk){L.bg=q;q.userData.sk.userData.ringer.traverse(o=>skip.add(o))}if(q.userData.swing)L.sw.push(q);if(q.userData.person)ps.push(q)}));
        /* a zoo (and the petting farm) is closed at night and in the early morning, a school at night: no visitors then (the keepers stay) */
        const shut=L.k==='zoo'&&(T.time==='夜'||T.time==='朝')||L.k==='school'&&T.time==='夜';
        ps.forEach(p=>{if(skip.has(p)||p.userData.staff)return;if(shut){p.visible=false;return}if(p.userData.sit||p.userData.band){L.idle.push({o:p,b:p.userData.band,r0:p.userData.band?p.rotation.z:p.rotation.y,ph:R()*6.3,w:.0002+R()*.0003});return}
          if(!p.children[0]?.geometry?.parameters?.height||!p.children[1]?.geometry?.parameters?.height)return;
          bx.setFromObject(p).applyMatrix4(IW);p.getWorldPosition(V).applyMatrix4(IW);L.cand.push({o:p,x:V.x,z:V.z,yw:V.y,j:job(L,bx.min.y)});mov.add(p)});
        if(VIS[L.k]&&!ps.length&&!shut)L.pre=job(L,L.y+.05)}
      const fd=(L,x,z)=>(x-L.x0-L.S/2)*Math.sin(L.fr)+(z-L.z0-L.S/2)*Math.cos(L.fr),cx=(L,e)=>L.x0+(((e/L.n)|0)+.5)*h,cz=(L,e)=>L.z0+(e%L.n+.5)*h,
        inl=(L,x,z,m=.01)=>Math.abs(x-L.x0-L.S/2)<L.S/2-m&&Math.abs(z-L.z0-L.S/2)<L.S/2-m;
      /* every surface and everything standing in the lots, square by square */
      function* raster(JS){const ms=[],go=o=>{if(!o.visible||mov.has(o))return;if(o.isMesh)ms.push(o);for(const c of o.children)go(c)};go(world);
        const A=new THREE.Vector3(),B=new THREE.Vector3(),C3=new THREE.Vector3(),u=new THREE.Vector3(),v=new THREE.Vector3();
        for(const m of ms){yield;const mt=Array.isArray(m.material)?m.material[0]:m.material,g=m.geometry,pa=g&&g.attributes.position;if(!mt||!pa||mt.transparent&&(mt.opacity<.3||!mt.depthWrite))continue;
          if(!g.boundingBox)g.computeBoundingBox();const wet=mt.transparent||!mt.color,ix=g.index,nt=((ix?ix.count:pa.count)/3)|0,ca=mt.vertexColors&&g.attributes.color;
          for(let ii=0,ni=m.isInstancedMesh?m.count:1;ii<ni;ii++){if(ii%256===255)yield;MW.multiplyMatrices(IW,m.matrixWorld);if(m.isInstancedMesh){m.getMatrixAt(ii,MI);MW.multiply(MI)}bx.copy(g.boundingBox).applyMatrix4(MW);
            const jj=JS.filter(j=>bx.max.x>j.L.x0&&bx.min.x<j.L.x0+j.L.S&&bx.max.z>j.L.z0&&bx.min.z<j.L.z0+j.L.S&&bx.max.y>j.Y-.06&&bx.min.y<j.Y+.2);if(!jj.length)continue;
            if(!wet){cl.copy(mt.color);if(m.isInstancedMesh&&m.instanceColor){m.getColorAt(ii,c2);cl.multiply(c2)}}let k0=wet?3:kind(cl);
            for(let t=0;t<nt;t++){const a=ix?ix.getX(3*t):3*t,b=ix?ix.getX(3*t+1):3*t+1,c=ix?ix.getX(3*t+2):3*t+2;A.fromBufferAttribute(pa,a).applyMatrix4(MW);B.fromBufferAttribute(pa,b).applyMatrix4(MW);C3.fromBufferAttribute(pa,c).applyMatrix4(MW);
              const xa=Math.min(A.x,B.x,C3.x),xb=Math.max(A.x,B.x,C3.x),za=Math.min(A.z,B.z,C3.z),zb=Math.max(A.z,B.z,C3.z),ya=Math.min(A.y,B.y,C3.y),yb=Math.max(A.y,B.y,C3.y);let kc=k0,u0=0;
              for(const j of jj){const L=j.L,Y=j.Y,n=L.n;if(xb<L.x0||xa>L.x0+L.S||zb<L.z0||za>L.z0+L.S||yb<Y-.06||ya>Y+.2)continue;
                if(!u0){u0=1;u.subVectors(B,A);v.subVectors(C3,A);if(ca&&!wet){c2.fromBufferAttribute(ca,a);kc=kind(c2.multiply(cl))}}
                const ny=u.z*v.x-u.x*v.z,nl=Math.hypot(u.y*v.z-u.z*v.y,ny,u.x*v.y-u.y*v.x);if(nl<1e-12)continue;
                if(Math.abs(ny)>.5*nl){/* flat: every square whose middle it covers */const i0=Math.max(0,Math.ceil((xa-L.x0)/h-.5)),i1=Math.min(n-1,Math.floor((xb-L.x0)/h-.5)),q0=Math.max(0,Math.ceil((za-L.z0)/h-.5)),q1=Math.min(n-1,Math.floor((zb-L.z0)/h-.5));
                  for(let i=i0;i<=i1;i++)for(let q=q0;q<=q1;q++){const px=L.x0+(i+.5)*h-A.x,pz=L.z0+(q+.5)*h-A.z,s=(px*v.z-pz*v.x)/-ny,w=(u.x*pz-u.z*px)/-ny;if(s<-1e-6||w<-1e-6||s+w>1+1e-6)continue;
                    const y=A.y+s*u.y+w*v.y,e=i*n+q;if(y>=Y-.06&&y<=Y+.012){if(wet)j.wt[e]=1;else if(y>j.sY[e]){j.sY[e]=y;j.sC[e]=kc}}else if(y>Y+.012&&y<=Y+.2&&y>j.ob[e])j.ob[e]=y}}
                else{/* standing: points all over it */const ns=Math.min(240,Math.ceil(Math.max(u.length(),v.length(),B.distanceTo(C3))/(h*.5)));
                  for(let p=0;p<=ns;p++)for(let q=0;q<=ns-p;q++){const y=A.y+(p*u.y+q*v.y)/ns;if(y<=Y+.012||y>Y+.2)continue;const i=Math.floor((A.x+(p*u.x+q*v.x)/ns-L.x0)/h),k=Math.floor((A.z+(p*u.z+q*v.z)/ns-L.z0)/h);if(i>=0&&k>=0&&i<n&&k<n&&y>j.ob[i*n+k])j.ob[i*n+k]=y}}}}}}}
      yield*raster(lots.flatMap(L=>L.J));
      /* the visitors' ground: the commonest surface along the lot's front edge (paving first), then read again at its height */
      lots.forEach(L=>{const j=L.pre;if(!j)return;L.J.splice(L.J.indexOf(j),1);const H=new Map();for(let e=0;e<L.n*L.n;e++){const X=cx(L,e),Z=cz(L,e);if(j.sY[e]<-1e8||j.wt[e]||!inl(L,X,Z)||fd(L,X,Z)<L.S/2-.12)continue;const key=j.sC[e]*1e4+Math.round(j.sY[e]/.005);H.set(key,(H.get(key)||0)+1)}
        let best=null,bn=0;H.forEach((c,key)=>{const s=c*((key/1e4|0)===1?4:1);if(s>bn&&(key/1e4|0)<3){bn=s;best=key}});if(best===null)return;L.vk=(best/1e4)|0;L.vj=job(L,(best%1e4)*.005)});
      yield*raster(lots.filter(L=>L.vj).map(L=>L.vj));
      /* a swing sweeps its seat back and forth when tapped: the ground it sweeps is kept clear */
      lots.forEach(L=>L.sw.forEach(sw=>{const P=new THREE.Matrix4().multiplyMatrices(IW,sw.matrixWorld).elements,l=Math.hypot(P[8],P[10])||1,ax=P[8]/l,az=P[10]/l;
        L.J.forEach(j=>{for(let e=0;e<L.n*L.n;e++){const dx=cx(L,e)-P[12],dz=cz(L,e)-P[14];if(Math.abs(dx*ax+dz*az)<.45&&Math.abs(dx*az-dz*ax)<.12)j.ob[e]=Math.max(j.ob[e],j.Y+.1)}})}));
      /* open ground (o): of kind k (k 0: any but water, for the arcade's patterned floor) at the walker's own height; shrunk by a body's width (e), and its connected pieces (lab) */
      const ground=(j,k)=>{const C0=j.gr||(j.gr={});if(C0[k])return C0[k];const n=j.L.n,o=new Uint8Array(n*n),e=new Uint8Array(n*n),lab=new Int32Array(n*n);
        for(let q=0;q<n*n;q++)o[q]=j.ob[q]<-1e8&&!j.wt[q]&&(k?j.sC[q]===k:j.sC[q]&&j.sC[q]<3)&&Math.abs(j.sY[q]-j.Y)<=.01?1:0;
        for(let i=3;i<n-3;i++)for(let q=3;q<n-3;q++){let ok=1;for(let a=-2;a<=2&&ok;a++)for(let b=-2;b<=2;b++)if(a*a+b*b<=8&&!o[(i+a)*n+q+b]){ok=0;break}e[i*n+q]=ok}
        let nl=0;const st=[];for(let s=0;s<n*n;s++){if(!e[s]||lab[s])continue;lab[s]=++nl;st.push(s);while(st.length){const c=st.pop(),i=(c/n)|0,q=c%n;for(let a=-1;a<=1;a++)for(let b=-1;b<=1;b++){const d=(i+a)*n+q+b;if(e[d]&&!lab[d]){lab[d]=nl;st.push(d)}}}}
        return C0[k]={o,e,lab}};
      /* a walker's ground: the piece it stands on (within rad of its start, if given); the squares inside its lot it may stop at, and of those the squares before something to look at:
         a wide stretch of the ground's edge nearby (a fence with animals behind it, a shop front, the fountain's basin; a lamp post or a bench is too small), clear of the lot's own edge */
      const region=(L,G,id,x,z,rad)=>{const n=L.n,reg=new Uint8Array(n*n),all=[],sight=[];for(let e=0;e<n*n;e++){if(G.lab[e]!==id)continue;const X=cx(L,e),Z=cz(L,e);if(rad&&Math.hypot(X-x,Z-z)>rad)continue;reg[e]=1;if(!inl(L,X,Z))continue;all.push(e);
          if(!inl(L,X,Z,.14))continue;const i=(e/n)|0,q=e%n;let sh=0;for(let a=-9;a<=9;a++)for(let b=-9;b<=9;b++){const i2=i+a,q2=q+b;if(a*a+b*b<=81&&i2>=0&&q2>=0&&i2<n&&q2<n&&!G.o[i2*n+q2])sh++}if(sh>=55)sight.push(e)}
        return {reg,om:G.o,all:Int32Array.from(all),sight:Int32Array.from(sight)}};
      const K=new THREE.Matrix4(),walker=(L,o,x,z,yw,rg)=>{K.copy(o.parent.matrixWorld).invert().multiply(world.matrixWorld);const P=new THREE.Matrix4().multiplyMatrices(IW,o.parent.matrixWorld).elements,py=Math.atan2(P[8],P[10]);
        o.rotation.order='YXZ';const w={o,L,x,z,yw,k:K.elements.slice(),py,hd:o.rotation.y+py,h0:o.rotation.y,r:rng(T.seed^0x5eed^(L.ws.length*7919+lots.indexOf(L)*104729)),st:rg?0:4,tm:0,P:new Float32Array(64),np:0,ip:0,more:0,de:-1,fa:NaN,bw:0,ph:0,amp:0,ia:0,sg:0,bk:0,mt:null,fo:null,stay:0,lg:[o.children[0],o.children[1]],ph2:R()*6.3};
        if(rg){Object.assign(w,rg);w.sp=.055+.035*w.r();w.tm=.5+w.r()*4}L.ws.push(w);return w};
      /* two who belong together: the nearest two; the follower keeps beside its leader */
      const pair=(L,stay)=>{const A=L.ws.filter(w=>w.reg);let bd=1e9,p=null;A.forEach((a,i)=>A.slice(i+1).forEach(b=>{const d=Math.hypot(a.x-b.x,a.z-b.z);if(d<bd){bd=d;p=[a,b]}}));if(!p)return;p[0].mt=p[1];p[1].fo=p[0];p[0].stay=stay;p[1].sp=p[0].sp};
      lots.forEach(L=>{const n=L.n;
        L.cand.forEach(c=>{const j=c.j,i=Math.floor((c.x-L.x0)/h),q=Math.floor((c.z-L.z0)/h),H=new Map();for(let a=-3;a<=3;a++)for(let b=-3;b<=3;b++){const i2=i+a,q2=q+b;if(i2<0||q2<0||i2>=n||q2>=n)continue;const e=i2*n+q2;if(j.ob[e]<-1e8&&Math.abs(j.sY[e]-j.Y)<=.01)H.set(j.sC[e],(H.get(j.sC[e])||0)+1)}
          let k=0,kn=0;H.forEach((v,kk)=>{if(v>kn&&kk<3){kn=v;k=kk}});let rg=null;if(k){const G=ground(j,L.k==='arcade'?0:k);let id=0,bd=1e9;for(let a=-4;a<=4;a++)for(let b=-4;b<=4;b++){const i2=i+a,q2=q+b;if(i2<0||q2<0||i2>=n||q2>=n)continue;const l=G.lab[i2*n+q2];if(l&&a*a+b*b<bd){bd=a*a+b*b;id=l}}
            if(id){rg=region(L,G,id,c.x,c.z,L.k==='newtown'?.3:PLZ[L.k]?.25:0);if(rg.all.length<40)rg=null}}
          walker(L,c.o,c.x,c.z,c.yw,rg)});
        /* at the zoo two walk together; in the arcade two stand chatting */
        if(L.ws.filter(w=>w.reg).length>=5&&(L.k==='zoo'||L.k==='arcade'))pair(L,L.k==='arcade'?1:0);
        if(L.vj){const G=ground(L.vj,L.vk),cnt=new Map();for(let e=0;e<n*n;e++){const X=cx(L,e),Z=cz(L,e);if(G.lab[e]&&inl(L,X,Z)&&fd(L,X,Z)>L.S/2-.14)cnt.set(G.lab[e],(cnt.get(G.lab[e])||0)+1)}let id=0,bn=2;cnt.forEach((v,l)=>{if(v>bn){bn=v;id=l}});
          if(id){const rg=region(L,G,id,0,0,0);if(rg.all.length>=120){const [nv,sc]=VIS[L.k];
            for(let v=0;v<Math.min(nv,rg.all.length/60|0);v++){const col=CC[(R()*CC.length)|0],o=fig(col,sc);world.add(o);o.updateMatrixWorld(true);const w=walker(L,o,0,0,L.vj.Y,rg);
              /* each where nobody else is */
              let bd=-1,best=-1;for(let t=0;t<40;t++){const d=rg.all[(w.r()*rg.all.length)|0],g=room(w,cx(L,d),cz(L,d));if(g>bd){bd=g;best=d}}
              w.x=cx(L,best);w.z=cz(L,best);w.hd=w.r()*6.3;put(w,0)}}}}
        /* the temple's bow: in front of the main hall's steps, facing it */
        if(L.k==='temple'&&L.bg){const g=L.bg.parent;g.localToWorld(V.set(0,0,.1)).applyMatrix4(IW);const e=Math.floor((V.x-L.x0)/h)*n+Math.floor((V.z-L.z0)/h);L.bow=e;const P=new THREE.Matrix4().multiplyMatrices(IW,g.matrixWorld).elements;L.bf=Math.atan2(P[8],P[10])+Math.PI}if(L.bg){L.ba=-1;L.bt=8+R()*20}
        const m=n*n;L.prev=new Int32Array(m);L.seen=new Int32Array(m);L.qu=new Int32Array(m);L.pt=new Int32Array(m);L.bl=new Uint8Array(m);L.gen=0});
      /* a route to square d: the squares there (breadth first, a body's width clear of anyone standing), pulled straight wherever the way between is open; at most 32 legs at a time */
      function los(w,ax,az,bx2,bz){const L=w.L,n=L.n,d=Math.hypot(bx2-ax,bz-az),s=Math.ceil(d/(h*.33));for(let k=0;k<=s;k++){const i=Math.floor((ax+(bx2-ax)*k/s-L.x0)/h),q=Math.floor((az+(bz-az)*k/s-L.z0)/h);if(i<0||q<0||i>=n||q>=n||!w.reg[i*n+q]||L.bl[i*n+q])return false}return true}
      function plan(w,d){const L=w.L,n=L.n,reg=w.reg,bl=L.bl,B=[];let s=Math.floor((w.x-L.x0)/h)*n+Math.floor((w.z-L.z0)/h);
          /* off its ground (where it was first put): onto the nearest square of it that the way there keeps farthest from anything */if(!reg[s]){const i=(s/n)|0,q=s%n,cl=[];for(let a=-7;a<=7;a++)for(let b=-7;b<=7;b++){const e=(i+a)*n+q+b;if(i+a>=0&&q+b>=0&&i+a<n&&q+b<n&&!w.om[e])cl.push(a,b)}let bd=-1e9,b2=-1;for(let a=-5;a<=5;a++)for(let b=-5;b<=5;b++){const e=(i+a)*n+q+b;if(!(i+a>=0&&q+b>=0&&i+a<n&&q+b<n&&reg[e]))continue;let m=9;for(let k=0;k<cl.length;k+=2){const L2=a*a+b*b,t=L2?Math.max(0,Math.min(1,(cl[k]*a+cl[k+1]*b)/L2)):0;m=Math.min(m,Math.hypot(cl[k]-t*a,cl[k+1]-t*b))}const g=Math.min(m,2.5)-.01*Math.hypot(a,b);if(g>bd){bd=g;b2=e}}if(b2<0)return false;s=b2}
          for(const v of L.ws){if(v===w||!on(v)||v.st===1)continue;const i0=Math.floor((v.x-L.x0)/h),q0=Math.floor((v.z-L.z0)/h);for(let a=-4;a<=4;a++)for(let b=-4;b<=4;b++){const e=(i0+a)*n+q0+b;if(a*a+b*b<=16&&i0+a>=0&&q0+b>=0&&i0+a<n&&q0+b<n&&e!==s&&e!==d&&!bl[e]){bl[e]=1;B.push(e)}}}
          const G=++L.gen;let qh=0,qt=0;L.qu[qt++]=s;L.seen[s]=G;while(qh<qt&&L.seen[d]!==G){const c=L.qu[qh++],i=(c/n)|0,q=c%n;for(let a=-1;a<=1;a++)for(let b=-1;b<=1;b++){const e=(i+a)*n+q+b;if((a||b)&&reg[e]&&!bl[e]&&L.seen[e]!==G){L.seen[e]=G;L.prev[e]=c;L.qu[qt++]=e}}}
          let ok=L.seen[d]===G;if(ok){let m=0;for(let c=d;c!==s;c=L.prev[c])L.pt[m++]=c;L.pt[m++]=s;
            let ax=w.x,az=w.z,np=0,i=m-1;if(Math.floor((w.x-L.x0)/h)*n+Math.floor((w.z-L.z0)/h)!==s){ax=w.P[0]=cx(L,s);az=w.P[1]=cz(L,s);np=1}
            while(i>0&&np<32){let j=i-1;while(j>0&&los(w,ax,az,cx(L,L.pt[j-1]),cz(L,L.pt[j-1])))j--;ax=w.P[2*np]=cx(L,L.pt[j]);az=w.P[2*np+1]=cz(L,L.pt[j]);np++;i=j}
            w.np=np;w.ip=0;w.more=i>0;w.de=d;w.st=1;w.wt=0}
          B.forEach(e=>bl[e]=0);return ok}
      function put(w,t){const e=w.k,o=w.o;o.position.x=e[0]*w.x+e[4]*w.yw+e[8]*w.z+e[12];o.position.y=e[1]*w.x+e[5]*w.yw+e[9]*w.z+e[13];o.position.z=e[2]*w.x+e[6]*w.yw+e[10]*w.z+e[14];o.rotation.y=w.hd-w.py+w.ia*Math.sin(t*.0005+w.ph2)}
      /* someone there (not hidden) */
      function on(v){return v.o.visible}
      /* how far a spot is from everyone else there and from where they are heading (a walker's own companion aside) */
      function room(w,X,Z){let m=.5;for(const v of w.L.ws){if(v===w||v===w.mt||v===w.fo||!on(v))continue;m=Math.min(m,Math.hypot(v.x-X,v.z-Z));if(v.st===1&&v.de>=0)m=Math.min(m,Math.hypot(cx(v.L,v.de)-X,cz(v.L,v.de)-Z))}return m}
      /* a companion goes to a square a step beside where its leader is going (or stands) */
      function fol(f,d){const L=f.L,n=L.n,v=f.fo,X=d>=0?cx(L,d):v.x,Z=d>=0?cz(L,d):v.z,i=Math.floor((X-L.x0)/h),q=Math.floor((Z-L.z0)/h);let bd=-1,best=-1;
        for(let a=-6;a<=6;a++)for(let b=-6;b<=6;b++){const r2=a*a+b*b,e=(i+a)*n+q+b;if(r2<20||r2>30||i+a<0||q+b<0||i+a>=n||q+b>=n||!f.reg[e]||!inl(L,cx(L,e),cz(L,e)))continue;const g=room(f,cx(L,e),cz(L,e))+.03*f.r();if(g>bd){bd=g;best=e}}
        if(!(best>=0&&bd>.1&&plan(f,best))){f.st=0;f.tm=2}}
      /* where next: now and then the hall to bow, else most often somewhere to look at: of a few tries the spot with the most room round it,
         rather near than far; a pair that stays (the arcade's) first finds its own spot, then stays */
      function pick(w){const L=w.L,r=w.r;w.bw=0;w.sg=0;
        if(w.fo){const v=w.fo;if(v.st===1&&v.de>=0)fol(w,v.de);else if(Math.hypot(v.x-w.x,v.z-w.z)>.13)fol(w,-1);else{w.st=0;w.tm=1e9}return}
        if(w.stay>1){w.st=0;w.tm=1e9;if(w.mt)fol(w.mt,-1);return}if(w.stay)w.stay=2;
        if(L.bow!==undefined&&w.reg[L.bow]&&r()<.5&&free(w,L.bow,.12)&&plan(w,L.bow)){w.bw=1;return}
        const pz=PLZ[L.k];let bd=-1e9,best=-1,sg=0;
        for(let t=0;t<16;t++){const S=!pz&&r()<.8&&w.sight.length>0,A=S?w.sight:w.all,d=A[(r()*A.length)|0],m=Math.hypot(cx(L,d)-w.x,cz(L,d)-w.z);if(pz?m<.04||m>.15:m<(w.all.length<400?.05:.15))continue;
          const rm=room(w,cx(L,d),cz(L,d));if(rm<(pz||w.all.length<400?.12:.17))continue;const g=Math.min(rm,.4)+.05*r()-.4*Math.max(0,m-.5);if(g>bd){bd=g;best=d;sg=S}}
        if(best>=0&&plan(w,best)){w.sg=sg;if(w.mt)fol(w.mt,best);return}w.st=0;w.tm=1}
      const free=(w,d,r0)=>{const X=cx(w.L,d),Z=cz(w.L,d);return w.L.ws.every(v=>v===w||!on(v)||Math.hypot(v.x-X,v.z-Z)>r0&&(v.st!==1||v.de<0||Math.hypot(cx(v.L,v.de)-X,cz(v.L,v.de)-Z)>r0))},
        /* facing what is beside the square: the open ground's edge nearby, seen from it */
        look=w=>{const L=w.L,n=L.n,d=w.de,i=(d/n)|0,q=d%n;let sx=0,sz=0;for(let a=-5;a<=5;a++)for(let b=-5;b<=5;b++){const i2=i+a,q2=q+b;if(a*a+b*b>25||i2<0||q2<0||i2>=n||q2>=n||w.om[i2*n+q2])continue;const l=Math.hypot(a,b)||1;sx+=a/l;sz+=b/l}return sx||sz?Math.atan2(sx,sz):NaN},
        /* two together who have both stopped face each other half the time (in the arcade always) */
        chat=w=>{const p=w.mt||w.fo;if(!p||p.st===1||Math.hypot(p.x-w.x,p.z-w.z)>.15||!(p.stay||w.stay||w.r()<.5))return NaN;p.fa=Math.atan2(w.x-p.x,w.z-p.z);return Math.atan2(p.x-w.x,p.z-w.z)},
        wrap=a=>Math.atan2(Math.sin(a),Math.cos(a)),D2=.08*.08;
      const WS=lots.flatMap(L=>L.ws);
      if(!WS.length&&!lots.some(L=>L.idle.length||L.bg))return;
      const X=o=>!!(o&&o.userData.rxw&&o.userData.rxw.rotationz);let lt=0;
      anim.push(t=>{if(RV||PRE||!t){lt=0;return}const dt=lt&&t>lt?Math.min(.1,(t-lt)/1000):0;lt=t;
        for(let l=0;l<lots.length;l++){const L=lots[l];for(let k=0;k<L.idle.length;k++){const p=L.idle[k];if(p.b)p.o.rotation.z=p.r0+.06*Math.sin(t*.0045+p.ph);else p.o.rotation.y=p.r0+.13*Math.sin(t*p.w+p.ph)}
          const bg=L.bg;if(!bg)continue;const sk=bg.userData.sk,rg=sk.userData.ringer;
          /* the bell: struck now and then (as when tapped, without its rings); a tap's own swing is left alone */
          if(X(sk)||X(bg)||X(rg))L.ba=-1;else if(L.ba<0){if((L.bt-=dt)<=0){L.ba=0;L.bt=25+R()*25}else if(sk.rotation.z||bg.rotation.z||rg&&rg.rotation.z){sk.rotation.z=bg.rotation.z=0;if(rg)rg.rotation.z=0}}
          else{const a=L.ba+=dt,b=Math.max(0,a-1.05),sm=THREE.MathUtils.smoothstep;sk.rotation.z=a<.8?.5*sm(a,0,.8):a<1.05?.5-.63*((a-.8)/.25)**2:-.13*Math.exp(-b*6)+.2*Math.sin(b*4.5)*Math.exp(-b*1.3);bg.rotation.z=a>1.05?-.07*Math.sin(b*6)*Math.exp(-b*1.1):0;
            if(rg)rg.rotation.z=-.2*sm(a,0,.8)*(a<1.05?1:Math.exp(-b*3));if(a>4.4)L.ba=-1}
          /* the bell rope from the log to the ringer's hands */if(sk.userData.pull)sk.userData.pull()}
        if(dt)for(let k=0;k<WS.length;k++)step(WS[k],dt,t)});
      /* a step to (nx,nz) brings it nearer than a body's width to nobody */
      const clear=(w,nx,nz)=>{for(let k=0,A=w.L.ws;k<A.length;k++){const v=A[k];if(v===w||!on(v))continue;const a=(nx-v.x)**2+(nz-v.z)**2;if(a<D2&&a<(w.x-v.x)**2+(w.z-v.z)**2)return false}return true};
      const step=(w,dt,t)=>{const o=w.o,r=w.r,L=w.L;
        if(w.st===4){o.rotation.y=w.h0+.25*Math.sin(t*.00025+w.ph2);return}
        let mv=0;
        if(w.st===0){if(w.fa===w.fa){const df=wrap(w.fa-w.hd);w.hd+=Math.max(-2*dt,Math.min(2*dt,df))}w.tm-=dt;
          /* on a plaza one turns now and then to look another way */
          if(PLZ[L.k]&&!w.bw&&r()<dt/4)w.fa=w.hd+(r()-.5)*2.4;
          o.rotation.x=w.bw?.32*Math.max(0,Math.sin(Math.PI*Math.min(1,Math.max(0,(w.T0-w.tm-.6)/1.6)))):0;if(w.tm<=0){o.rotation.x=0;o.userData.pray=0;w.fa=NaN;/* held up on the way: the same place again, twice, before giving it up */if(!(w.bk&&w.bk<3&&plan(w,w.de))){w.bk=0;pick(w)}}}
        else if(w.st===1){const tx=w.P[2*w.ip],tz=w.P[2*w.ip+1],dx=tx-w.x,dz=tz-w.z,d=Math.hypot(dx,dz);
          if(d>1e-4){const df=wrap(Math.atan2(dx,dz)-w.hd);w.hd+=Math.max(-2.4*dt,Math.min(2.4*dt,df));
            if(Math.abs(df)<.7){let s=Math.min(d,w.sp*dt*(1-Math.abs(df)/1.4)),sd=null;const hx=Math.sin(w.hd),hz=Math.cos(w.hd);
              /* someone ahead: one going the same way is followed a little behind at its pace; one coming the other way, or standing, is passed on the left */
              for(const v of L.ws){if(v===w||!on(v))continue;const ex=v.x-w.x,ez=v.z-w.z,dd=Math.hypot(ex,ez);if(dd>.17||dd<1e-6||(ex*hx+ez*hz)/dd<.55)continue;
                if(v.st===1&&Math.cos(v.hd-w.hd)>.3){if(v!==w.mt&&v!==w.fo)s=Math.min(s,dd<.12?0:Math.min(w.sp,v.sp)*dt)}else if(dd<.15&&!sd)sd=v}
              let nx=w.x+dx/d*s,nz=w.z+dz/d*s;
              if(sd)for(const g of [1,-1]){const ax=w.x+hz*g*w.sp*dt*.8+hx*s*.4,az=w.z-hx*g*w.sp*dt*.8+hz*s*.4,i=Math.floor((ax-L.x0)/h),q=Math.floor((az-L.z0)/h);
                if(i>=0&&q>=0&&i<L.n&&q<L.n&&w.reg[i*L.n+q]&&Math.hypot(ax-sd.x,az-sd.z)>Math.hypot(w.x-sd.x,w.z-sd.z)){nx=ax;nz=az;w.rp=1;break}}
              if((nx!==w.x||nz!==w.z)&&clear(w,nx,nz)){mv=Math.hypot(nx-w.x,nz-w.z);w.x=nx;w.z=nz;w.wt=0}else if((w.wt+=dt)>1.2){w.wt=0;w.st=0;w.tm=.3+r()*.7;w.fa=NaN;w.bk++}
              /* back on its way after stepping aside: straight on if the way is open, else a new route */
              if(w.rp&&!sd&&w.st===1){w.rp=0;if(!los(w,w.x,w.z,tx,tz)&&!plan(w,w.de)){w.st=0;w.tm=.5}}}}
          if(w.st===1&&Math.hypot(w.P[2*w.ip]-w.x,w.P[2*w.ip+1]-w.z)<1e-4&&++w.ip>=w.np){w.bk=0;if(w.more){if(!plan(w,w.de)){w.st=0;w.tm=1}}
            else{w.st=0;const pz=PZ[L.k]||[3,8];w.tm=w.fo?1e9:w.bw?3.6:w.sg?pz[0]+r()*(pz[1]-pz[0]):PLZ[L.k]?3+r()*6:1.5+r()*3;w.T0=w.tm;/* one bowing at the hall is praying (read by the person's card) */o.userData.pray=w.bw;const c=w.bw?NaN:chat(w);w.fa=w.bw?L.bf:c===c?c:look(w)}}}
        w.ia+=((w.st===0&&!w.bw?.12:0)-w.ia)*Math.min(1,dt);
        w.amp+=((mv?.5:0)-w.amp)*Math.min(1,dt*8);if(mv)w.ph+=mv/.018;const sw=w.amp*Math.sin(w.ph);w.lg[0].rotation.x=sw;w.lg[1].rotation.x=-sw;put(w,t)};
    })();
'''
EDITS = [
 # the landmarks placed in this build, with the way each faces and what was built for it
 ("    const L=T.lay;N=L.N;", "    const L=T.lay,LMW=[];N=L.N;"),
 ("landmark(o.ref.lm,WX(o.ref.gi-1)+S/2,topY(c)-(LFL[o.ref.lm]||0),WX(o.ref.gj-1)+S/2,(LGV&&lgSea(o.ref)||faceOf(o.ref.gi,o.ref.gj,false,S)),S);lgDraw(o.ref);",
  "const lfo=(LGV&&lgSea(o.ref)||faceOf(o.ref.gi,o.ref.gj,false,S));landmark(o.ref.lm,WX(o.ref.gi-1)+S/2,topY(c)-(LFL[o.ref.lm]||0),WX(o.ref.gj-1)+S/2,lfo,S);lgDraw(o.ref);LMW.push({ref:o.ref,fo:lfo,y:topY(c)-(LFL[o.ref.lm]||0),roots:world.children.slice(n0)});"),
 # the stage's band plays where it stands (it sways, it does not walk about the stage)
 ("person(-.3,-.62,'#ff5a3c').position.y=.152;person(0,-.72,'#1f1d2b').position.y=.152;person(.3,-.62,'#2b86c5').position.y=.152;",
  "[person(-.3,-.62,'#ff5a3c'),person(0,-.72,'#1f1d2b'),person(.3,-.62,'#2b86c5')].forEach(p=>{p.position.y=.152;p.userData.band=1});"),
 # the bell ringer holds the rope: it stands back from the log's end facing the bell, both hands before the chest on the rope's end, and the rope runs from the log to the hands
 # whatever either does (it went straight down through the ringer's head)
 ("rope([.058,-.12,0],[.115,-.2,0]);\n            const rg=person(bx+.25,bz,'#8a6f5a',.8);rg.rotation.y=Math.PI;",
  "const lr=rope([.058,-.12,0],[.115,-.2,0]),E=new THREE.Vector3(.058,-.12,0),l0=Math.hypot(.057,.08);\n"
  "            /* a monk: shaved head, a dark robe to the ankles with wide sleeves, a gold-brown kesa across the chest from the left shoulder */\n"
  "            const rg=new THREE.Group();rg.position.set(bx+.28,0,bz);g.add(rg);const rb=mat('#3b3b42'),sk2=mat('#f1c9a5'),robe=new THREE.Mesh(new THREE.CylinderGeometry(.024,.034,.118,10),rb);robe.position.y=.087;const hd=new THREE.Mesh(SPH(.0256,10,8),sk2);hd.position.y=.164;\n"
  "            const ks=new THREE.Mesh(new THREE.BoxGeometry(.006,.012,.075),mat('#b08a3a'));ks.position.set(-.029,.118,0);ks.rotation.x=.6;robe.castShadow=hd.castShadow=ks.castShadow=true;rg.add(robe,hd,ks);rg.userData.person=1;const hand=new THREE.Object3D();hand.position.set(-.042,.118,0);rg.add(hand);\n"
  "            [-1,1].forEach(e=>{const s0=new THREE.Vector3(-.006,.13,e*.021),s1=new THREE.Vector3(-.038,.118,e*.007),am=new THREE.Mesh(new THREE.CylinderGeometry(.0075,.0085,s0.distanceTo(s1),6),rb);am.position.copy(s0).add(s1).multiplyScalar(.5);am.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),s1.clone().sub(s0).normalize());const hn=new THREE.Mesh(SPH(.0065,6,5),sk2);hn.position.set(-.042,.118,e*.007);am.castShadow=true;rg.add(am,hn)});\n"
  "            sk.userData.pull=()=>{const V=hand.getWorldPosition(new THREE.Vector3());sk.updateWorldMatrix(true,false);sk.worldToLocal(V);const d=V.clone().sub(E),l=d.length();lr.position.copy(E).add(V).multiplyScalar(.5);lr.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),d.normalize());lr.scale.y=l/l0};sk.userData.pull();"),
 # the walkers, once everything is built
 ("    if(reduce.matches||R3.still)anim.forEach(f=>f(0));\n  };", MODULE + "    if(reduce.matches||R3.still)anim.forEach(f=>f(0));\n  };"),
]
for old, new in EDITS:
    n = s.count(old)
    assert n == 1, ('anchor count %d: %s' % (n, old[:80]))
    s = s.replace(old, new)
if a.check:
    print('ok: all %d anchors found once in %s (md5 %s)' % (len(EDITS), a.src, hashlib.md5(open(a.src,'rb').read()).hexdigest()))
    sys.exit(0)
out = os.path.abspath(a.out)
if out.startswith('/home/user/name-town'):
    sys.exit('refusing to write under /home/user/name-town')
os.makedirs(os.path.dirname(out), exist_ok=True)
open(out, 'w', encoding='utf-8').write(s)
print('wrote', out)
