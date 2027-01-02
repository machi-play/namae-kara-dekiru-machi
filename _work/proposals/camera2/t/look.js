/* one look: node look.js <phone 0|1> <v> <town> <cam> <out.png> — the drawn eye, whether it is inside something, page errors, and a dsf2 picture of the stage */
const L=require('./lib.js');const [ph,v,tw,cam,out]=process.argv.slice(2);
(async()=>{const b=await L.launch();const p=await L.open(b,{phone:ph==='1',v});
  if(+tw){await p.evaluate(t=>__caSet({town:t}),+tw);await L.sleep(1000);await p.waitForFunction(()=>!__R3.busy&&document.getElementById('mk').hidden,null,{timeout:120000});await L.sleep(3000);await p.waitForFunction(()=>!__CAM().rv(),null,{timeout:300000,polling:500})}
  await p.evaluate(c=>__caSet({cam:c}),cam);await L.sleep(1500);await L.shot(p,out);
  const r=await p.evaluate(()=>{const C=__CAM(),R=window.__caEye,K=window.__caKeep,inBox=q=>C.COL.some(b=>q.x>b[0]&&q.y>b[1]&&q.z>b[2]&&q.x<b[3]&&q.y<b[4]&&q.z<b[5]);
    return {eye:R.toArray().map(v=>+v.toFixed(2)),ctl:K.toArray().map(v=>+v.toFixed(2)),inBox:inBox(R),under:C.under(new C.THREE.Vector3(R.x,R.y+.1,R.z)),d:+C.controls.minDistance.toFixed(2)}});
  console.log(ph==='1'?'phone':'desk','v'+v,'town',tw,cam,JSON.stringify(r),'errors',p.errs.length,p.errs.slice(0,2).join('|'));await p.ctx.close();await b.close()})();
