const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:900,height:900}});let e=[];p.on('pageerror',x=>e.push(x.message));
await p.goto('file://'+process.argv[2]);await p.waitForTimeout(25000);await p.screenshot({path:__dirname+'/dkchk.png'});console.log('err',e);await b.close()})();
