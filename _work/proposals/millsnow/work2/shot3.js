// node shot.js catDir tag outDir : the 風車 card of a catalog build, as winter day / winter dusk / summer day, close (from above at an angle) and the default overview
const {chromium}=require('playwright');const [DIR,TAG,OUT]=process.argv.slice(2);
const COMBOS=[['冬','昼'],['冬','夕方'],['夏','昼']],VIEWS=[['near',{lm:'mill',d:4.6,dy:.95,el:36,az:30}],];
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const p=await b.newPage({viewport:{width:1500,height:900},deviceScaleFactor:1});let err=0;p.on('pageerror',e=>{err++;console.log('PAGEERR',e.message)});
 await p.goto('file://'+DIR+'/index.html',{timeout:0,waitUntil:'domcontentloaded'});await p.waitForFunction(()=>window.__catK===0,null,{timeout:1500000});
 const k=await p.evaluate(()=>CAT_ITEMS_ALL.findIndex(i=>i.n==='風車'));
 for(const [s,t] of COMBOS){await p.evaluate(([s,t])=>{document.querySelector('#stbar button[data-s="'+s+'"]').click();document.querySelector('#stbar button[data-t="'+t+'"]').click()},[s,t]);
  for(const [vn,f,only] of VIEWS){if(only&&only!==s+t)continue;await p.evaluate(([k,f])=>{CAT_ITEMS_ALL[k].f=f;window.__catShow(k)},[k,f]);await p.waitForTimeout(4000);
   const bb=await p.evaluate(()=>{const r=document.querySelector('#fig').getBoundingClientRect();return {x:r.x,y:r.y,width:r.width,height:r.height}});
   const fn=`${OUT}/${TAG}_${vn}_${s}${t}.png`;await p.screenshot({path:fn,clip:bb,timeout:900000});console.log(fn)}}
 console.log(TAG,'pageerrors',err);await b.close()})();
