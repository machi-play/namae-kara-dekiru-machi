// node page.js : the test page itself (?v=4&c=hiru&cam=close), then 案3 at night from the 3/4 view via the panel, then the table; URL kept in step; page errors
const {open,D}=require('./lib.js');
(async()=>{const {b,p,errs}=await open('?v=4&c=hiru&cam=close',{width:1360,height:900});await p.waitForTimeout(1200);await p.screenshot({path:D+'page_top.png'});
  console.log('v from URL',await p.evaluate(()=>WG.v),'stop',await p.evaluate(()=>WG.stop));
  await p.click('#wgVs button[data-i="3"]');await p.waitForTimeout(2500);await p.click('#wgCd button[data-c="yoru"]');await p.waitForTimeout(5000);await p.click('#wgCam button[data-c="q34"]');await p.waitForTimeout(1500);
  await p.screenshot({path:D+'page_night.png'});console.log('url',p.url().split('?')[1]);
  await p.click('#wgSpin');await p.waitForTimeout(1500);const a1=await p.evaluate(()=>R3.WH[0].wh.rotation.z);await p.waitForTimeout(1000);const a2=await p.evaluate(()=>R3.WH[0].wh.rotation.z);console.log('spinning',a1!==a2,'url',p.url().split('?')[1]);
  await p.locator('#wgTab').scrollIntoViewIfNeeded();await p.waitForTimeout(500);await p.locator('#wgTab table').screenshot({path:D+'page_table.png'});
  console.log('pageerrors:',JSON.stringify(errs));await b.close()})();
