const {chromium}=require('playwright');const [DIR,TAG,OUT]=process.argv.slice(2);
const VIEWS=[['hood',{lm:'mill',d:1.0,dy:.45,el:65,az:30}],['hood2',{lm:'mill',d:1.0,dy:.4,el:40,az:75}],['near',{lm:'mill',d:4.6,dy:.95,el:36,az:30}],['round',{lm:'mill',d:3.2,dy:.5,el:55,az:210}]];
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const p=await b.newPage({viewport:{width:1100,height:800},deviceScaleFactor:1});let err=0;p.on('pageerror',e=>{err++;console.log('PAGEERR',e.message)});
 await p.goto('file://'+DIR+'/index.html',{timeout:0,waitUntil:'domcontentloaded'});await p.waitForFunction(()=>window.__catK===0,null,{timeout:1500000});
 const k=await p.evaluate(()=>CAT_ITEMS_ALL.findIndex(i=>i.n==='風車'));
 await p.evaluate(()=>{document.querySelector('#stbar button[data-s="冬"]').click();document.querySelector('#stbar button[data-t="昼"]').click()});
 for(const [vn,f] of VIEWS){await p.evaluate(([k,f])=>{CAT_ITEMS_ALL[k].f=f;window.__catShow(k)},[k,f]);await p.waitForTimeout(3000);
   const bb=await p.evaluate(()=>{const r=document.querySelector('#fig').getBoundingClientRect();return {x:r.x,y:r.y,width:r.width,height:r.height}});
   const fn=`${OUT}/${TAG}_${vn}.png`;await p.screenshot({path:fn,clip:bb,timeout:900000});console.log(fn)}
 console.log(TAG,'pageerrors',err);await b.close()})();
