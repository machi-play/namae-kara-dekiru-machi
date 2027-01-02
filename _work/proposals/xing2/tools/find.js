const L=require('./lib.js');
(async()=>{const b=await L.launch();const p=await L.open(b,process.argv[2]);
 const names=JSON.parse(process.argv[3]);
 const r=await p.evaluate(names=>{const out=[];for(const n of names)for(let m=0;m<=12;m++){const bd=m?`2000-${String(m).padStart(2,'0')}-01`:'';try{const t=window.__layOnly(n,bd);const C=t.lay.C;let ref=null;t.lay.all.forEach(c=>{if(c.o?.k==='lm'&&c.o.ref.lm==='station')ref=c.o.ref});
   if(!ref||!ref.rail){out.push([n,m,t.A.lm.k,null]);continue}const R=ref.rail;const d=k=>({end:R[k].end,cells:R[k].cells.map(c=>c.t+(c.t==='road'?'/'+c.dir:''))});out.push([n,m,t.A.lm.k,d('neg'),d('pos')])}catch(e){out.push([n,m,'ERR '+e.message])}}return out},names);
 r.forEach(x=>console.log(JSON.stringify(x)));console.log('errs',p.errs.length);await b.close()})();
