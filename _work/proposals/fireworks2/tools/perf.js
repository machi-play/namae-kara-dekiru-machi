// frame time (median of composer renders) and the fireworks' JS update per frame, interleaved rounds, the fireworks filling the view (低い所から)
const L=require('./lib2.js');
const CF=JSON.parse(process.argv[2]);
(async()=>{const b=await L.launch();const p=await L.open(b,'F0G0');const acc={};
for(let round=0;round<2;round++)for(const c of CF){await L.set(p,Object.assign({cam:c.cam||'low'},c));const T=await p.evaluate(()=>window.__fw2.T);await L.at(p,0,T.r+T.p+1.0);
 const r=await p.evaluate(()=>{const {composer,anim,renderer,scene,camera}=window.__R3.dbg();const med=a=>a.sort((x,y)=>x-y)[a.length>>1];const fr=[],an=[];
  const gl=renderer.getContext(),px=new Uint8Array(4);for(let i=0;i<12;i++){let t=performance.now();composer.render();gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);fr.push(performance.now()-t)}
  const all=anim.slice();for(let i=0;i<40;i++){let t=performance.now();all.forEach(f=>f(4192000+i*16));an.push(performance.now()-t)}
  renderer.info.autoReset=false;renderer.info.reset();renderer.render(scene,camera);const calls=renderer.info.render.calls;renderer.info.autoReset=true;
  return {frame:med(fr),anim:med(an),calls}});
 const k=`F${c.F}G${c.G}`;(acc[k]=acc[k]||[]).push(r);console.log(round,k,JSON.stringify(r))}
console.log(JSON.stringify(acc));await b.close()})();
