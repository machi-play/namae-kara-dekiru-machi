const L=require('./lib.js');(async()=>{const b=await L.launch();const p=await L.open(b,{v:2});
console.log(await p.evaluate(async()=>{const r=__caSet({cam:'sign'});await new Promise(r=>setTimeout(r,1500));const C=__CAM();return {r,st:__caState(),d:C.camera.position.distanceTo(C.controls.target),b:!!__caBoard()}}),p.errs);await b.close()})();
