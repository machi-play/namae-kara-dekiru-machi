// node chk/shots.js prefix 'v,town,time,cam;...' [w h]
const L=require('./lib.js');
(async()=>{const [pre,list,w,h]=process.argv.slice(2);const b=await L.launch();const vp={width:+(w||1000),height:+(h||700)};const p=await L.open(b,'v1',vp,'?n=旅');
 for(const s of list.split(';')){const [v,town,time,cam]=s.split(',');await L.set(p,{v:+v,town,time});await L.sim(p,1500);await p.evaluate(c=>window.__snSet({cam:c}),cam);await p.waitForTimeout(1500);
  const f=`${L.SP}sn_${pre}_${v}_${town}_${time}_${cam}.png`;const bb=await p.evaluate(()=>{const c=document.querySelector('#fig canvas');c.scrollIntoView({block:'center'});const r=c.getBoundingClientRect();return {x:r.x,y:r.y,width:r.width,height:r.height}});await p.waitForTimeout(300);const b2=await p.evaluate(()=>{const r=document.querySelector('#fig canvas').getBoundingClientRect();return {x:Math.max(0,r.x),y:Math.max(0,r.y),width:r.width,height:Math.min(r.height,innerHeight-Math.max(0,r.y))}});await p.screenshot({path:f,clip:b2,timeout:120000});console.log(f,p.errs.length)}
 await b.close()})();
