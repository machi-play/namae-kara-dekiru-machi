const L=require('./lib.js');(async()=>{const b=await L.launch();const [file,hash,sets,cams,ms]=process.argv.slice(2);const p=await L.open(b,file,hash);
for(const s of (sets||'{}').split(';')){const o=JSON.parse(s);if(Object.keys(o).length)await L.set(p,o);if(ms)await L.sim(p,+ms,+(process.env.BACK||20000));
 for(const c of cams.split(',')){await p.evaluate(c=>window.__npSetCam(c),c);await p.waitForTimeout(700);const nm=(file+'_'+hash+'_'+(o.town||'')+(o.time||'')+(o.season||'')+'_'+c+(ms?'_'+ms:'')).replace(/[^\w　-鿿]/g,'');await L.shot(p,L.SP+'s_'+nm+'.png');console.log('shot',nm)}}
console.log('errs',p.errs,await p.evaluate(()=>JSON.stringify(window.__npInfo)));await b.close()})();
