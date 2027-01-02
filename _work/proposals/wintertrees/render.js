// node render.js [variants] [town] [prefix] : v{n}_close.png, v{n}_street.png, v{n}_far.png (default view), v{n}_night.png (street view at night); writes counts.json for the town
const {chromium}=require('playwright');const fs=require('fs');const D='/home/user/proposals/wintertrees/';
(async()=>{const vs=(process.argv[2]||'0,1,2,3,4,5,6,7').split(',').map(Number),t=+(process.argv[3]||0),pre=process.argv[4]||'v';
  const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:900},deviceScaleFactor:2});const errs=[];p.on('pageerror',e=>errs.push(e.message));
  await p.goto(`file://${D}index.html?t=${t}`);await p.waitForFunction(()=>window.__WTH&&__WTH.home,null,{timeout:120000});await p.waitForTimeout(1500);
  await p.evaluate(()=>{document.getElementById('wtp').style.display='none';document.querySelector('.sign')&&(document.querySelector('.sign').style.display='none')});
  const fig=await p.locator('#fig').boundingBox();const rows=[];
  const shot=async(v,ni,cam,out)=>{const r=await p.evaluate(([v,ni,cam])=>{WT.v=v;__WTH.NI=ni;__WTH.rebuild();__WTH.focus(cam);const T=__WTH.T;return {s:__WTH.stats(),c:__WTH.check(),name:T.name}},[v,ni,cam]);await p.waitForTimeout(1200);await p.screenshot({path:D+out,clip:fig});return r};
  for(const v of vs){const r=await shot(v,false,'close',`${pre}${v}_close.png`);rows.push({v,trees:r.s.trees,treeTris:r.s.treeTris,sceneTris:r.s.sceneTris,calls:r.s.calls,kinds:r.s.kinds,town:r.name,check:r.c});
    await shot(v,false,'street',`${pre}${v}_street.png`);await shot(v,false,'home',`${pre}${v}_far.png`);await shot(v,true,'close',`${pre}${v}_night.png`);console.log('done',v,JSON.stringify(rows[rows.length-1]))}
  if(pre==='v'&&vs.length===8)fs.writeFileSync(D+'counts.json',JSON.stringify({town:rows[0].town,rows:rows.map(({check,...r})=>r)},null,1));
  console.log('pageerrors:',JSON.stringify(errs));await b.close()})();
