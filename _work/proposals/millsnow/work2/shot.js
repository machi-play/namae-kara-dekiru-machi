// node shot.js catDir tag outDir [dsf] : windmill views in winter day
const {chromium}=require('playwright');const [DIR,TAG,OUT,DSF]=process.argv.slice(2);
const VIEWS=[['near',{lm:'mill',d:4.6,dy:.95,el:36,az:30}],['door',{lm:'mill',d:1.3,dy:.35,el:50,az:30}],['steps',{lm:'mill',d:1.1,dy:.15,el:28,az:45}],['side',{lm:'mill',d:2.2,dy:.5,el:45,az:100}],['top',{lm:'mill',d:3,dy:.6,el:80,az:30}]];
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const p=await b.newPage({viewport:{width:1500,height:900},deviceScaleFactor:+(DSF||1)});let err=0;p.on('pageerror',e=>{err++;console.log('PAGEERR',e.message)});
 await p.goto('file://'+DIR+'/index.html',{timeout:0,waitUntil:'domcontentloaded'});await p.waitForFunction(()=>window.__catK===0,null,{timeout:1500000});
 const k=await p.evaluate(()=>CAT_ITEMS_ALL.findIndex(i=>i.n==='風車'));
 await p.evaluate(()=>{document.querySelector('#stbar button[data-s="冬"]').click();document.querySelector('#stbar button[data-t="昼"]').click()});
 for(const [vn,f] of VIEWS){await p.evaluate(([k,f])=>{CAT_ITEMS_ALL[k].f=f;window.__catShow(k)},[k,f]);await p.waitForTimeout(4000);
   const bb=await p.evaluate(()=>{const r=document.querySelector('#fig').getBoundingClientRect();return {x:r.x,y:r.y,width:r.width,height:r.height}});
   const fn=`${OUT}/${TAG}_${vn}.png`;await p.screenshot({path:fn,clip:bb,timeout:900000});console.log(fn)}
 console.log(TAG,'pageerrors',err);await b.close()})();
