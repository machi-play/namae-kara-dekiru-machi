// node pagechk.js hash out.png : open the test page at that hash, wait for the windmill card, screenshot the whole page
const {chromium}=require('playwright');const [H,OUT]=process.argv.slice(2);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const p=await b.newPage({viewport:{width:1300,height:1000}});let err=0;p.on('pageerror',e=>{err++;console.log('PAGEERR',e.message)});
 await p.goto('file:///home/user/proposals/millsnow/page2/index.html#'+H,{timeout:0});const f=()=>p.frames().find(x=>x.url().includes('/v'));
 for(let i=0;i<600;i++){await p.waitForTimeout(2000);const fr=f();if(fr&&await fr.evaluate(()=>window.CAT_ITEMS_ALL&&window.__catK===CAT_ITEMS_ALL.findIndex(i=>i.n==='風車')).catch(()=>false))break}
 await p.waitForTimeout(3000);const fr=f();const st=await fr.evaluate(()=>[...document.querySelectorAll('#stbar button[aria-pressed=true]')].map(b=>b.textContent).join(','));
 await p.screenshot({path:OUT});console.log(H,'frame',fr.url().split('/').pop(),'bar',st,'errors',err);await b.close()})();
