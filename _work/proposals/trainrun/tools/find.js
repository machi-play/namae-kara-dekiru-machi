// node find.js app.html '[names]' '[dates]' : the town each name and birth date builds as it is (no landmark forced): its landmark, and with a station its crossings and the run's ends
const L=require('./lib.js');const N=JSON.parse(process.argv[3]),D=JSON.parse(process.argv[4]);
(async()=>{const b=await L.launch();const p=await L.open(b,process.argv[2],{width:300,height:200});
 for(const n of N)for(const bd of D){const r=await p.evaluate(([n,bd])=>{window.__lms=[];const o=window.__mk(n,bd);return {lm:o.lm,time:o.time,season:o.season}},[n,bd]);
  if(r.lm!=='station'){continue}await p.waitForFunction(()=>!window.__R3.busy,null,{timeout:180000});
  const q=await p.evaluate(()=>{const X=window.__R3.trainX;let a=1e9,z=-1e9;for(let t=0;t<23000;t+=100){a=Math.min(a,X(t));z=Math.max(z,X(t))}const arms=new Set();window.__world.traverse(o=>{if(o.isGroup&&o.userData.e!==undefined)arms.add(+o.userData.lx.toFixed(2))});return {min:+a.toFixed(2),max:+z.toFixed(2),arms:[...arms]}});
  console.log(JSON.stringify(Object.assign({n,bd},r,q)))}
 await b.close()})();
