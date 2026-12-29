// node chk/cyc.js train.html '{"C":1,"town":"旅","time":"昼"}' [cycles]
// Runs the anims in 16 ms steps for N train cycles and checks: car x train, car x gate arm, car on the track while the gates are not up,
// the longest time any car stands still, crossings made, the closest two cars in a lane, gates/lamps during the hidden wait, and the pantograph-to-wire gap.
const L=require('../lib.js');(async()=>{const [file,st,cy]=process.argv.slice(2);const s=JSON.parse(st);const keys=Object.keys(s).filter(k=>/^[A-D]$/.test(k));const b=await L.launch();
const p=await L.open(b,file,keys.map(k=>k+s[k]).join(''),{width:900,height:620});await L.set(p,s);
const r=await p.evaluate(([TB,NC])=>{window.__simHold=true;const {world,THREE,anim}=window.__R3.dbg();const T=window.__npTrain,X=window.__npXing,CARS=window.__npCars;
  const inv=()=>new THREE.Matrix4().copy(world.matrixWorld).invert();const V=THREE.Vector3;
  const res={steps:0,carTrain:0,carGate:0,carTrackDown:0,maxStill:0,stillAt:null,cross:0,minGap:9,quietBad:0,gap:{min:9,max:-9,n:0,miss:0},ex:[]};
  // the train's meshes, the shoe
  let shoe=null;T.tr.traverse(m=>{if(m.isMesh&&m.geometry.parameters&&Math.abs(m.geometry.parameters.width-.008)<1e-6&&Math.abs(m.geometry.parameters.depth-.09)<1e-6)shoe=m});
  const trBox=()=>{const I=inv(),bx=new THREE.Box3();T.tr.traverse(m=>{if(m.isMesh){m.geometry.computeBoundingBox();bx.union(m.geometry.boundingBox.clone().applyMatrix4(new THREE.Matrix4().multiplyMatrices(I,m.matrixWorld)))}});return bx};
  const obb=c=>{const p=c.p;return {x:p.x,z:p.z,hx:p.hx,hz:p.hz}};
  const inCar=(c,x,z,shr=0)=>{const p=c.p,dx=x-p.x,dz=z-p.z,al=dx*p.hx+dz*p.hz,la=dx*p.hz-dz*p.hx;return Math.abs(al)<.18-shr&&Math.abs(la)<.075-shr};
  const carBoxHit=(c,bx)=>{for(let a=-.17;a<=.17;a+=.02)for(let l=-.07;l<=.07;l+=.035){const x=c.p.x+c.p.hx*a+c.p.hz*l,z=c.p.z+c.p.hz*a-c.p.hx*l;if(x>bx.min.x&&x<bx.max.x&&z>bx.min.z&&z<bx.max.z)return true}return false};
  const still=new Map(),lastD=new Map();const rc=new THREE.Raycaster();let wire=[];world.traverse(m=>{if(m.isMesh&&!T.tr.getObjectById(m.id))wire.push(m)});
  for(let t=TB-20000,k=0;t<=TB+NC*T.PER;t+=16,k++){anim.forEach(f=>{try{f(t)}catch(e){}});if(t<TB)continue;res.steps++;world.updateMatrixWorld(true);const I=inv();
    const vis=CARS.filter(c=>c.p&&c.p.vis&&c.car.visible!==false);
    // train
    if(T.tr.visible&&k%3===0){const bx=trBox();vis.forEach(c=>{if(carBoxHit(c,bx)){res.carTrain++;if(res.ex.length<6)res.ex.push(['train',t-TB,c.p.x.toFixed(2),c.p.z.toFixed(2)])}})}
    X.forEach(x=>{
      // arms: points along each arm
      x.arms.forEach(a=>{const e=a.userData.e;for(let q=0;q<=46;q+=2){const w=new V(-e*q/100,0,0);a.localToWorld(w);w.applyMatrix4(I);if(w.y>x.P.y+.13)continue;vis.forEach(c=>{if(inCar(c,w.x,w.z)&&Math.abs(w.y-c.p.y)<.2){res.carGate++;if(res.ex.length<6)res.ex.push(['gate',t-TB,c.p.x.toFixed(2),c.p.z.toFixed(2)])}})}});
      // on the track (the rails' band) while the gates are not up
      if(!x.up){vis.forEach(c=>{const dx=x.P.x-c.p.x,dz=x.P.z-c.p.z,D=dx*c.p.hx+dz*c.p.hz,lat=Math.abs(dx*c.p.hz-dz*c.p.hx),par=Math.abs(c.p.hx*x.hx+c.p.hz*x.hz);if(par<.4&&lat<.5&&Math.abs(D)<.18+.12){if(x.down){res.carTrackDown++;if(res.ex.length<6)res.ex.push(['trackDown',t-TB,D.toFixed(3)])}}})}
      if(T.quiet(t)&&(x.warn||!x.up||x.lamps.some(l=>l.material.emissiveIntensity>0)))res.quietBad++;
      vis.forEach(c=>{const dx=x.P.x-c.p.x,dz=x.P.z-c.p.z,D=dx*c.p.hx+dz*c.p.hz,lat=Math.abs(dx*c.p.hz-dz*c.p.hx),par=Math.abs(c.p.hx*x.hx+c.p.hz*x.hz);if(par>.4||lat>.55)return;const key=c,ld=lastD.get(key);if(ld!=null&&ld>0&&D<=0)res.cross++;lastD.set(key,D)})});
    // still
    vis.forEach(c=>{const o=still.get(c);if(!o||Math.hypot(o.x-c.p.x,o.z-c.p.z)>.002)still.set(c,{x:c.p.x,z:c.p.z,t});else if(t-o.t>res.maxStill){res.maxStill=t-o.t;res.stillAt=[c.p.x.toFixed(2),c.p.z.toFixed(2)]}});
    // gap between cars in a lane
    for(let i=0;i<vis.length;i++)for(let j=i+1;j<vis.length;j++){const a=vis[i].p,c=vis[j].p;if(a.hx*c.hx+a.hz*c.hz<.9)continue;const dx=c.x-a.x,dz=c.z-a.z,la=Math.abs(dx*a.hz-dz*a.hx);if(la<.06){const d=Math.hypot(dx,dz);if(d<res.minGap)res.minGap=d}}
    // pantograph
    if(shoe&&T.tr.visible&&k%10===0){const sw=new V(0,.002,0);shoe.localToWorld(sw);if(Math.abs(sw.clone().applyMatrix4(I).x)<T.xs.pos+.0&&sw.clone().applyMatrix4(I).x>T.xs.neg){rc.set(sw,new V(0,1,0));rc.far=.05;const h=rc.intersectObjects(wire,false)[0];if(h){const g=h.distance/world.matrixWorld.getMaxScaleOnAxis();res.gap.n++;res.gap.min=Math.min(res.gap.min,g);res.gap.max=Math.max(res.gap.max,g)}else res.gap.miss++}}}
  res.cars=CARS.length;return res},[L.TB,+(cy||2)]);
console.log(JSON.stringify({s,...r}));await b.close()})();
