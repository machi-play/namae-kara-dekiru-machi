const L=require('./lib.js');(async()=>{const b=await L.launch();
for(const phone of [false,true]){const p=await L.open(b,{phone,v:1});
const f=await p.evaluate(()=>new Promise(r=>{let n=0;const t0=performance.now();const f=()=>{n++;if(performance.now()-t0<3000)requestAnimationFrame(f);else r(n/3)};requestAnimationFrame(f)}));console.log(phone,'fps',f);await p.ctx.close()}
await b.close()})();
