// node cmpshot.js outdir time town season
const L=require('./lib.js');(async()=>{const [out,time,t,season]=process.argv.slice(2);require('fs').mkdirSync(out,{recursive:true});
const b=await L.launch();const c=await L.ctx(b,{width:1280,height:860});const p=await L.page(c,'/home/user/proposals/stationfront/stationfront.html','#v0');
for(let v=0;v<=5;v++){await L.set(p,{v,t:+t,time,season,cam:'cmp'});await p.waitForTimeout(1500);const bb=await p.evaluate(()=>{const r=document.getElementById('sfst').getBoundingClientRect();return {x:r.x,y:r.y,width:r.width,height:r.height}});await p.screenshot({path:`${out}/c_${time}_${v}.png`,clip:bb});console.log('shot',v)}
console.log('errs',JSON.stringify(p.errs));await b.close()})();
