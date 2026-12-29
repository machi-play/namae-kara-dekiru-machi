const L=require('./lib.js');const {G,settle,proj,st}=L;(async()=>{const b=await L.launch();const p=await L.open(b,{phone:false,v:2});
const s0=await st(p),Lh=s0.N/2-.5;const P=[-Lh,.35,Lh];let q=await proj(p,P);await G.tap(p,q.cx,q.cy);await settle(p);
for(let i=0;i<2;i++){q=await proj(p,P);await G.dtap(p,q.cx,q.cy);await settle(p)}
console.log(JSON.stringify(await st(p)),Lh,JSON.stringify(await proj(p,P)));
console.log(await p.evaluate(()=>{const c=window.__cam;c.updateMatrixWorld();return JSON.stringify(CC.project(window.__ctl.target.x,window.__ctl.target.y,window.__ctl.target.z))}));
await b.close()})();
