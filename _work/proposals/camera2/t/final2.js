/* report pictures (deviceScaleFactor 2) into shots2/: the whole page, then the stage at each listed camera.  usage: node final2.js <phone 0|1> <variants e.g. 0234> <town> <cams e.g. sign,tall> */
const L=require('./lib.js');const phone=process.argv[2]==='1',VS=process.argv[3].split('').map(Number),TOWN=+process.argv[4],CAMS=process.argv[5].split(','),OUT='/home/user/proposals/camera2/shots2/',tag=phone?'m':'d';
(async()=>{const b=await L.launch();
for(const v of VS){const p=await L.open(b,{phone,v});
  if(TOWN){await p.evaluate(t=>__caSet({town:t}),TOWN);await L.sleep(1000);await p.waitForFunction(()=>!__R3.busy&&document.getElementById('mk').hidden,null,{timeout:120000});await L.sleep(3000);await p.waitForFunction(()=>!__CAM().rv(),null,{timeout:300000,polling:500})}
  await p.evaluate(()=>window.scrollTo(0,0));await L.shot(p,`${OUT}page_${tag}_t${TOWN}_v${v}.png`,true);await p.evaluate(()=>document.getElementById('stage').scrollIntoView({block:'center'}));
  for(const c of CAMS){await p.evaluate(c=>__caSet({cam:c}),c);await L.sleep(1500);await L.shot(p,`${OUT}${c}_${tag}_t${TOWN}_v${v}.png`)}
  console.log(tag,'town',TOWN,'v'+v,'errors',p.errs.length,p.errs.slice(0,3));await p.ctx.close()}
await b.close()})();
