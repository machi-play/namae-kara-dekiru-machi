const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const shots=[];
for(const f of ['index_orig.html','fixed.html']){const p=await b.newPage({viewport:{width:1200,height:900},deviceScaleFactor:2});
await p.route('**/three@0.160.0/**',r=>{const u=r.request().url();r.fulfill({path:'/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/'+u.split('three@0.160.0/')[1].split('?')[0]})});
await p.goto('file://'+__dirname+'/'+f,{waitUntil:'domcontentloaded',timeout:90000});await p.waitForTimeout(1500);await p.evaluate(()=>{document.getElementById('opw')?.remove();for(let i=1;i<1e5;i++){clearInterval(i);clearTimeout(i)}});
for(const t of [300,800,1400]){
 await p.evaluate(t=>{const st=document.querySelector('.ist.v1');st.classList.remove('play','hold','out');void st.offsetWidth;st.classList.add('play');
  document.getAnimations().forEach(a=>{if(a.animationName==='icar')return;a.pause();a.currentTime=t})},t);
 const n=f.replace('.html','')+'_t'+t+'.png';await (await p.$('.ist.v1 .ifl')).screenshot({path:n});shots.push(n)}
await p.close()}
await b.close();console.log(shots.join(' '))})();
