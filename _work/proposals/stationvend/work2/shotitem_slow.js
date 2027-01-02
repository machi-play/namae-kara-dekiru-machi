const {chromium}=require('playwright');
const IT=process.argv[6];const vs=process.argv[2].split(','),f=JSON.parse(process.argv[3]),tag=process.argv[4],times=process.argv[5].split(',');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
for(const v of vs)for(const t of times){const p=await b.newPage({viewport:{width:1500,height:900},deviceScaleFactor:1});let err=0;p.on('pageerror',()=>err++);
await p.goto('file://'+__dirname+'/'+v+'/index.html',{timeout:0,waitUntil:'domcontentloaded'});await p.waitForFunction(()=>window.__catK===0,null,{timeout:1500000});
await p.evaluate(t=>document.querySelector('#stbar button[data-t="'+t+'"]').click(),t);await p.waitForTimeout(300);
const k=await p.evaluate(([f,IT])=>{const k=CAT_ITEMS_ALL.findIndex(i=>i.n===IT);CAT_ITEMS_ALL[k].f=Object.assign({},CAT_ITEMS_ALL[k].f||{},f);return k},[f,IT]);await p.evaluate(k=>window.__catShow(k),k);await p.waitForTimeout(12000);
const bb=await p.evaluate(()=>{const r=document.querySelector('#fig').getBoundingClientRect();return {x:r.x,y:r.y,width:r.width,height:r.height}});await p.screenshot({path:tag+'_'+v+'_'+t+'.png',clip:bb,timeout:900000});console.log(v,t,'err',err);await p.close()}await b.close()})();
