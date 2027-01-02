    /* ---- [callout 10] tap reactions: a small, short motion of the thing tapped (its card opens as usual). Each one returns to the app's own motion within a few seconds;
       a second tap while it runs carries on from where it is (a swing or a boat gets a new push, a head or a jet eases toward its new course), so nothing jumps.
       Offsets are laid over the app's own animation: rx() adds an offset to a property each frame, taking away the one it added last frame unless the app has set the
       property anew since then. Nothing runs while nothing is reacting (the stepper leaves the app's animation list); with reduced motion there are no reactions ---- */
    const RXL=new Map(),RXBOOK='A';let rxT=0,rxTown=null;
    const rx=(o,p,ax,off)=>{const u=o.userData.rxw||(o.userData.rxw={}),k=p+ax,w=u[k],v=o[p][ax];o[p][ax]=(w&&v===w.v?v-w.off:v)+off;if(off===0)delete u[k];else u[k]={v:o[p][ax],off}};
    function rxStep(){const n=performance.now(),dt=Math.min(.05,rxT?(n-rxT)/1000:1/60);rxT=n;for(const [key,e] of RXL)if(e.f(dt,n)===false){e.end&&e.end();RXL.delete(key)}
      if(!RXL.size){const i=anim.indexOf(rxStep);if(i>=0)anim.splice(i,1);rxT=0}}
    rxStep.live=1;
    /* start (or carry on) the reaction under key: mk() makes it the first time, go(e) (re)starts it */
    function rxGo(key,mk,go){if(reduce.matches)return;if(rxTown!==TT){RXL.forEach(e=>e.end&&e.end());RXL.clear();rxTown=TT}
      let e=RXL.get(key);if(!e){e=mk();if(!e)return;RXL.set(key,e)}go(e,performance.now());if(!anim.includes(rxStep))anim.push(rxStep)}
    /* a damped rxSpring (a swing, a boat's roll): kick(A) gives it a swing of at least A without moving it */
    const rxSpring=(w,tau)=>({x:0,v:0,kick(A){const a2=this.x*this.x+(this.v/w)**2;if(a2<A*A){const s=this.v?Math.sign(this.v):1;this.v=s*w*Math.sqrt(A*A-this.x*this.x)}},
      step(dt){this.v+=(-w*w*this.x-2/tau*this.v)*dt;this.x+=this.v*dt;return Math.abs(this.x)+Math.abs(this.v)/w>.002}});
    /* a channel that eases toward fn(age) (0 after dur) */
    const rxEase=(fn,dur,k=16)=>({c:0,t0:0,go(n){this.t0=n},step(dt,n){const a=(n-this.t0)/1000,g=a<dur?fn(a):0;this.c+=(g-this.c)*(1-Math.exp(-dt*k));return a<dur||Math.abs(this.c)>1e-3}});
    const rxSm=(a,b,x)=>THREE.MathUtils.smoothstep(x,a,b),rxBump=(a,u0,u1,d0,d1)=>rxSm(u0,u1,a)*(1-rxSm(d0,d1,a));
    const rxWL=v=>world.worldToLocal(v.clone()),rxWP=o=>world.worldToLocal(o.getWorldPosition(new THREE.Vector3()));
    const rxGone=m=>{m.parent&&m.parent.remove(m);m.dispose();m.material.dispose()};/* an instanced mesh of ours (its geometry is shared, kept) */
    /* ブランコ: the park's swing set (two seats on one bar) or a 児童公園's: both seats of the set near the tap swing up high and settle back */
    function rxSwing(lp){const S=[];world.traverse(o=>{if(o.userData.swing&&o.visible){const p=rxWP(o);if(Math.hypot(p.x-lp.x,p.z-lp.z)<(o.userData.swing===1?.42:.2)&&lp.y>p.y-.6)S.push(o)}});
      S.forEach(o=>rxGo(o,()=>{const s=rxSpring(o.userData.swing===1?2.2:3,1.3);return {f:dt=>{const on=s.step(dt);rx(o,'rotation','x',on?s.x:0);return on},s,end:()=>rx(o,'rotation','x',0)}},e=>e.s.kick(o.userData.swing===1?.85:.95)));return S}
    /* 船: the boat rolls and pitches and settles; three rings of ripples spread on the water round it */
    const RXRG=new THREE.RingGeometry(.9,1,40).rotateX(-Math.PI/2);
    function rxBoat(b){const big=!!(b.userData.yakata||b.userData.barge);
      rxGo(b,()=>{const r=rxSpring(4.2,1.1),p=rxSpring(3.1,1.1);return {f:dt=>{const a=r.step(dt),c=p.step(dt);rx(b,'rotation','x',a?r.x:0);rx(b,'rotation','z',c?p.x:0);return a||c},r,p,end:()=>{rx(b,'rotation','x',0);rx(b,'rotation','z',0)}}},
        e=>{e.r.kick(big?.12:.32);e.p.kick(big?.05:.14)});
      const c=rxWP(b),R0=big?.5:.22;rxGo({},()=>{const rs=[0,1,2].map(k=>{const m=new THREE.Mesh(RXRG,new THREE.MeshBasicMaterial({color:'#ffffff',transparent:true,opacity:0,depthWrite:false}));m.position.set(c.x,c.y+.008,c.z);m.renderOrder=3;m.visible=false;world.add(m);return m});
        return {t0:0,f(dt,n){const a=(n-this.t0)/1000;rs.forEach((m,k)=>{const u=(a-k*.35)/1.8;m.visible=u>0&&u<1;if(!m.visible)return;m.scale.setScalar(R0*(.35+u*1.4));m.material.opacity=.55*(1-u)*Math.min(1,u*6)});return a<2.6},
          end:()=>{rs.forEach(m=>{world.remove(m);m.material.dispose()})}}},(e,n)=>{e.t0=n})}
    /* eased channels on several properties at once (each [object, property, axis, fn(age), k]); a new tap starts them again from where they are */
    function rxCh(key,dur,chs){rxGo(key,()=>({cs:chs.map(c=>({c,e:rxEase(c[3],dur,c[4]||12)})),f(dt,n){let on=false;this.cs.forEach(({c,e})=>{if(e.step(dt,n))on=true;rx(c[0],c[1],c[2],e.c)});
        if(!on)this.cs.forEach(({c})=>rx(c[0],c[1],c[2],0));return on},end(){this.cs.forEach(({c})=>rx(c[0],c[1],c[2],0))}}),e=>e.cs.forEach(x=>x.e.go(performance.now())))}
    /* the elephant's trunk bends along its length (more toward the tip), so it curls up rather than swinging as a rod: its own tube, bent in place and given back as it was */
    function rxBend(tr,th){const ms=tr.userData.rxB||(tr.userData.rxB=tr.children.filter(m=>m.isMesh).map(m=>({m,p0:m.geometry.attributes.position.array.slice(),n0:m.geometry.attributes.normal.array.slice()})));
      ms.forEach(({m,p0,n0})=>{const g=m.geometry,a=g.attributes.position.array,na=g.attributes.normal.array;
        if(th<1e-4){a.set(p0);na.set(n0)}else for(let v=0;v<a.length;v+=3){const s=Math.min(1,Math.max(0,-p0[v+1]/.235)),f=th*Math.pow(s,1.4),c=Math.cos(f),sn=Math.sin(f);
          a[v]=p0[v]*c-p0[v+1]*sn;a[v+1]=p0[v]*sn+p0[v+1]*c;na[v]=n0[v]*c-n0[v+1]*sn;na[v+1]=n0[v]*sn+n0[v+1]*c}
        g.attributes.position.needsUpdate=true;g.attributes.normal.needsUpdate=true;g.boundingSphere=null})}
    /* 動物園の動物: what a real one does when someone calls to it, slowly and softly (no shaking): the elephant fans its ears, lifts and curls its trunk and sways its head;
       the lion lifts its head and looks round, flicks an ear and swishes its tail; the giraffe turns its head on its long neck and chews; the penguins waddle and flap */
    function rxAnimal(A){const u=A.userData,sp=u.sp;if(!sp)return false;const L=A.worldToLocal(camera.position.clone()),az=Math.atan2(-L.z,L.x),cl=(x,m)=>Math.max(-m,Math.min(m,x)),now=performance.now(),B=rxBump;
      if(sp==='el'){const yw=cl(az*.5,.4),E=a=>B(a,0,.9,2.6,3.5);
        rxCh(A,3.6,[[u.hd,'rotation','y',a=>(yw+.05*Math.sin(a*3.5))*E(a)],[u.hd,'rotation','z',a=>.07*E(a)],[u.tr,'rotation','z',a=>.28*B(a,.3,1.3,2.4,3.5)],[u.tl,'rotation','x',a=>.45*Math.sin(a*10)*E(a),30],
          ...u.ears.map((p,i)=>[p,'rotation','y',a=>(i?1:-1)*.55*(.5-.5*Math.cos(Math.max(0,a-.2)*7.85))*B(a,.15,.5,2.4,3.1),30])]);
        rxGo(u.tr.uuid,()=>({c:rxEase(a=>1.25*B(a,.3,1.4,2.3,3.5),3.6,10),f(dt,n){const on=this.c.step(dt,n);rxBend(u.tr,on?Math.max(0,this.c.c):0);return on},end:()=>rxBend(u.tr,0)}),e=>e.c.go(now));return true}
      if(sp==='li'){const yw=cl(az*.7,.7),E=a=>B(a,0,1.1,2.8,3.8);
        rxCh(A,3.9,[[u.hd,'rotation','y',a=>yw*E(a)],[u.hd,'rotation','z',a=>.2*E(a)],[u.tl,'rotation','y',a=>.55*Math.sin((a-.6)*5)*B(a,.6,1.2,2.8,3.7),24],[u.tl,'rotation','z',a=>.25*B(a,.6,1.2,2.8,3.7)],
          ...u.ers.map((m,i)=>[m,'rotation','x',a=>(i?1:-1)*.7*Math.exp(-(((a-1.4-i*.7)/.09)**2)),40])]);return true}
      if(sp==='gi'){const yw=cl(az*.6,.8),E=a=>B(a,0,1.2,2.8,3.9);
        rxCh(A,4,[[u.nk,'rotation','y',a=>yw*.55*E(a)],[u.nk,'rotation','z',a=>.06*Math.sin(a*2.8)*E(a)],[u.hd,'rotation','y',a=>yw*.45*E(a)],[u.hd,'rotation','x',a=>.12*E(a)],
          [u.hd,'rotation','z',a=>.035*Math.sin(a*13.8)*B(a,1.2,1.5,2.6,3),30],[u.tl,'rotation','x',a=>.3*Math.sin(a*7.5)*E(a),24]]);return true}
      if(sp==='pe'){const E=a=>B(a,0,.8,2.2,3);
        u.pgs.forEach((g,i)=>{const d=g.userData,Lg=g.worldToLocal(camera.position.clone()),yw=cl(Math.atan2(-Lg.z,Lg.x)*.4,.5);
          rxCh(g,3,[[d.hd,'rotation','y',a=>yw*E(a)],[d.b,'rotation','x',a=>.13*Math.sin((a+i*.15)*11.3)*B(a,0,.4,1.8,2.6),30],
            ...d.fl.map(p=>[p,'rotation','x',a=>-p.userData.s*.7*(.5-.5*Math.cos(Math.max(0,a-.3-i*.1)*15))*B(a,.3,.5,1.9,2.6),36])])});return true}
      return false}
    /* 噴水: the fountain square's jet shoots up once (a tall column above its own) and falls back; the city hall's jet the same, made taller */
    function rxFountain(top){let j=top.userData.rxJet;if(!j){j=new THREE.Mesh(new THREE.CylinderGeometry(.005,.011,1,10,1,true).translate(0,.5,0),new THREE.MeshStandardMaterial({color:'#f2f9fc',transparent:true,opacity:.62,roughness:.05,depthWrite:false}));
        j.position.set(0,.8,0);j.visible=false;j.renderOrder=3;top.add(j);top.userData.rxJet=j}
      rxGo(j,()=>({c:rxEase(a=>a<.6?.62*Math.sin(Math.min(1,a/.45)*Math.PI/2):Math.max(0,.62-.95*(a-.6)**2),1.6,22),f(dt,n){const on=this.c.step(dt,n),h=Math.max(0,this.c.c);j.visible=h>.01;j.scale.set(1,Math.max(h,1e-3),1);return on},end:()=>{j.visible=false}}),e=>e.c.go(performance.now()))}
    function rxJet(jt){rxGo(jt,()=>({c:rxEase(a=>a<.5?4*Math.sin(Math.min(1,a/.4)*Math.PI/2):Math.max(0,4-6*(a-.5)**2),1.4,22),f(dt,n){const on=this.c.step(dt,n),u=on?this.c.c:0;rx(jt,'scale','y',u);rx(jt,'position','y',.075*u);rx(jt,'scale','x',u*.15);rx(jt,'scale','z',u*.15);return on},
      end:()=>{rx(jt,'scale','y',0);rx(jt,'position','y',0);rx(jt,'scale','x',0);rx(jt,'scale','z',0)}}),e=>e.c.go(performance.now()))}
    /* 図書館の本の像. 案A (RXBOOK 'A'): a quick riffle, as when a thumb runs through a book: a dozen pages flick over one after another, the covers lift a little, and a few
       bits of paper drift up from the pages and fade. 案B ('B'): the book opens wider, a few pages flutter up as in a breeze (some turn over, some fall back), and three little
       paper birds (折り鶴 in soft paper colours) rise from it, flapping, and fade. 2 to 3 seconds; then the book lies open as before */
    const RXPM=new THREE.MeshStandardMaterial({color:'#ffffff',emissive:'#ffffff',emissiveIntensity:.5,roughness:.8,side:THREE.DoubleSide}),RXP1=new THREE.BoxGeometry(.05,.003,.15).translate(.025,.0015,0),RXP2=new THREE.BoxGeometry(.054,.003,.15).translate(.027,.0015,0);
    const rxPage=(bk,t0,d,kind)=>{const pv=new THREE.Group(),s2=new THREE.Group();pv.position.set(0,.0885,0);pv.visible=false;s2.position.x=.05;pv.add(new THREE.Mesh(RXP1,RXPM),s2);s2.add(new THREE.Mesh(RXP2,RXPM));bk.add(pv);return {pv,s2,t0,d,kind}};
    const rxBookParts=bk=>{const c=[],p=[];bk.children.forEach(m=>{const q=m.geometry&&m.geometry.parameters;if(!q||m.geometry.type!=='BoxGeometry'||Math.abs(q.depth-.17)>1e-3&&Math.abs(q.depth-.16)>1e-3)return;if(Math.abs(q.width-.12)<1e-3)c.push(m);else if(q.width<.115&&q.width>.09)p.push(m)});return {c,p}};
    const RXBIT=new THREE.PlaneGeometry(.02,.015),RXW=(()=>{const s=new THREE.Shape();s.moveTo(-.009,0);s.lineTo(.011,0);s.lineTo(-.003,.024);s.lineTo(-.009,0);return new THREE.ShapeGeometry(s).rotateX(Math.PI/2)})(),RXWL=RXW.clone().scale(1,1,-1),RXBD=new THREE.OctahedronGeometry(.007,0).scale(2.2,.7,.7);
    function rxBook(bk){const B=rxBump,{c:cv,p:pg}=rxBookParts(bk),now=performance.now(),sx=m=>Math.sign(m.position.x)||1;
      if(RXBOOK==='A'){
        rxCh(bk.uuid+'c',2.4,[...cv.map(m=>[m,'rotation','z',a=>sx(m)*.1*B(a,0,.3,1.5,2.2)]),...cv.map(m=>[m,'position','y',a=>.006*B(a,0,.3,1.5,2.2)])]);
        rxGo(bk,()=>({P:[],f(dt,n){this.P=this.P.filter(p=>{const s=(n-p.t0)/p.d;if(s>=1){bk.remove(p.pv);return false}p.pv.visible=s>0;if(s<=0)return true;
            const u=s*s*(3-2*s);p.pv.rotation.z=.19+(Math.PI-.38)*u;p.pv.position.y=.0885+.006*Math.sin(Math.PI*u);p.s2.rotation.z=-.7*Math.sin(Math.PI*u)*(1-u*.4);return true});return this.P.length>0},end(){this.P.forEach(p=>bk.remove(p.pv))}}),
          (e,n)=>{for(let k=0;k<12&&e.P.length<16;k++)e.P.push(rxPage(bk,n+120+k*85,520))});
        rxMotes(bk,12,['#fff1c9','#fde2ea','#fffdf6'],.45,'bit')}
      else{
        rxCh(bk.uuid+'c',2.9,[...cv.map(m=>[m,'rotation','z',a=>-sx(m)*.2*B(a,0,.5,2.1,2.8)]),...pg.map(m=>[m,'rotation','z',a=>-sx(m)*.17*B(a,0,.5,2.1,2.8)])]);
        rxGo(bk,()=>({P:[],f(dt,n){this.P=this.P.filter(p=>{const s=(n-p.t0)/p.d;if(s>=1){bk.remove(p.pv);return false}p.pv.visible=s>0;if(s<=0)return true;const u=s*s*(3-2*s);
            p.pv.rotation.z=p.kind?.08+1.25*Math.sin(Math.PI*u):.08+(Math.PI-.16)*u;p.s2.rotation.z=-.45*Math.sin(Math.PI*u)+.22*Math.sin(3*Math.PI*u+.6);p.pv.position.y=.0885+.004*Math.sin(Math.PI*u);return true});return this.P.length>0},end(){this.P.forEach(p=>bk.remove(p.pv))}}),
          (e,n)=>{[[0,1100,0],[260,1250,1],[520,1150,0],[820,1300,1]].forEach(([t,d,k])=>{if(e.P.length<8)e.P.push(rxPage(bk,n+250+t,d,k))})});
        rxMotes(bk,3,['#f4a9bb','#f6d77e','#9fd3a0'],.5,'bird')}}
    /* what rises from the book and fades: bits of paper (案A) or little paper birds that flap (案B); in the world's frame, from the open pages */
    function rxMotes(bk,n,cols,t1,kind){const c=rxWP(bk),s=bk.getWorldScale(new THREE.Vector3()).x/world.getWorldScale(new THREE.Vector3()).x,g=new THREE.Group();world.add(g);
      const M=[...Array(n)].map((_,k)=>{const m=new THREE.MeshBasicMaterial({color:cols[k%cols.length],transparent:true,opacity:0,side:THREE.DoubleSide,depthWrite:false}),o=new THREE.Group();
        if(kind==='bird'){const b=new THREE.Mesh(RXBD,m),wr=new THREE.Group(),wl=new THREE.Group();wr.add(new THREE.Mesh(RXW,m));wl.add(new THREE.Mesh(RXWL,m));o.add(b,wr,wl);o.userData.w=[wr,wl]}else o.add(new THREE.Mesh(RXBIT,m));
        const a=k/n*6.283+Math.random()*.6,r=(.02+Math.random()*.05)*s;o.position.set(c.x+Math.cos(a)*r,c.y+.1*s,c.z+Math.sin(a)*r);o.visible=false;g.add(o);
        return {o,m,x:o.position.x,z:o.position.z,y:o.position.y,a,t0:t1+k*(kind==='bird'?.28:.07),h:(kind==='bird'?.5:.26)+Math.random()*.12,dr:(kind==='bird'?.18:.08)*(Math.random()+.5),ph:Math.random()*6.283}});
      rxGo({},()=>({t0:0,f(dt,n2){const a=(n2-this.t0)/1000;let on=false;M.forEach(p=>{const u=(a-p.t0)/(kind==='bird'?1.9:1.6);p.o.visible=u>0&&u<1;if(!(u>0&&u<1)){if(u<=0)on=true;return}on=true;const e=1-(1-u)*(1-u);
          p.o.position.set(p.x+Math.cos(p.a)*p.dr*e+Math.sin(u*5+p.ph)*.012,p.y+p.h*e,p.z+Math.sin(p.a)*p.dr*e);p.m.opacity=Math.min(1,u*5)*(1-rxSm(.6,1,u))*.95;
          if(kind==='bird'){p.o.rotation.y=-p.a;p.o.userData.w.forEach((w,j)=>w.rotation.x=(j?1:-1)*.7*Math.sin(a*16+p.ph));p.o.scale.setScalar(Math.min(1,u*4)*2.6)}else{p.o.rotation.set(a*3+p.ph,a*2,a*4)}});return on},
        end:()=>{world.remove(g);M.forEach(p=>p.m.dispose())}}),(e,n2)=>{e.t0=n2})}
    /* 木: the tree a tap is on: a town tree (its cell's list, where the app put it) or a landmark's tree (a group): {x,z,y (its crown), g (ground), pink} in the world's frame */
    function rxTree(T,lp,up){const tg=up.find(q=>q.userData.tree);if(tg){const p=rxWP(tg),b=new THREE.Box3().setFromObject(tg),h=world.worldToLocal(b.max.clone()).y;let pk=false;const hsl={};tg.traverse(m=>{const c=m.material&&m.material.color;if(c){c.getHSL(hsl);if((hsl.h>.85||hsl.h<.02)&&hsl.s>.4&&hsl.l>.55)pk=true}});return {x:p.x,z:p.z,y:h,g:p.y,pink:pk}}
      const N=T.lay.N,C=T.lay.C,ii=Math.floor(lp.x+N/2),jj=Math.floor(lp.z+N/2),pal=LEAF[T.season]||[];let best=null,bd=.36;
      for(let a=-1;a<=1;a++)for(let b=-1;b<=1;b++){const c=C[ii+a]?.[jj+b];if(!c||c.o?.k!=='t')continue;(c.o.tr||[]).forEach(t=>{const x=c.i-N/2+t.u,z=c.j-N/2+t.v,d=Math.hypot(x-lp.x,z-lp.z);
        if(d<bd){bd=d;const s=Math.max(t.s,.92);best={x,z,g:c.e*.3,y:c.e*.3+.62*s,pink:T.season==='春'&&!t.con&&(t.col===pal[0]||t.col===pal[1])}}})}
      return best&&lp.y>best.g+.05?best:null}
    /* 桜（春）: a flurry of petals drifts down from the crown, turning as it falls, and fades */
    const RXPT=new THREE.PlaneGeometry(.034,.024);
    function rxPetals(tr){const n=46,im=new THREE.InstancedMesh(RXPT,new THREE.MeshBasicMaterial({color:'#f9b8cf',side:THREE.DoubleSide,transparent:true,depthWrite:false}),n),M=new THREE.Matrix4(),Q=new THREE.Quaternion(),E=new THREE.Euler(),S=new THREE.Vector3(1,1,1),V=new THREE.Vector3();
      const P=[...Array(n)].map(()=>{const a=Math.random()*6.283,r=Math.sqrt(Math.random())*.22;return {x:tr.x+Math.cos(a)*r,z:tr.z+Math.sin(a)*r,y:tr.y-.05-Math.random()*.25,v:.09+Math.random()*.07,w:2+Math.random()*2,ph:Math.random()*6.283,d:.9+Math.random()*.9}});
      im.renderOrder=3;im.frustumCulled=false;world.add(im);
      rxGo({},()=>({t0:0,f(dt,n2){const a=(n2-this.t0)/1000;P.forEach((p,k)=>{const t=Math.max(0,a-p.d*.25);const y=Math.max(tr.g+.008,p.y-p.v*t);const s=Math.sin(t*p.w+p.ph)*.06;
          E.set(t*p.w*.9+p.ph,t*1.3+p.ph,y>tr.g+.01?Math.sin(t*p.w)*.8:Math.PI/2);M.compose(V.set(p.x+s+t*.03,y,p.z+Math.cos(t*p.w*.7+p.ph)*.04),Q.setFromEuler(E),S);im.setMatrixAt(k,M)});
          im.instanceMatrix.needsUpdate=true;im.material.opacity=Math.min(1,a*4)*(1-rxSm(3,4,a));return a<4},end:()=>rxGone(im)}),(e,n2)=>{e.t0=n2})}
    /* 雪の木（冬）: a clump of snow drops from the branches at once, falls to the ground and bursts in a small white puff (the tree keeps its snow: what is drawn on it stays) */
    const RXSN=new THREE.IcosahedronGeometry(1,0);
    function rxSnow(tr){const g=new THREE.Group(),sm2=new THREE.MeshStandardMaterial({color:'#f6f9fc',roughness:.9,flatShading:true}),cm=rxWL(camera.position),cx=cm.x-tr.x,cz=cm.z-tr.z,cl=Math.hypot(cx,cz)||1;
      /* it drops from the lower edge of the crown on the eye's side (inside its outline, never beside it), at once */g.position.set(tr.x+cx/cl*.1,tr.y-.2,tr.z+cz/cl*.1);
      [[0,0,0,.05],[.04,-.01,.014,.036],[-.034,-.006,-.02,.034],[.008,.026,-.026,.03]].forEach(([x,y,z,r])=>{const m=new THREE.Mesh(RXSN,sm2);m.position.set(x,y,z);m.scale.setScalar(r);g.add(m)});world.add(g);
      const n=16,pf=new THREE.InstancedMesh(RXSN,new THREE.MeshBasicMaterial({color:'#eef4fa',transparent:true,depthWrite:false}),n),D=[...Array(n)].map((_,k)=>{const a=k/n*6.283+Math.random()*.3;return [Math.cos(a),.35+Math.random()*.5,Math.sin(a),.012+Math.random()*.012]});
      pf.visible=false;pf.frustumCulled=false;pf.renderOrder=3;world.add(pf);const M=new THREE.Matrix4(),Q=new THREE.Quaternion(),V=new THREE.Vector3(),S=new THREE.Vector3(),y0=g.position.y,gy=tr.g+.02;
      rxGo({},()=>({t0:0,hit:0,f(dt,n2){const a=(n2-this.t0)/1000,fall=a;let y=y0-.35*fall-.5*3.2*fall*fall;if(y<=gy){y=gy;if(!this.hit)this.hit=a}g.position.y=y;
          if(this.hit){const u=(a-this.hit)/.9;g.scale.set(1+u*.8,Math.max(.01,1-u*1.6),1+u*.8);g.visible=u<.6;pf.visible=u<1;if(u<1){D.forEach(([x,yy,z,r],k)=>{M.compose(V.set(g.position.x+x*.22*Math.sqrt(u),gy+yy*.16*Math.sin(Math.PI*Math.min(1,u*1.2)),g.position.z+z*.22*Math.sqrt(u)),Q,S.setScalar(r*1.4*(1+u)));pf.setMatrixAt(k,M)});pf.instanceMatrix.needsUpdate=true;pf.material.opacity=.85*(1-u)}}
          return !this.hit||a-this.hit<1},end:()=>{rxGone(pf);world.remove(g);sm2.dispose()}}),(e,n2)=>{e.t0=n2})}
    /* ---- the landmarks (later_list 343): each shows only its name (11) and moves for a few seconds ---- */
    const rxV=()=>new THREE.Vector3(),rxNear=(f,lp,r)=>{let b=null,bd=r;world.traverse(o=>{if(!f(o))return;const p=rxWP(o),d=Math.hypot(p.x-lp.x,p.z-lp.z);if(d<bd){bd=d;b=o}});return b};
    const rxBox=(o,r)=>()=>{const c=o.getWorldPosition(rxV()),s=r*world.getWorldScale(rxV()).x;return new THREE.Box3(c.clone().subScalar(s),c.clone().addScalar(s))};
    let RXGT=null;const rxGlowT=()=>RXGT||(RXGT=(()=>{const c=document.createElement('canvas');c.width=c.height=64;const x=c.getContext('2d'),g=x.createRadialGradient(32,32,0,32,32,32);
      g.addColorStop(0,'rgba(255,252,232,1)');g.addColorStop(.3,'rgba(255,240,190,.65)');g.addColorStop(1,'rgba(255,240,190,0)');x.fillStyle=g;x.fillRect(0,0,64,64);return new THREE.CanvasTexture(c)})());
    /* rings of sound: faint warm rings that spread from a bell and fade (facing the eye) */
    const RXRC=new THREE.RingGeometry(.9,1,48);
    function rxChime(o,R0,n=3,gap=.5){const c=rxWP(o),q=new THREE.Quaternion();rxGo({},()=>{const rs=[...Array(n)].map(()=>{const m=new THREE.Mesh(RXRC,new THREE.MeshBasicMaterial({color:'#fff3d6',transparent:true,opacity:0,depthWrite:false,side:THREE.DoubleSide}));m.visible=false;m.renderOrder=4;m.position.copy(c);world.add(m);return m});
      return {t0:0,f(dt,n2){const a=(n2-this.t0)/1000;world.getWorldQuaternion(q).invert().multiply(camera.quaternion);let on=false;rs.forEach((m,k)=>{const u=(a-k*gap)/1.5;if(u<1)on=true;m.visible=u>0&&u<1;if(!m.visible)return;m.quaternion.copy(q);m.scale.setScalar(R0*(.5+u*1.8));m.material.opacity=.5*(1-u)*Math.min(1,u*6)});return on},
        end:()=>rs.forEach(m=>{world.remove(m);m.material.dispose()})}},(e,n2)=>{e.t0=n2})}
    function rxLightDay(pd){const sp=pd.userData.rxF||(pd.userData.rxF=(()=>{const s=new THREE.Sprite(new THREE.SpriteMaterial({map:rxGlowT(),color:'#ffe9b0',transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,opacity:0}));s.visible=false;s.renderOrder=4;pd.add(s);return s})());
      rxGo(pd,()=>({t0:0,f(dt,n){const a=(n-this.t0)/1000,fl=Math.max(Math.exp(-(((a-.45)/.22)**2)),Math.exp(-(((a-1.35)/.28)**2)));sp.visible=fl>.01;sp.material.opacity=.9*fl;sp.scale.setScalar(.3+.7*fl);return a<2},
        end(){sp.visible=false}}),(e,n)=>{if(!e.t0||n-e.t0>2000)e.t0=n})}
    /* 灯台: the light sweeps once round, quickly and smoothly, and flashes bright as it comes back */
    function rxLight(pv){const sp=pv.userData.rxF||(pv.userData.rxF=(()=>{const s=new THREE.Sprite(new THREE.SpriteMaterial({map:rxGlowT(),transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,opacity:0}));s.visible=false;s.renderOrder=4;s.position.copy(pv.position);pv.parent.add(s);return s})()),D=1.7;
      rxGo(pv,()=>({t0:0,f(dt,n){const a=(n-this.t0)/1000,u=Math.min(1,a/D);rx(pv,'rotation','y',a<D?Math.PI*2*u*u*(3-2*u):0);const fl=Math.exp(-(((a-D)/.2)**2));sp.visible=fl>.01;sp.material.opacity=fl;sp.scale.setScalar(.45+1.2*fl);
          (pv.userData.lbeam||[]).forEach(m=>rx(m,'material','opacity',.3*Math.sin(Math.PI*Math.min(1,a/(D+.5)))));return a<D+.6},
        end(){rx(pv,'rotation','y',0);sp.visible=false;(pv.userData.lbeam||[]).forEach(m=>rx(m,'material','opacity',0))}}),(e,n)=>{if(!e.t0||n-e.t0>D*1000)e.t0=n})}
    /* 風車: the sails speed up, turn three times round, and slow back to their own pace */
    function rxMill(rot){const D=3.4;rxGo(rot,()=>({t0:0,f(dt,n){const a=(n-this.t0)/1000,u=Math.min(1,a/D);rx(rot,'rotation','z',a<D?-Math.PI*6*(u*u*u*(u*(u*6-15)+10)):0);return a<D},end(){rx(rot,'rotation','z',0)}}),(e,n)=>{if(!e.t0||n-e.t0>D*1000)e.t0=n})}
    /* 観覧車: the cabins sway gently one after another round the wheel, and settle */
    function rxWheel(wh){const G=wh.userData.gond||[];rxCh(wh,3.8,G.map((g,i)=>{const d=i*.1;return [g,'rotation','z',a=>.2*Math.sin((a-d)*5.2)*rxBump(a,d,d+.35,d+1.6,d+2.6),24]}))}
    /* 時計台: the hands sweep once round the face, quickly, and the bell's chime spreads from the top */
    function rxClock(F){const fm=F[0].material;
      rxGo(fm,()=>{const m0=fm.map,e0=fm.emissiveMap,[h,mi]=clockNow(F[0].userData.clockFace),put=t=>{if(fm.map!==m0&&fm.map!==t)fm.map.dispose();fm.map=t;if(e0)fm.emissiveMap=t};
        return {t0:0,last:-1,f(dt,n){const a=(n-this.t0)/1000,D=1.8,u=Math.min(1,a/D),d=Math.round(60*u*u*(3-2*u));if(a>=D){put(m0);return false}if(d!==this.last){this.last=d;put(d?clockTex(h,(mi+d)%60):m0)}return true},end(){put(m0)}}},
        (e,n)=>{if(!e.t0||n-e.t0>1800){e.t0=n;e.last=-1}});rxChime(F[0].parent===world?{getWorldPosition:v=>v.copy(F.reduce((s,f)=>s.add(f.getWorldPosition(rxV())),rxV()).multiplyScalar(1/F.length))}:F[0],.5,3,.55)}
    /* お寺の鐘: the visitor pulls the rope back, lets go, the 撞木 swings in and strikes; the bell sways a little and its sound spreads in soft rings; the log swings back and settles */
    function rxBell(bg){const sk=bg.userData.sk;if(!sk)return;const rg=sk.userData.ringer;
      rxGo(sk,()=>({t0:0,hit:0,f(dt,n){const a=(n-this.t0)/1000;let th;if(a<.8)th=.5*rxSm(0,.8,a);else if(a<1.05){const u=(a-.8)/.25;th=.5-.63*u*u}else{const b=a-1.05;th=-.13*Math.exp(-b*6)+.2*Math.sin(b*4.5)*Math.exp(-b*1.3)}
          rx(sk,'rotation','z',th);if(a>=1.05&&!this.hit){this.hit=1;rxChime(bg,.3,3,.6)}const b=Math.max(0,a-1.05);rx(bg,'rotation','z',a>1.05?-.07*Math.sin(b*6)*Math.exp(-b*1.1):0);
          if(rg)rx(rg,'rotation','z',-.2*rxSm(0,.8,a)*(a<1.05?1:Math.exp(-(a-1.05)*3)));return a<4.4},
        end(){rx(sk,'rotation','z',0);rx(bg,'rotation','z',0);if(rg)rx(rg,'rotation','z',0)}}),(e,n)=>{if(!e.t0||n-e.t0>4000){e.t0=n;e.hit=0}})}
    /* お城の旗: the pennants flap hard for a moment, the one on top most */
    function rxFlags(F){const ys=F.map(f=>rxWP(f).y),ym=Math.max(...ys);rxCh(F[0].uuid+'f',2.8,F.map((f,i)=>{const s=ys[i]>ym-.05?.6:.3,ph=i*1.7;return [f,'rotation','y',a=>s*Math.sin(a*13+ph)*rxBump(a,0,.3,1.8,2.7),40]}))}
    /* 野外ステージ: the crowd jumps twice, in a wave from one side to the other */
    function rxCrowd(C){rxCh(C[0].uuid+'c',3.6,C.map(p=>{const d=(p.position.x+.8)*.9;return [p,'position','y',a=>{const t=a-d;return t>0&&t<.64?.055*Math.abs(Math.sin(Math.PI*t/.32)):0},40]}))}
    /* 湯けむり: a soft puff of steam rises from the bath, swelling as it goes, and fades */
    function rxSteam(top){const [sp0,bx,bz]=top.userData.steam;rxGo({},()=>{const P=[...Array(6)].map((_,k)=>{const s=new THREE.Sprite(sp0.material.clone());s.material.opacity=0;s.visible=false;top.add(s);return {s,dx:(Math.random()-.5)*.25,dz:(Math.random()-.5)*.18,d:k*.13,w:Math.random()*6}});
      return {t0:0,f(dt,n){const a=(n-this.t0)/1000;let on=false;P.forEach(p=>{const u=(a-p.d)/2.6;if(u<1)on=true;const v=Math.max(0,Math.min(1,u));p.s.visible=u>0&&u<1;p.s.position.set(bx+p.dx+Math.sin(a*1.3+p.w)*.03,.1+v*.7,bz+p.dz);p.s.scale.setScalar(.22+v*.5);p.s.material.opacity=.8*Math.sin(Math.PI*v)});return on},
        end(){P.forEach(p=>{top.remove(p.s);p.s.material.dispose()})}}},(e,n)=>{e.t0=n})}
    /* the landmark part a tap is on, if it reacts: {n, bb} */
    function rxLm(T,k,i,up,top,lp){const U=top&&top.userData||{};
      if(U.crowd){const pp=up.find(q=>q.userData.person),l=top.worldToLocal(i.point.clone());if(pp&&U.crowd.includes(pp)||l.z>-.3&&!pp){rxCrowd(U.crowd);return {n:'野外ステージ',bb:rxBB(U.crowd)}}return null}
      if(k==='wheel'){const wh=up.find(q=>q.userData.gond);if(wh){rxWheel(wh);return {n:'観覧車',bb:rxBB([wh])}}return null}
      if(k==='mill'){const r=up.find(q=>q.userData.mill);if(r){rxMill(r);return {n:'風車',bb:rxBB([r])}}return null}
      if(k==='light'){const pv=rxNear(o=>!!o.userData.lbeam,lp,1.2);if(pv){if(lp.y>rxWP(pv).y-.45){rxLight(pv);return {n:'灯台',bb:rxBox(pv,.22)}}return null}
        /* by day there is no beam: the lamp blinks on twice, softly, as if being tried out */
        if(!top){top=i.object;while(top.parent&&top.parent!==world)top=top.parent;if(top.parent!==world)return null}
        let hm=null,hy=-1e9;top.traverse(m=>{if(!m.isMesh)return;const b=new THREE.Box3().setFromObject(m);if(b.max.y>hy){hy=b.max.y;hm=b}});const lb=hm||new THREE.Box3().setFromObject(top),wl=top.parent.worldToLocal(lb.getCenter(rxV())),ly=top.parent.worldToLocal(rxV(0,lb.max.y,0).add(lb.getCenter(rxV()).setY(0))).y;
        const pd=top.userData.rxPv||(top.userData.rxPv=(()=>{const g=new THREE.Group();g.position.set(wl.x,ly-.1,wl.z);top.parent.add(g);return g})());
        if(lp.y>rxWP(pd).y-.45){rxLightDay(pd);return {n:'灯台',bb:rxBox(pd,.22)}}return null}
      if(k==='clock'){const F=[];world.traverse(o=>{if(o.userData.clockFace!==undefined){const p=rxWP(o);if(Math.hypot(p.x-lp.x,p.z-lp.z)<.7)F.push(o)}});if(F.length&&lp.y>rxWP(F[0]).y-.3){rxClock(F);return {n:'時計台',bb:rxBB(F)}}return null}
      if(k==='temple'){let bg=null;top&&top.traverse(o=>{if(o.userData.bell)bg=o});if(bg){const l=bg.worldToLocal(i.point.clone());if(Math.hypot(l.x,l.z)<.3){rxBell(bg);const sk=bg.userData.sk;return {n:'お寺の鐘',bb:rxBB([bg,sk].filter(Boolean))}}}return null}
      if(k==='castle'){const F=[];top&&top.traverse(o=>{if(o.userData.flag)F.push(o)});if(F.length){const ym=Math.max(...F.map(f=>rxWP(f).y));if(lp.y>ym-.5){rxFlags(F);return {n:'お城の旗',bb:rxBB(F)}}}return null}
      if(U.steam){const l=top.worldToLocal(i.point.clone());if(Math.hypot(l.x-U.steam[1],l.z-U.steam[2])<.42){rxSteam(top);const p=(x,y,z)=>top.localToWorld(new THREE.Vector3(x,y,z));return {n:'湯けむり',bb:()=>new THREE.Box3().setFromPoints([p(U.steam[1]-.3,.07,U.steam[2]-.25),p(U.steam[1]+.3,.8,U.steam[2]+.25)])}}return null}
      return undefined}
    /* ---- vehicles, creatures, nature (later_list 343) ---- */
    /* a burst of small soft dots (water drops, spray, petals, fluff, sparks): each from p0 with its own velocity, under gravity g, fading over its life */
    function rxBurst(p0,o){const n=o.n||40,P=new Float32Array(n*3),C=new Float32Array(n*3),geo=new THREE.BufferGeometry(),col=new THREE.Color(),V=[];
      for(let k=0;k<n;k++){col.set(o.cols[k%o.cols.length]);C.set([col.r,col.g,col.b],k*3);const a=Math.random()*6.283,s=o.spread*(o.ring?1:Math.sqrt(Math.random())),up=o.up*(.6+Math.random()*.6);
        V.push([Math.cos(a)*s+(o.wx||0),up,Math.sin(a)*s+(o.wz||0),Math.random()*(o.stag||0)])}
      geo.setAttribute('position',new THREE.BufferAttribute(P,3));geo.setAttribute('color',new THREE.BufferAttribute(C,3));
      const m=new THREE.PointsMaterial({size:o.size||.035,map:rxGlowT(),vertexColors:true,transparent:true,depthWrite:false,opacity:0,blending:o.add?THREE.AdditiveBlending:THREE.NormalBlending,sizeAttenuation:true}),pts=new THREE.Points(geo,m);pts.frustumCulled=false;pts.renderOrder=4;world.add(pts);
      rxGo({},()=>({t0:0,f(dt,n2){const a=(n2-this.t0)/1000,L=o.life||1.6;V.forEach((v,k)=>{const t=Math.max(0,a-v[3]),dr=o.drag?Math.exp(-t*o.drag):1,tt=o.drag?(1-dr)/o.drag:t;P[k*3]=p0.x+v[0]*tt;P[k*3+1]=Math.max(o.floor??-9,p0.y+v[1]*tt-.5*(o.g||0)*t*t);P[k*3+2]=p0.z+v[2]*tt});
          geo.attributes.position.needsUpdate=true;m.opacity=Math.min(1,a*8)*(1-rxSm(L*.55,L,a))*(o.op||.9);return a<L},end:()=>{world.remove(pts);geo.dispose();m.dispose()}}),(e,n2)=>{e.t0=n2})}
    /* a soft glow that blooms and fades at a point of a thing (it follows it): lamps, a window */
    function rxGlow(par,lp,col,s,fn,dur){const sp=new THREE.Sprite(new THREE.SpriteMaterial({map:rxGlowT(),color:col,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,opacity:0}));sp.position.copy(lp);sp.renderOrder=4;sp.visible=false;par.add(sp);
      rxGo({},()=>({t0:0,f(dt,n){const a=(n-this.t0)/1000,v=fn(a);sp.visible=v>.01;sp.material.opacity=v;sp.scale.setScalar(s*(.7+.3*v));return a<dur},end:()=>{par.remove(sp);sp.material.dispose()}}),(e,n)=>{e.t0=n})}
    /* the two ends of a vehicle along its length, in its own frame, a little above its middle */
    function rxEnds(g){g.updateMatrixWorld(true);const b=new THREE.Box3(),v=new THREE.Vector3(),inv=g.matrixWorld.clone().invert();g.traverse(m=>{if(!m.isMesh||!m.geometry)return;m.geometry.computeBoundingBox();const bb=m.geometry.boundingBox;
        for(let k=0;k<8;k++){v.set(k&1?bb.max.x:bb.min.x,k&2?bb.max.y:bb.min.y,k&4?bb.max.z:bb.min.z).applyMatrix4(m.matrixWorld).applyMatrix4(inv);b.expandByPoint(v)}});
      const c=b.getCenter(new THREE.Vector3()),s=b.getSize(new THREE.Vector3()),y=b.min.y+s.y*.42,X=s.x>=s.z;
      return {f:X?[new THREE.Vector3(b.max.x+.004,y,c.z-s.z*.28),new THREE.Vector3(b.max.x+.004,y,c.z+s.z*.28)]:[new THREE.Vector3(c.x-s.x*.28,y,b.max.z+.004),new THREE.Vector3(c.x+s.x*.28,y,b.max.z+.004)],
        r:X?[new THREE.Vector3(b.min.x-.004,y,c.z-s.z*.28),new THREE.Vector3(b.min.x-.004,y,c.z+s.z*.28)]:[new THREE.Vector3(c.x-s.x*.28,y,b.min.z-.004),new THREE.Vector3(c.x+s.x*.28,y,b.min.z-.004)],w:Math.min(s.x,s.z)}}
    /* 電車: its lights blink twice; 車: its lamps flash once (チカッ) */
    function rxLamps(g,train){const E=rxEnds(g),s=E.w*(train?2.2:2.6),blink=train?a=>Math.max(Math.exp(-(((a-.25)/.12)**2)),Math.exp(-(((a-.75)/.12)**2))):a=>Math.exp(-(((a-.2)/.1)**2));
      E.f.forEach(p=>rxGlow(g,p,'#fff4d6',s,blink,1.2));E.r.forEach(p=>rxGlow(g,p,train?'#fff4d6':'#ff8a7a',s*(train?1:.7),blink,1.2))}
    /* 屋形船: its lanterns (the small red ones on it) swing */
    function rxLanterns(b){const L=[],hsl={};b.traverse(m=>{const c=m.isMesh&&m.material&&m.material.color;if(!c)return;c.getHSL(hsl);m.geometry.computeBoundingSphere();if((hsl.h<.05||hsl.h>.95)&&hsl.s>.5&&m.geometry.boundingSphere.radius<.03)L.push(m)});
      rxCh(b.uuid+'l',3,L.map((m,i)=>[m,'position','x',a=>.008*Math.sin(a*6+i*.9)*rxBump(a,0,.3,1.8,2.8),30]));return L.length}
    /* rings on the water at a point */
    function rxRings(c,R0){rxGo({},()=>{const rs=[0,1,2].map(()=>{const m=new THREE.Mesh(RXRG,new THREE.MeshBasicMaterial({color:'#ffffff',transparent:true,opacity:0,depthWrite:false}));m.position.set(c.x,c.y+.006,c.z);m.renderOrder=3;m.visible=false;world.add(m);return m});
      return {t0:0,f(dt,n){const a=(n-this.t0)/1000;rs.forEach((m,k)=>{const u=(a-k*.35)/1.8;m.visible=u>0&&u<1;if(!m.visible)return;m.scale.setScalar(R0*(.35+u*1.4));m.material.opacity=.55*(1-u)*Math.min(1,u*6)});return a<2.6},end:()=>rs.forEach(m=>{world.remove(m);m.material.dispose()})}},(e,n)=>{e.t0=n})}
    /* 鯉: the koi of the garden pond swim over to where the water was touched (turning toward it), and rings spread there */
    function rxKoi(lp){const K=world.children.filter(o=>o.userData.rvStill&&o.userData.nosnow&&o.children.length>=2&&o.children[0].geometry&&o.children[0].geometry.type==='SphereGeometry'&&Math.hypot(o.position.x-lp.x,o.position.z-lp.z)<1.2);if(!K.length)return null;
      const off=(g,k)=>{const w=g.userData.rxw&&g.userData.rxw[k];return w?w.off:0};
      K.forEach((g,i)=>{const d=i*.15;rxGo(g,()=>({t0:0,f(dt,n){const a=(n-this.t0)/1000,E=rxBump(a,d,d+1.1,2.6,3.8),bx=g.position.x-off(g,'positionx'),bz=g.position.z-off(g,'positionz'),dx=lp.x-bx,dz=lp.z-bz,L=Math.hypot(dx,dz)||1,r=Math.max(0,L-.05-.03*i)/L;
          rx(g,'position','x',dx*r*E);rx(g,'position','z',dz*r*E);const ya=Math.atan2(-dz,dx)-(g.rotation.y-off(g,'rotationy'));rx(g,'rotation','y',Math.atan2(Math.sin(ya),Math.cos(ya))*Math.min(1,E*1.6));return a<3.9},
        end(){rx(g,'position','x',0);rx(g,'position','z',0);rx(g,'rotation','y',0)}}),(e,n)=>{e.t0=n})});rxRings(lp,.12);return K}
    /* アヒル: the ducks of the farm's pond swim away from the touch, then drift back */
    function rxDucks(top,i){const D=top.children.filter(o=>o.isGroup&&o.children.length<=4&&o.children.some(m=>m.geometry&&m.geometry.type==='ConeGeometry')&&o.position.y<.12);if(!D.length)return null;const l=top.worldToLocal(i.point.clone());
      D.forEach(d=>{const dx=d.position.x-l.x,dz=d.position.z-l.z,L=Math.hypot(dx,dz)||1,s=.1/L;rxCh(d,3.6,[[d,'position','x',a=>dx*s*rxBump(a,0,.7,1.6,3.4)],[d,'position','z',a=>dz*s*rxBump(a,0,.7,1.6,3.4)]])});return D}
    /* 空の鳥: the birds scatter out from the touch, then come back to their way */
    function rxBirds(lp){const B=[];world.traverse(o=>{if(o.userData.bird&&o.visible)B.push(o)});B.forEach((b,k)=>{const p=rxWP(b),dx=p.x-lp.x,dz=p.z-lp.z,L=Math.hypot(dx,dz)||1,s=Math.min(.7,.35+.2/L)/L,d=k*.04;
        rxCh(b,3.2,[[b,'position','x',a=>dx*s*rxBump(a,d,d+.5,1.4,3)],[b,'position','z',a=>dz*s*rxBump(a,d,d+.5,1.4,3)],[b,'position','y',a=>.18*rxBump(a,d,d+.4,1.3,3)]])});return B.length?B:null}
    /* 牧場の動物: it lifts its head and looks round toward the eye (its head or neck held up from grazing, the body turned a little) */
    function rxFarm(A){const L=A.worldToLocal(camera.position.clone()),yw=Math.max(-.6,Math.min(.6,Math.atan2(-L.z,L.x)*.5)),H=A.children.filter(o=>o.isGroup&&o.position.x>.02);
      rxGo(A,()=>({t0:0,f(dt,n){const a=(n-this.t0)/1000,E=rxBump(a,0,.8,2.6,3.6);rx(A,'rotation','y',yw*E);H.forEach(h=>{const w=h.userData.rxw&&h.userData.rxw.rotationz,base=w&&h.rotation.z===w.v?h.rotation.z-w.off:h.rotation.z;rx(h,'rotation','z',Math.max(0,-base)*E)});return a<3.7},
        end(){rx(A,'rotation','y',0);H.forEach(h=>rx(h,'rotation','z',0))}}),(e,n)=>{e.t0=n})}
    /* 鯨: a spout of spray goes up from it and falls in a fine mist */
    function rxSpout(lp){const p=new THREE.Vector3(lp.x,Math.max(lp.y,.02),lp.z);rxBurst(p,{n:60,cols:['#ffffff','#eaf6ff','#dff0fb'],spread:.12,up:1.5,g:2.6,life:2.2,size:.045,stag:.35,floor:.02,op:.85});rxBurst(p,{n:14,cols:['#ffffff'],spread:.25,up:.25,g:0,life:2.6,size:.16,stag:.5,op:.35,drag:1.5})}
    /* 滝: spray bursts up at the foot of the fall */
    function rxSplash(lp){world.updateMatrixWorld(true);const c=world.worldToLocal(camera.position.clone()),d=c.clone().sub(lp).setY(0).normalize().multiplyScalar(.08),o=new THREE.Vector3(lp.x+d.x,lp.y,lp.z+d.z);
      const R=new THREE.Raycaster(world.localToWorld(o.clone()),new THREE.Vector3(0,-1,0).transformDirection(world.matrixWorld));R.far=50;R.camera=camera;const h=R.intersectObject(world,true).filter(h=>h.object.isMesh).pop();
      const b=h?world.worldToLocal(h.point.clone()):new THREE.Vector3(lp.x,lp.y-.3,lp.z);b.y+=.02;rxBurst(b,{n:56,cols:['#ffffff','#eef8ff'],spread:.35,up:.9,g:2.4,life:1.8,size:.04,stag:.6,floor:b.y-.01});rxBurst(b,{n:10,cols:['#ffffff'],spread:.3,up:.2,life:2.4,size:.18,stag:.6,op:.3,drag:1.2});return b}
    /* 竹林: a gust goes through: bamboo leaves blow across it and away (its culms are drawn in one piece with the town, so they stay) */
    function rxGust(lp,T){const c=world.worldToLocal(camera.position.clone()),d=c.clone().sub(lp).setY(0).normalize(),wx=-d.z*.5,wz=d.x*.5,lf=T.season==='秋'?['#9fbf4a','#c9b24a']:T.season==='冬'?['#7fae6a','#ffffff']:['#5fa848','#7fc35a','#9fd26c'];
      rxBurst(new THREE.Vector3(lp.x-wx*.8,lp.y+.25,lp.z-wz*.8),{n:50,cols:lf,spread:.3,up:.12,wx:wx*1.2,wz:wz*1.2,g:.15,life:2.8,size:.085,stag:.9,op:1})}
    /* 花畑: petals and seed fluff lift from the flowers and drift away */
    function rxFlowers(lp,T){const cl={春:['#f9b8cf','#fff4a8','#ffffff'],夏:['#ffd25a','#ff9f6b','#ffffff'],秋:['#f4a0c4','#ffffff','#e8b84a'],冬:['#ffffff','#eef4fa']}[T.season]||['#ffffff'];
      rxBurst(new THREE.Vector3(lp.x,lp.y+.03,lp.z),{n:40,cols:cl,spread:.18,up:.35,wx:.08,g:-.02,life:3,size:.06,stag:.8,drag:.6})}
    /* 夜の家: one or two of the house's dark windows near the touch light up warmly, stay a while and ease off again; the light is laid on the pane itself (a copy of its glass, drawn just in front), so no roof or wall can cut it */
    const RXGLD=new THREE.Color('#3a4f80').getHex(),RXGLL=new THREE.Color('#ffe2b0').getHex();
    function rxWindow(i){const p=i.point.clone(),cam=camera.position,V=()=>new THREE.Vector3(),tri=[];world.updateMatrixWorld(true);
      world.traverse(m=>{if(!m.isMesh||!m.visible||Array.isArray(m.material)||!m.material||!m.material.color)return;const h=m.material.color.getHex(),ei=m.material.emissiveIntensity||0,dk=h===RXGLD&&!(m.material.emissive&&m.material.emissive.getHex()&&ei>0);if(!dk&&!(h===RXGLL&&ei>=.5))return;
        const g=m.geometry,pos=g.attributes.position,ix=g.index;if(!pos)return;if(!g.boundingSphere)g.computeBoundingSphere();const bs=g.boundingSphere.clone().applyMatrix4(m.matrixWorld);if(bs.center.distanceTo(p)>bs.radius+.5)return;
        const n3=(ix?ix.count:pos.count)/3,A=V(),B=V(),C=V(),e1=V(),e2=V();
        for(let t=0;t<n3;t++){const q=k=>ix?ix.getX(3*t+k):3*t+k;A.fromBufferAttribute(pos,q(0)).applyMatrix4(m.matrixWorld);B.fromBufferAttribute(pos,q(1)).applyMatrix4(m.matrixWorld);C.fromBufferAttribute(pos,q(2)).applyMatrix4(m.matrixWorld);
          const ce=A.clone().add(B).add(C).divideScalar(3);if(ce.distanceTo(p)>.35)continue;const n=e1.subVectors(B,A).cross(e2.subVectors(C,A));if(n.lengthSq()<1e-12)continue;n.normalize();if(n.dot(cam.clone().sub(ce))<=0)continue;
          tri.push({m,dk,ce,n:n.clone(),v:[A.clone(),B.clone(),C.clone()]})}});
      /* a pane: the triangles of one mesh in the seed's plane, within a window's reach of it */
      const pane=sd=>{const pl=tri.filter(t=>t.m===sd.m&&t.n.dot(sd.n)>.99&&Math.abs(t.ce.clone().sub(sd.ce).dot(sd.n))<.002&&t.ce.distanceTo(sd.ce)<.2),out=[sd],near=(a,b)=>a.v.some(x=>b.v.some(y=>x.distanceTo(y)<.015));
        /* grown by touch: the two halves either side of a glazing bar join, the next window (a frame's width away) never does */
        for(let k=0;k<out.length;k++)pl.forEach(t=>{if(!out.includes(t)&&near(t,out[k]))out.push(t)});return out};
      const pick=(dk,skip)=>tri.filter(t=>t.dk===dk&&!skip.includes(t)).sort((a,b)=>a.ce.distanceTo(p)-b.ce.distanceTo(p))[0];
      let dk=true,s0=pick(true,[]);if(!s0){dk=false;s0=pick(false,[])}if(!s0)return false;
      const ps=[pane(s0)];{const s1=pick(dk,ps[0]);if(s1&&s1.ce.distanceTo(s0.ce)<.35&&Math.random()<.6)ps.push(pane(s1))}
      ps.forEach((P,k)=>{const arr=[];P.forEach(t=>t.v.forEach(v=>{const l=world.worldToLocal(v.clone());arr.push(l.x,l.y,l.z)}));const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(arr,3));
        /* warm, never a white blaze: a dark pane comes up to about a lit window's tone; where every pane near is lit already, one only brightens a touch, warmer */
        const mt=new THREE.MeshBasicMaterial({color:dk?'#f2c98c':'#ff9a40',transparent:true,opacity:0,depthWrite:false,blending:dk?THREE.NormalBlending:THREE.AdditiveBlending,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2,side:THREE.DoubleSide}),me=new THREE.Mesh(g,mt);me.renderOrder=3;me.visible=false;world.add(me);
        const d0=k*.45,pk=dk?.82:.28;
        rxGo({},()=>({t0:0,f(dt,n){const a=(n-this.t0)/1000-d0,v=rxSm(0,.6,a)*(1-rxSm(3,4.2,a))*pk;me.visible=v>.01;mt.opacity=v;return a<4.4},end:()=>{world.remove(me);g.dispose();mt.dispose()}}),(e,n)=>{e.t0=n})});
      return true}
    /* 夜の花火: one more shell goes up from the barge and opens */
    const RXFW=[['#ffd27a','#fff2c8'],['#ff7aa8','#ffe0ec'],['#8dff9a','#eaffe8'],['#ffb05c','#fff0d8']];
    function rxShell(){let b=null;world.traverse(o=>{if(o.userData.barge)b=o});if(!b)return null;const p=rxWP(b),top=new THREE.Vector3(p.x+(Math.random()-.5)*.4,p.y+1.7+Math.random()*.3,p.z+(Math.random()-.5)*.4),cs=RXFW[Math.floor(Math.random()*RXFW.length)];
      rxBurst(p.clone().setY(p.y+.05),{n:10,cols:['#fff2c8'],spread:.01,up:(top.y-p.y)/.9/.9,wx:(top.x-p.x)/.9,wz:(top.z-p.z)/.9,g:0,life:.95,size:.05,stag:.12,add:true});
      rxGo({},()=>({t0:0,b:0,f(dt,n){const a=(n-this.t0)/1000;if(a>.9&&!this.b){this.b=1;rxBurst(top,{n:90,cols:cs,spread:.75,up:.05,ring:true,g:.35,drag:1.6,life:2.2,size:.07,add:true,op:1})}return a<1},end(){}}),(e,n)=>{e.t0=n});return b}
    /* the box round some things, in the scene's frame, as they are now (for the name tag of 11 and for keeping a card off them) */
    const rxBB=os=>()=>{const b=new THREE.Box3();os.forEach(o=>b.expandByObject(o));return b};
    const rxTB=tr=>{const p=(x,y,z)=>world.localToWorld(new THREE.Vector3(x,y,z));return ()=>new THREE.Box3().setFromPoints([p(tr.x-.18,tr.g,tr.z-.18),p(tr.x+.18,tr.y+.04,tr.z+.18)])};
    /* a tap that opened a card: the thing under it reacts, if it is one of these. Gives what reacted ({n: its short name, bb: its box}) or nothing */
    const rxPB=(lp,r)=>()=>{const c=world.localToWorld(lp.clone()),s=r*world.getWorldScale(rxV()).x;return new THREE.Box3(c.clone().subScalar(s),c.clone().addScalar(s))};
    const RXCHIM=false;/* 煙突: a puff from the chimney only once the chimney's smoke (案2) is adopted */
    function poke(T,f){if(reduce.matches||!T||!f)return null;const k=f.k,tt=x=>(CARD[x]&&CARD[x].t)||null,night=T.time==='夜'||T.time==='夕方';
      if(k==='birds'&&f.pt){const B=rxBirds(world.worldToLocal(f.pt().clone()));return B?{n:'鳥',bb:rxBB(B)}:null}
      if(k==='fireworks'){const b=rxShell();return b?{n:'花火',bb:rxBB([b])}:null}
      const i=f.i;if(!i)return null;const up=[];for(let q=i.object;q&&q!==world;q=q.parent)up.push(q);const top=up[up.length-1],lp=rxWL(i.point);
      const b=up.find(q=>q.userData.boat||q.userData.yakata||q.userData.barge);if(b){rxBoat(b);if(b.userData.yakata)rxLanterns(b);if(b.userData.barge&&night)rxShell();return {n:tt(k)||'ふね',bb:rxBB([b])}}
      const A=up.find(q=>q.userData.sp);if(A&&rxAnimal(A))return {n:tt(k)||'どうぶつ',bb:rxBB([A])};
      const tr=up.find(q=>q.userData.train);if(tr){rxLamps(tr,true);return {n:'電車',bb:rxBB([tr])}}
      const car=up.find(q=>q.userData.rvCar);if(car||/^car_/.test(k)&&k!=='car_ambulance'){const g=car||up.find(q=>q.isGroup&&q.parent===top)||up[0];rxLamps(g,false);return {n:'車',bb:rxBB([g])}}
      if(k==='hall_fountain'){let jt=null;top.traverse(o=>{if(o.userData.jet)jt=o});if(jt){rxJet(jt);return {n:'噴水',bb:f.pt&&f.pt.bb||rxBB([jt])}}return null}
      if(k==='fountain'&&top.userData.rvLm){const l=top.worldToLocal(i.point.clone());if(Math.hypot(l.x,l.z)<.55){rxFountain(top);return {n:'噴水',bb:f.pt&&f.pt.bb||rxBB([top])}}return null}
      if(k==='library'){const bk=top.children.find(o=>o.userData.book);if(bk){const l=bk.worldToLocal(i.point.clone());if(Math.hypot(l.x,l.z)<.2){rxBook(bk);return {n:'本の像',bb:rxBB([bk])}}}return null}
      {const r=rxLm(T,k,i,up,top,lp);if(r!==undefined)return r}
      if(k==='an_duck'||k==='farm'){const D=rxDucks(top,i);if(D&&(k==='an_duck'||D.some(d=>d.getWorldPosition(rxV()).distanceTo(i.point)<.35*world.getWorldScale(rxV()).x)))return {n:'アヒル',bb:rxBB(D)};return null}
      if(k==='an_horse'||k==='an_sheep'||k==='an_cow'){const F=up.find(q=>q.isGroup&&q.parent===top);if(F){rxFarm(F);return {n:tt(k)||'牧場の動物',bb:rxBB([F])}}return null}
      if(k==='pond'){const K=rxKoi(lp);return K?{n:'鯉',bb:rxPB(lp,.25)}:null}
      if(k==='whale'){rxSpout(lp);return {n:'クジラ',bb:rxPB(lp,.3)}}
      if(k==='fall'){const p=rxSplash(lp);return {n:'滝',bb:rxPB(p,.3)}}
      if(k==='bamboo'){rxGust(lp,T);return {n:'竹林',bb:rxPB(lp,.35)}}
      if((k==='flowers'||/^fl_/.test(k))&&T.season!=='冬'){rxFlowers(lp,T);return {n:'花畑',bb:rxPB(lp,.2)}}
      if(night&&/^(house|b_house|b_apt|b_shop)$/.test(k)){rxWindow(i);return {n:'家の明かり',bb:rxPB(lp,.15)}}
      if(k==='park'||k==='lot_park'){const S=rxSwing(lp);if(S.length)return {n:'ブランコ',bb:rxBB(S)}}
      if(T.season==='春'||T.season==='冬'){const tr=(k==='tree'||k==='snow'||k==='forest'||up.some(q=>q.userData.tree))?rxTree(T,lp,up):null;
        if(tr){if(T.season==='冬'){rxSnow(tr);return {n:'雪の木',bb:rxTB(tr)}}if(tr.pink){rxPetals(tr);return {n:'桜',bb:rxTB(tr)}}}}
      return null}
