const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:900,height:700}});
  await p.goto('file:///home/user/proposals/wintertrees/index.html');await p.waitForFunction(()=>window.__WTH&&__WTH.home,null,{timeout:120000});
  for(const nm of process.argv[2].split(',')){const r=await p.evaluate(nm=>{WT.v=1;__WTH.towns.push([nm,'']);__WTH.tn=__WTH.towns.length-1;const T=__WTH.rebuild();return {name:T.name,season:T.season,time:T.time,lms:T.lay.lms,ctx:WT.st.ctx,fx:[...T.fx]}},nm);console.log(nm,JSON.stringify(r))}
  await b.close()})();
