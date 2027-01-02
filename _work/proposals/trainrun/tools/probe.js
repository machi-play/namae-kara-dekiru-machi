// node probe.js app.html : per town: the train's run (x every 100 ms over one period), the crossings' x, the station's ends
const L=require('./lib.js');const towns=JSON.parse(process.argv[3]);
(async()=>{const b=await L.launch();const p=await L.open(b,process.argv[2]);
 for(const [n,bd] of towns){await L.town(p,n,bd);await p.waitForTimeout(500);
  const r=await p.evaluate(()=>{const X=window.__R3.trainX;const xs=[];for(let t=0;t<23000;t+=100)xs.push(+X(t).toFixed(4));const arms=[];window.__world.traverse(o=>{if(o.isGroup&&o.userData.e!==undefined)arms.push(+o.userData.lx.toFixed(3))});
    let tr=null;window.__world.traverse(o=>{if(o.userData.train&&!tr)tr=o});return {xs,arms:[...new Set(arms)],trv:!!tr}});
  console.log(JSON.stringify({n,bd,errs:p.errs.splice(0),min:Math.min(...r.xs),max:Math.max(...r.xs),arms:r.arms,x:r.xs.filter((_,i)=>i%5==0)}))}
 await b.close()})();
