const L=require('./lib2.js');
(async()=>{const b=await L.launch();const p=await L.open(b,'F2G3');
 await p.evaluate(()=>window.__npSetCam('low'));await p.waitForTimeout(800);
 console.log(await p.evaluate(()=>{const {camera,controls,world}=window.__R3.dbg();const lp=world.worldToLocal(camera.position.clone()),lt=world.worldToLocal(controls.target.clone());
  return JSON.stringify({cam:lp,tgt:lt,min:controls.minDistance,max:controls.maxDistance,ws:world.scale.x,wpos:world.position,l0:window.__fw2.sh[0].l})}));
 await b.close()})();
