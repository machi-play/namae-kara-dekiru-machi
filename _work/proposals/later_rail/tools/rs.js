const L=require('./lib.js'),fs=require('fs');const [HTML,TOWNS]=process.argv.slice(2);const towns=JSON.parse(fs.readFileSync(TOWNS,'utf8'));
(async()=>{const b=await L.launch();let p=null,k=0,tot=0;
 for(const t of towns){const [n,bd,o]=Array.isArray(t)?[t[0],t[1],{lm:'station'}]:[t.n,t.b,t.o||{}];if(k++%10===0){if(p)await p.close();p=await L.open(b,HTML,{width:200,height:150});await p.evaluate(()=>{window.__simHold=1})}
  const r=await p.evaluate(([n,bd,o])=>{window.__mk(n,bd,o);return window.__RS},[n,bd,o]);if(r&&r.length){tot++;console.log(n,bd,JSON.stringify(r))}}
 console.log('towns with flights on rail cells',tot);await b.close()})();
