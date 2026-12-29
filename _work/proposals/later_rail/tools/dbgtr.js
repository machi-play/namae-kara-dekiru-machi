const L=require('./lib.js');const [HTML,n,bd]=process.argv.slice(2);
(async()=>{const b=await L.launch();const p=await L.open(b,HTML,{width:200,height:150});
 const r=await p.evaluate(([n,bd])=>{window.__simHold=1;window.__mk(n,bd,{lm:'station'});const X=window.__R3.trainX;const xs=[];for(let t=0;t<20000;t+=2000)xs.push(+X(200000+t).toFixed(2));
  const T=window.__town;let ref;T.lay.all.forEach(c=>{if(c.o?.k==='lm'&&c.o.ref.lm==='station')ref=c.o.ref});const R=ref.rail;return {xs,neg:R.neg.end+R.neg.cells.length,pos:R.pos.end+R.pos.cells.length}},[n,bd]);
 console.log(JSON.stringify(r));await b.close()})();
