const L=require('./lib.js');(async()=>{const b=await L.launch();const p=await L.open(b,'v0');
const names=process.argv.slice(2);for(const n of names){const r=await p.evaluate(n=>window.__probe(n),n);console.log(JSON.stringify(r))}
console.log('errs',p.errs);await b.close()})();
