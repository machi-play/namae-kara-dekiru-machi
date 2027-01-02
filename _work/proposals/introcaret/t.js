const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
for(const f of ['index_orig.html','fixed.html']){const p=await b.newPage({viewport:{width:1200,height:900}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.route('**/three@0.160.0/**',r=>{const u=r.request().url();const fp='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/'+u.split('three@0.160.0/')[1].split('?')[0];r.fulfill({path:fp})});
await p.goto('file://'+__dirname+'/'+f);await p.evaluate(()=>document.getElementById('opw')?.remove());
// restart the intro animation by re-inserting the typed field
const out=[];const t0=Date.now();
await p.evaluate(()=>{const e=document.querySelector('.ity');const c=e.cloneNode(true);e.replaceWith(c)});
for(const ms of [100,700,1300,2000]){await p.waitForTimeout(ms-(Date.now()-t0)>0?ms-(Date.now()-t0):0);
 out.push(await p.evaluate(()=>{const r=q=>document.querySelector(q).getBoundingClientRect();return [r('.ity').left|0,r('.c1').width|0,r('.c2').width|0,r('.car').left|0, getComputedStyle(document.querySelector('.c1')).opacity, getComputedStyle(document.querySelector('.c2')).opacity]}))}
const el=await p.$('.iform');if(el)await el.screenshot({path:f.replace('.html','_form.png')});
console.log(f,JSON.stringify(out),'errors',errs.length);await p.close()}
await b.close()})();
