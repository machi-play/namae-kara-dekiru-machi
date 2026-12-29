const L=require('./lib.js');(async()=>{const b=await L.launch();const p=await L.open(b,process.argv[2],process.argv[3]);
console.log('errs',p.errs);await p.evaluate(()=>{window.__npSet({cam:'station'})});await p.waitForTimeout(1500);await L.shot(p,L.SP+'t1.png');
console.log(await p.evaluate(()=>({foc:Object.keys(window.__npFoc),xc:(window.__npXing||[]).length,tr:!!window.__npTrain})));await b.close()})();
