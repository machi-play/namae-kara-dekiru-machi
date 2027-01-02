// node chk/xo.js file hash '{"town":..}' ms out_prefix 'name|foc|dx,dy,dz|el|d|ox,oy,oz;...'
const L=require('../lib.js');(async()=>{const [file,hash,set,ms,pre,spec]=process.argv.slice(2);const b=await L.launch();const p=await L.open(b,file,hash,{width:900,height:620});
await L.set(p,JSON.parse(set));if(+ms)await L.sim(p,+ms,20000);
console.log('foc',JSON.stringify(await p.evaluate(()=>Object.keys(window.__npFoc))));
for(const s of spec.split(';')){const [nm,f,dir,el,d,off]=s.split('|');await p.evaluate(([f,dir,el,d,off])=>{window.__NPCFG.camDef.tmp={f,dir:dir.split(',').map(Number),el:+el,d:+d,off:off?off.split(',').map(Number):undefined};window.__npSetCam('tmp')},[f,dir,el,d,off]);
 await p.waitForTimeout(700);await L.shot(p,pre+nm+'.png');console.log('shot',pre+nm)}
console.log('errs',p.errs);await b.close()})();
