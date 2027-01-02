const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
for(const f of ['index_orig.html','fixed.html']){const p=await b.newPage({viewport:{width:1200,height:900},deviceScaleFactor:2});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.route('**/three@0.160.0/**',r=>{const u=r.request().url();r.fulfill({path:'/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/'+u.split('three@0.160.0/')[1].split('?')[0]})});
await p.goto('file://'+__dirname+'/'+f);await p.evaluate(()=>document.getElementById('opw')?.remove());
// force a fresh play cycle
await p.evaluate(()=>{const st=document.querySelector('.ist.v1');st.classList.remove('play','hold','out');void st.offsetWidth;st.classList.add('play')});
const t0=Date.now();const out=[];
for(const ms of [200,800,1400,2200]){const w=ms-(Date.now()-t0);if(w>0)await p.waitForTimeout(w);
 out.push(await p.evaluate(()=>{const q=s=>document.querySelector('.ist.v1 '+s);const r=s=>q(s).getBoundingClientRect();return {c1:r('.c1').width|0,c2:r('.c2').width|0,car:(r('.car').left-r('.ity').left)|0}}));
 await (await p.$('.ist.v1 .ifl')).screenshot({path:f.replace('.html','')+'_'+ms+'.png'})}
// v2 check: widths when shown
const v2=await p.evaluate(()=>{const st=document.querySelector('.ist.v2');if(!st)return null;st.classList.add('hold');const r=[...st.querySelectorAll('.ity i')].map(e=>[e.textContent,e.getBoundingClientRect().width|0,e.scrollWidth]);st.classList.remove('hold');return r});
console.log(f,JSON.stringify(out),'v2',JSON.stringify(v2),'errors',errs.length);await p.close()}
await b.close()})();
