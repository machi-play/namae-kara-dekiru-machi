// node wlog.js html towns.json [laps]  (env LRV, LRT lead s (0 = old timing), TIME): animtest plus a log of every car wait at a crossing (reason, length) and of every warning (lead before the train reaches the road, tail after it leaves)
// node animtest.js html towns.json [laps] : drive the app's animation by hand (window.__simHold) over N train periods (16 ms steps) and count
// frames where a road car overlaps the train or a crossing gate (car: its oriented box; train and gates: boxes in the station's frame)
const L=require('./lib.js'),fs=require('fs');
const [HTML,TOWNS,LAPS]=process.argv.slice(2);const towns=JSON.parse(fs.readFileSync(TOWNS,'utf8'));
(async()=>{const b=await L.launch();let p=null,k=0;
 for(const [n,bd] of towns){if(k++%6===0){if(p)await p.close();p=await L.open(b,HTML,{width:300,height:200});await p.evaluate(([t,v,l,f,d])=>{window.__simHold=1;window.__TIME=t;window.__LRV=v;window.__LRT=l;window.__FXF=+(f||0);window.__DBGW=+(d||0)},[process.env.TIME||'',+(process.env.LRV||0),+(process.env.LRT||0),process.env.FXF||0,process.env.DBGW||0])}
  const r=await p.evaluate(([n,bd,laps])=>{const THREE=window.__THREE;window.__lms=[];window.__mk(n,bd,Object.assign({lm:'station'},window.__TIME?{time:window.__TIME}:{},window.__FXF?{fx:['traffic']}:{}));const W=window.__world;W.updateMatrixWorld(true);
   const st=window.__lms.find(l=>l[0]==='station');const g=W.children.find(o=>o.isGroup&&Math.abs(o.position.x-st[1])<1e-6&&Math.abs(o.position.z-st[3])<1e-6);if(!g)return {n,bd,err:'nogroup'};
   const isTrain=m=>{const M=Array.isArray(m.material)?m.material[0]:m.material;return !!(M&&M.clippingPlanes&&M.clippingPlanes.length)};
   let tr=null;{const anim0=window.__getAnim();const kids=[];g.traverse(o=>{if(o.isGroup&&o!==g)kids.push([o,0])});for(let q=0;q<12;q++){anim0.forEach(f=>{try{f(100000+q*1500)}catch(e){}});kids.forEach(k=>{if(k[2]!==undefined&&Math.abs(k[0].position.x-k[2])>.05)k[1]++;k[2]=k[0].position.x})}const mv=kids.filter(k=>k[1]>=3&&k[0].children.some(c=>c.isMesh));mv.sort((a,b)=>{const n=o=>{let c=0;o.traverse(()=>c++);return c};return n(b[0])-n(a[0])});tr=mv.length?mv[0][0]:null}const arms=[];g.traverse(o=>{if(o.isGroup&&o.userData.e!==undefined)arms.push(o)});
   const cars=W.children.filter(o=>o.userData.nosnow===1&&o.rotation.order==='YXZ');
   const inv=new THREE.Matrix4();const anim=window.__getAnim();const PER=(window.__R3&&0)||20000;
   const loc=(o)=>{inv.copy(g.matrixWorld).invert();const bb=new THREE.Box3().setFromObject(o);return bb.applyMatrix4(inv)};
   /* each car's own box (in its unrotated frame) once */
   const cb=cars.map(c=>{const q=c.quaternion.clone(),ps=c.position.clone();c.quaternion.identity();c.position.set(0,0,0);c.updateMatrixWorld(true);const bb=new THREE.Box3().setFromObject(c);c.quaternion.copy(q);c.position.copy(ps);c.updateMatrixWorld(true);return bb});
   const corners=(bb,M)=>{const o=[];for(const x of [bb.min.x,bb.max.x])for(const y of [bb.min.y,bb.max.y])for(const z of [bb.min.z,bb.max.z])o.push(new THREE.Vector3(x,y,z).applyMatrix4(M));return o};
   const hit=(P,A)=>{/* P: 8 corners of a car (station frame), A: Box3 (station frame); SAT in xz with the box's axes and the car's two axes, plus y */
     const ys=P.map(v=>v.y);if(Math.max(...ys)<A.min.y||Math.min(...ys)>A.max.y)return false;
     const Q=[[A.min.x,A.min.z],[A.max.x,A.min.z],[A.max.x,A.max.z],[A.min.x,A.max.z]],C=P.map(v=>[v.x,v.z]);
     const ax=[[1,0],[0,1],[P[4].x-P[0].x,P[4].z-P[0].z],[P[1].x-P[0].x,P[1].z-P[0].z],[P[2].x-P[0].x,P[2].z-P[0].z]];
     for(const a of ax){const l=Math.hypot(a[0],a[1]);if(l<1e-9)continue;const pr=pts=>pts.map(q=>(q[0]*a[0]+q[1]*a[1])/l);const p1=pr(C),p2=pr(Q);if(Math.max(...p1)<Math.min(...p2)-1e-4||Math.max(...p2)<Math.min(...p1)-1e-4)return false}return true};
   const XC=window.__XC||[],CARS=window.__CARS||[],xAt=window.__R3.trainX||(()=>0),hz=(window.__tHL||0)+.3;const WL=[],WN=[],ep=new Map(),xe=new Map();let onTr=0;
   const tArr=(t,lx)=>{for(let k=0;k<=400;k++)if(Math.abs(xAt(t+k*50)-lx)<hz)return k*50;return 1e9};
   const T0=200000;let ow=0,ct=0,cg=0,frames=0,carsOnXing=0,closedFrames=0;const ex=[];
   for(let t=T0;t<T0+laps*PER;t+=16){anim.forEach(f=>{try{f(t)}catch(e){}});frames++;
     XC.forEach(X=>{let e=xe.get(X);const inz=Math.abs(xAt(t)-X.lx)<hz;if(X.w&&!e){e={t0:t,tz:null,tx:null,hid:0};xe.set(X,e)}if(e){if(inz&&e.tz==null){e.tz=t;/* a car with any part over the track (its centre .21-.79 into the crossing) as the train reaches the road */CARS.forEach(c=>{if(c.seg.c===X.c&&!c.seg.kind&&c.car.visible&&c.s>.21&&c.s<.79)onTr++})}if(!inz&&e.tz!=null&&e.tx==null)e.tx=t;if(e.tz==null&&!window.__TRV)e.hid+=16;
       if(!X.w){if(t>T0+3000)WN.push({lead:e.tz!=null?e.tz-e.t0:null,tail:e.tx!=null?t-e.tx:null,hid:e.hid,len:t-e.t0});xe.delete(X)}}});
     if(window.__DBGW)CARS.forEach(c=>{const sg=c.seg,X0=XC[0];(c.hist=c.hist||[]).push([t,sg.c.i,sg.c.j,sg.din,sg.dout,sg.kind||'',+c.s.toFixed(3),c.why,c.rev||0,c.out||0,c.mv?1:0,X0?(X0.w?1:0)+''+(X0.cl?1:0):'',X0?X0.c.i+','+X0.c.j:'',+xAt(t).toFixed(2)]);if(c.hist.length>200)c.hist.shift()});
     CARS.forEach(c=>{const waiting=!!(c.why&&c.xq&&c.car.visible);let e=ep.get(c);
       if(waiting){const X=XC.find(q=>q.c===c.xq);let r=c.why;if(r==='xw'){r=c.xq.xcl?'gates':X&&!X.w?'armsUp':!window.__TRV?'hidden':'visible'}else if(r==='jct'||r==='dead')r='junction';else if(r==='blk')r='ahead';else if(r==='xta')r='beforeAlarm';
         if(!e||e.xq!==c.xq){if(e)WL.push(e);e={xq:c.xq,t0:t,r0:r,cats:{},ta:X?tArr(t,X.lx):1e9};ep.set(c,e)}e.cats[r]=(e.cats[r]||0)+16;e.t1=t}
       else if(e){WL.push(e);ep.delete(c)}});if(frames%2)continue;W.updateMatrixWorld(true);inv.copy(g.matrixWorld).invert();
     const TB=tr&&tr.visible?loc(tr):null;if(TB){TB.min.y=Math.max(TB.min.y,.07)}/* the train's body above the rail heads (wheels run in the flangeways) */
     const AB=arms.map(a=>loc(a));if(TB)arms.forEach(a=>{if(TB.min.x<a.userData.lx+.3&&TB.max.x>a.userData.lx-.3&&Math.abs(a.rotation.z)>.1)ow++})/* the train on the road (.25 either side of the crossing's centre line, and .05 more) with an arm not down */;if(arms.some(a=>Math.abs(a.rotation.z)<.05))closedFrames++;
     cars.forEach((c,i)=>{if(!c.visible)return;const M=new THREE.Matrix4().multiplyMatrices(inv,c.matrixWorld);const P=corners(cb[i],M);
       if(TB&&hit(P,TB)){ct++;if(!window.__dbgDone&&window.__DBGW){window.__dbgDone=1;const cc=CARS.find(q=>q.car===c);ex.push(['trace',(cc&&cc.hist||[]).slice(-60)])}if(ex.length<6)ex.push(['train',t,P[0].toArray().map(x=>+x.toFixed(2))])}
       AB.forEach((A,ai)=>{if(hit(P,A)){cg++;if(ex.length<6)ex.push(['gate',t,P.map(v=>[+v.x.toFixed(2),+v.z.toFixed(2)]).filter((_,q)=>q%2==0),[A.min.x,A.min.y,A.min.z,A.max.x,A.max.y,A.max.z].map(x=>+x.toFixed(3)),+arms[ai].rotation.z.toFixed(2)])}})})}
   ep.forEach(e=>WL.push(e));const fx=window.__FX||[];return {n,bd,onTrack:onTr,fx:fx.includes('traffic')?'traffic':'',waits:WL.filter(e=>e.t0>T0+3000).map(e=>({len:e.t1-e.t0+16,r0:e.r0,cats:e.cats,ta:e.ta})),warns:WN,trFound:!!tr,trBox:tr?(()=>{const B=loc(tr);return [B.min.x,B.min.y,B.min.z,B.max.x,B.max.y,B.max.z].map(x=>+x.toFixed(3))})():null,cars:cars.length,arms:arms.length,frames,carTrain:ct,carGate:cg,gateOpenWithTrainOnXing:ow,closedFrames,ex}},[n,bd,+(LAPS||2)]);
  console.log(JSON.stringify(r))}
 await b.close()})();
