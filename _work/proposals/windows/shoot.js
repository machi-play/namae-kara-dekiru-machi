// node shoot.js [variants] [town] : shots/v{n}_t{t}_{view}.png for each view; prints counts (whole town, 全体 view) and page errors
//   views: det (戸建の近景・昼), detN (同・夜), street (通り・昼), detW (戸建の近景・冬), apt, shop (近景・昼), aptN (アパート・夜)
const {open,D}=require('./lib.js');const fs=require('fs');fs.mkdirSync(D+'shots',{recursive:true});
(async()=>{const vs=(process.argv[2]||'0,1,2,3,4').split(',').map(Number),t=+(process.argv[3]||0),only=process.argv[4];
  const {b,p,errs}=await open(`?t=${t}`,{width:1000,height:700});await p.evaluate(()=>{document.getElementById('wnp').style.display='none';document.querySelectorAll('.sign,.rot').forEach(e=>e.style.display='none')});
  const fig=await p.locator('#fig').boundingBox();const V=[['det','hiru','det'],['detN','yoru','det'],['street','hiru','street'],['detW','fuyu','det'],['apt','hiru','apt'],['shop','hiru','shop'],['aptN','yoru','apt'],['lat','hiru','lat'],['latW','fuyu','lat']].filter(x=>!only||only.split(',').includes(x[0]));
  for(const v of vs)for(const [nm,cd,cam] of V){const s=await p.evaluate(async([v,cd,cam])=>{WIN.v=v;__WNH.cd=cd;__WNH.rebuild();await new Promise(r=>setTimeout(r,300));__WNH.focus(cam);return __WNH.stats()},[v,cd,cam]);
    await p.waitForTimeout(900);await p.screenshot({path:`${D}shots/v${v}_t${t}_${nm}.png`,clip:fig});if(nm==='det')console.log(JSON.stringify(s))}
  console.log('pageerrors:',JSON.stringify(errs));await b.close()})();
