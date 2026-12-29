const L=require('./lib.js');(async()=>{const b=await L.launch();const p=await L.open(b,{v:2});await L.sleep(2000);
console.log(await p.evaluate(()=>{const C=__CAM(),{THREE,world}=C;const out=[];C.under(new THREE.Vector3(0,0,0));const S=__CAM().surf;
 for(const [x,z] of [[.42,2.58],[.45,2.55],[.40,2.60],[.30,2.70],[.6,2.4]]){const k=Math.round(x*10)+','+Math.round(z*10);const before=S.m.get(k);S.m.delete(k);const u=C.under(new THREE.Vector3(x,1.02,z));
  const ray=new THREE.Raycaster();ray.set(new THREE.Vector3(x,60,z),new THREE.Vector3(0,-1,0));const h=ray.intersectObject(world,true)[0];out.push([x,z,'cached',before,'fresh',S.m.get(k).toFixed(2),'full',h.point.y.toFixed(2),h.object.isInstancedMesh])}
 return JSON.stringify(out)}));await b.close()})();
