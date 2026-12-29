// node xsim.js html towns.json [laps] (from later_rail/tools/animtest.js; a period of 23 s) : drive the app's animation by hand (window.__simHold) over N train periods (16 ms steps) and count
// frames where a road car overlaps the train or a crossing gate (car: its oriented box; train and gates: boxes in the station's frame)
const L=require('./lib.js'),fs=require('fs');
const [HTML,TOWNS,LAPS]=process.argv.slice(2);const towns=JSON.parse(TOWNS);
(async()=>{const b=await L.launch();let p=null,k=0;
 for(const [n,bd] of towns){if(k++%6===0){if(p)await p.close();p=await L.open(b,HTML,{width:300,height:200});p.errs=p.errs||[];await p.evaluate(t=>{window.__simHold=1;window.__TIME=t},process.env.TIME||'')}
  await p.evaluate(([n,bd])=>{window.__lms=[];window.__mk(n,bd,Object.assign({lm:'station'},window.__TIME?{time:window.__TIME}:{}))},[n,bd]);
  /* the current app may build the town a slice at a time: wait until it is whole */await p.waitForFunction(()=>window.__R3&&!window.__R3.busy,null,{timeout:120000});
  const r=await p.evaluate(([n,bd,laps])=>{const THREE=window.__THREE;const W=window.__world;W.updateMatrixWorld(true);
   const st=window.__lms.find(l=>l[0]==='station');const g=W.children.find(o=>o.isGroup&&Math.abs(o.position.x-st[1])<1e-6&&Math.abs(o.position.z-st[3])<1e-6);if(!g)return {n,bd,err:'nogroup'};
   const isTrain=m=>{const M=Array.isArray(m.material)?m.material[0]:m.material;return !!(M&&M.clippingPlanes&&M.clippingPlanes.length)};
   let tr=null;{const anim0=window.__getAnim();const kids=[];g.traverse(o=>{if(o.isGroup&&o!==g)kids.push([o,0])});for(let q=0;q<12;q++){anim0.forEach(f=>{try{f(100000+q*1500)}catch(e){}});kids.forEach(k=>{if(k[2]!==undefined&&Math.abs(k[0].position.x-k[2])>.05)k[1]++;k[2]=k[0].position.x})}const mv=kids.filter(k=>k[1]>=3&&k[0].children.some(c=>c.isMesh));mv.sort((a,b)=>{const n=o=>{let c=0;o.traverse(()=>c++);return c};return n(b[0])-n(a[0])});tr=mv.length?mv[0][0]:null}const arms=[];g.traverse(o=>{if(o.isGroup&&o.userData.e!==undefined)arms.push(o)});
   const cars=W.children.filter(o=>o.userData.nosnow===1&&o.rotation.order==='YXZ');
   const inv=new THREE.Matrix4();const anim=window.__getAnim();const PER=23000;
   const loc=(o)=>{inv.copy(g.matrixWorld).invert();const bb=new THREE.Box3().setFromObject(o);return bb.applyMatrix4(inv)};
   /* each car's own box (in its unrotated frame) once */
   const cb=cars.map(c=>{const q=c.quaternion.clone(),ps=c.position.clone();c.quaternion.identity();c.position.set(0,0,0);c.updateMatrixWorld(true);const bb=new THREE.Box3().setFromObject(c);c.quaternion.copy(q);c.position.copy(ps);c.updateMatrixWorld(true);return bb});
   const corners=(bb,M)=>{const o=[];for(const x of [bb.min.x,bb.max.x])for(const y of [bb.min.y,bb.max.y])for(const z of [bb.min.z,bb.max.z])o.push(new THREE.Vector3(x,y,z).applyMatrix4(M));return o};
   const hit=(P,A)=>{/* P: 8 corners of a car (station frame), A: Box3 (station frame); SAT in xz with the box's axes and the car's two axes, plus y */
     const ys=P.map(v=>v.y);if(Math.max(...ys)<A.min.y||Math.min(...ys)>A.max.y)return false;
     const Q=[[A.min.x,A.min.z],[A.max.x,A.min.z],[A.max.x,A.max.z],[A.min.x,A.max.z]],C=P.map(v=>[v.x,v.z]);
     const ax=[[1,0],[0,1],[P[4].x-P[0].x,P[4].z-P[0].z],[P[1].x-P[0].x,P[1].z-P[0].z],[P[2].x-P[0].x,P[2].z-P[0].z]];
     for(const a of ax){const l=Math.hypot(a[0],a[1]);if(l<1e-9)continue;const pr=pts=>pts.map(q=>(q[0]*a[0]+q[1]*a[1])/l);const p1=pr(C),p2=pr(Q);if(Math.max(...p1)<Math.min(...p2)-1e-4||Math.max(...p2)<Math.min(...p1)-1e-4)return false}return true};
   const T0=200000;let ow=0,ct=0,cg=0,frames=0,carsOnXing=0,closedFrames=0;const ex=[];
   for(let t=T0;t<T0+laps*PER;t+=16){anim.forEach(f=>{try{f(t)}catch(e){}});frames++;if(frames%2)continue;W.updateMatrixWorld(true);inv.copy(g.matrixWorld).invert();
     const TB=tr&&tr.visible?loc(tr):null;if(TB){TB.min.y=Math.max(TB.min.y,.07)}/* the train's body above the rail heads (wheels run in the flangeways) */
     const AB=arms.map(a=>loc(a));if(TB)arms.forEach(a=>{if(TB.min.x<a.userData.lx+.5&&TB.max.x>a.userData.lx-.5&&Math.abs(a.rotation.z)>.1)ow++});if(arms.some(a=>Math.abs(a.rotation.z)<.05))closedFrames++;
     cars.forEach((c,i)=>{if(!c.visible)return;const M=new THREE.Matrix4().multiplyMatrices(inv,c.matrixWorld);const P=corners(cb[i],M);
       if(TB&&hit(P,TB)){ct++;if(ex.length<6)ex.push(['train',t,P[0].toArray().map(x=>+x.toFixed(2))])}
       AB.forEach((A,ai)=>{if(hit(P,A)){cg++;if(ex.length<6)ex.push(['gate',t,P.map(v=>[+v.x.toFixed(2),+v.z.toFixed(2)]).filter((_,q)=>q%2==0),[A.min.x,A.min.y,A.min.z,A.max.x,A.max.y,A.max.z].map(x=>+x.toFixed(3)),+arms[ai].rotation.z.toFixed(2)])}})})}
   return {n,bd,trFound:!!tr,trBox:tr?(()=>{const B=loc(tr);return [B.min.x,B.min.y,B.min.z,B.max.x,B.max.y,B.max.z].map(x=>+x.toFixed(3))})():null,cars:cars.length,arms:arms.length,frames,carTrain:ct,carGate:cg,gateOpenWithTrainOnXing:ow,closedFrames,ex}},[n,bd,+(LAPS||2)]);
  console.log(JSON.stringify(r))}
 await b.close()})();
