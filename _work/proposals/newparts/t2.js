const L=require('./lib.js');(async()=>{const b=await L.launch();const p=await L.open(b,process.argv[2],process.argv[3]);
const ms=+process.argv[4]||6800;await L.sim(p,ms);
for(const c of process.argv[5].split(',')){await p.evaluate(c=>window.__npSetCam(c),c);await p.waitForTimeout(700);await L.shot(p,L.SP+'t2_'+c+'.png')}
console.log('errs',p.errs);await b.close()})();
