/* closest-zoom safety scan: targets on a grid over the whole island (within the move reach), 8 directions, 3 heights (28°, 56°, 80°), at the closest zoom.
   For each pose the eye is placed as the app draws it (stepped back out of the building boxes), then checked:
     under = something solid is above the eye at its spot (inside a building, a tree, a roof, or under the ground); its depth and what it is
     low   = the eye is less than 0.05 above the ground/roof right under it (the near plane would cut it)
   usage: node scan.js <variants> [town] [phone 0|1] */
const L=require('./lib.js');const VS=(process.argv[2]||'0123').split('').map(Number),TOWN=+(process.argv[3]||0),phone=process.argv[4]==='1';
(async()=>{const b=await L.launch();
for(const v of VS){const p=await L.open(b,{phone,v});if(TOWN){await p.evaluate(t=>__caSet({town:t}),TOWN);await L.sleep(1000);await p.waitForFunction(()=>!__R3.busy&&document.getElementById('mk').hidden,null,{timeout:120000});await L.sleep(4000);await p.waitForFunction(()=>!__CAM().rv(),null,{timeout:300000,polling:500})}
  const r=await p.evaluate(async()=>{const C=__CAM(),{THREE,world,controls,COL}=C,d=controls.minDistance,N=C.N,Lh=N/2-.5,ray=new THREE.Raycaster(),dn=new THREE.Vector3(0,-1,0);world.updateMatrixWorld(true);
    const solid=[];world.traverse(o=>{if((o.isMesh||o.isInstancedMesh)&&o.visible&&!o.isSprite&&!(o.material&&(o.material.transparent&&o.material.opacity<.6))){const bb=new THREE.Box3().setFromObject(o);if(!(bb.min.y>2.2))solid.push(o)}});/* not the clouds (nothing standing on the town starts that high) */
    const vis=o=>{for(;o;o=o.parent)if(o.visible===false)return false;return true};
    const top=(x,z)=>{ray.set(new THREE.Vector3(x,60,z),dn);ray.far=120;for(const h of ray.intersectObjects(solid,false))if(vis(h.object))return h;return null};
    const inBox=p=>COL.some(b=>p.x>b[0]&&p.y>b[1]&&p.z>b[2]&&p.x<b[3]&&p.y<b[4]&&p.z<b[5]);
    const res={d,edgeD:C.edgeD,fitD:C.fitD,n:0,under:0,low:0,stepped:0,worst:[],cls:{}};
    for(let x=-Lh;x<=Lh+1e-6;x+=1)for(let z=-Lh;z<=Lh+1e-6;z+=1)for(let a=0;a<8;a++)for(const pd of [56,80]){const az=a*Math.PI/4,ph=pd*Math.PI/180,t=new THREE.Vector3(x,.35,z);
      const off=new THREE.Vector3(Math.sin(ph)*Math.sin(az),Math.cos(ph),Math.sin(ph)*Math.cos(az)).multiplyScalar(d);
      controls.target.copy(t);C.camera.position.copy(t).add(off);controls.update();await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));
      const e=window.__caEye.clone();if(e.distanceTo(t.clone().add(off))>1e-3)res.stepped++;
      res.n++;const h=top(e.x,e.z);if(!h)continue;const gap=e.y-h.point.y;
      if(gap<0){res.under++;const nm=(h.object.name||h.object.type)+(h.object.isInstancedMesh?'#'+h.instanceId:'')+' '+(h.object.material&&h.object.material.color?'#'+h.object.material.color.getHexString():'');res.cls[nm]=(res.cls[nm]||0)+1;
        res.worst.push({x,z,a,pd,gap:+gap.toFixed(3),eye:[+e.x.toFixed(2),+e.y.toFixed(2),+e.z.toFixed(2)],what:nm,inCOL:inBox(e)})}
      else if(gap<.05)res.low++}
    res.worst.sort((p,q)=>p.gap-q.gap);res.worst=res.worst.slice(0,12);return res});
  console.log((phone?'phone':'desk'),'town',TOWN,'v'+v,'min',r.d.toFixed(2),'edgeD',r.edgeD.toFixed(2),'fitD',r.fitD.toFixed(2),'poses',r.n,'stepped',r.stepped,'UNDER',r.under,'low',r.low);
  console.log('  classes',JSON.stringify(r.cls));r.worst.forEach(w=>console.log('  ',JSON.stringify(w)));
  console.log('v'+v,'errors',p.errs.length,p.errs.slice(0,3));await p.ctx.close()}
await b.close()})();
