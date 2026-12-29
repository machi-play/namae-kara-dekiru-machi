// node page.js : the test page itself (panel on 案1, 家に寄る), the panel after switching to 案4 at night, the table at the bottom; page errors
const {open,D}=require('./lib.js');
(async()=>{const {b,p,errs}=await open('?v=1&t=0&c=hiru&cam=det',{width:1360,height:900});await p.waitForTimeout(1500);await p.screenshot({path:D+'page_top.png'});
  await p.click('#wnVs button[data-i="4"]');await p.waitForTimeout(2500);await p.click('#wnCd button[data-c="yoru"]');await p.waitForTimeout(4000);await p.click('#wnCam button[data-c="lat"]');await p.waitForTimeout(1500);
  await p.screenshot({path:D+'page_night.png'});console.log('url',p.url().split('?')[1]);
  await p.locator('#wnTab').scrollIntoViewIfNeeded();await p.waitForTimeout(500);await p.locator('#wnTab table').screenshot({path:D+'page_table.png'});
  console.log('pageerrors:',JSON.stringify(errs));await b.close()})();
