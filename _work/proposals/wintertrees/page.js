// node page.js : screenshots of the test page itself (panel on 案5, and the comparison section) and its page errors
const {chromium}=require('playwright');const D='/home/user/proposals/wintertrees/';
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1360,height:900}});const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
  await p.goto(`file://${D}index.html?v=5&c=close`);await p.waitForFunction(()=>window.__WTH&&__WTH.home,null,{timeout:120000});await p.waitForTimeout(2500);
  await p.screenshot({path:D+'page_top.png'});await p.click('#wtTm button[data-n="1"]');await p.waitForTimeout(2500);await p.screenshot({path:D+'page_night.png'});
  await p.locator('#wtGrid').scrollIntoViewIfNeeded();await p.waitForTimeout(800);await p.locator('#wtGrid').screenshot({path:D+'page_grid.png'});
  console.log('pageerrors:',JSON.stringify(errs));await b.close()})();
