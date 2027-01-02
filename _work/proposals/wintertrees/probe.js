// node probe.js : loads the page, then for each town and variant prints counts, checks and page errors
const {chromium}=require('playwright');const D='/home/user/proposals/wintertrees/';
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:900}});const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push('console: '+m.text())});
  await p.goto(`file://${D}index.html`);await p.waitForFunction(()=>window.__WTH&&__WTH.home,null,{timeout:120000});
  const vs=(process.argv[2]||'0,1,2,3,4,5').split(',').map(Number),ts=(process.argv[3]||'0,1,2,3,4').split(',').map(Number);
  for(const t of ts)for(const v of vs){const r=await p.evaluate(([t,v])=>{__WTH.tn=t;WT.v=v;const T=__WTH.rebuild();const s=__WTH.stats(),c=__WTH.check();return {name:T.name,season:T.season,lms:T.lay.lms,s,c}},[t,v]);
    console.log(`t${t} ${r.name} ${r.season} lms=${r.lms} v${v} trees=${r.s.trees} ctx=${JSON.stringify(r.s.ctx)} treeTris=${r.s.treeTris} scene=${r.s.sceneTris} calls=${r.s.calls} kinds=${JSON.stringify(r.s.kinds)} crown=${r.c.maxCrownRatio} base=${r.c.worstBase} fail=${r.c.fail.length}`);r.c.fail.slice(0,8).forEach(f=>console.log('   '+f));if(v===0)r.c.now.forEach(f=>console.log('   now '+f))}
  console.log('errors:',JSON.stringify(errs));await b.close()})();
