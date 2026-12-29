const {chromium}=require('playwright');
const vs=process.argv[2].split(','),views=JSON.parse(process.argv[3]);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
for(const v of vs){const p=await b.newPage({viewport:{width:1300,height:800},deviceScaleFactor:2});const errs=[];p.on('pageerror',e=>errs.push(String(e)));
await p.goto('file://'+__dirname+'/'+v+'/index.html');await p.waitForFunction(()=>window.__catK===0,null,{timeout:600000});
for(const [nm,s,f] of views){
await p.evaluate(s=>{document.querySelector('#stbar button[data-t="昼"]').click();document.querySelector('#stbar button[data-s="'+s+'"]').click()},s);
const k=await p.evaluate((f)=>{const k=CAT_ITEMS_ALL.findIndex(i=>i.n==='動物園');CAT_ITEMS_ALL[k].f=Object.assign({obj:"o.isMesh&&o.geometry.type==='CylinderGeometry'&&o.geometry.parameters.height===.42&&o.geometry.parameters.radiusTop===.02",abs:1},f);return k},f);
await p.evaluate(k=>window.__catShow(k),k);await p.waitForTimeout(2500);const miss=await p.evaluate(()=>window.__catMiss);const bb=await p.locator('#fig').boundingBox({timeout:900000});await p.screenshot({path:'out/'+v+'_'+nm+'.png',clip:bb,timeout:1200000});console.log(v,nm,miss)}
console.log(v,'errors',errs.length,errs.slice(0,3).join('|'));await p.close()}await b.close()})();
