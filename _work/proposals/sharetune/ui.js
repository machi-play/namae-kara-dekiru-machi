const {chromium}=require('playwright'),fs=require('fs');
(async()=>{const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,hasTouch:true,isMobile:true});const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
await p.goto('file:///tmp/claude-0/s/639608065090/scratchpad/tunepage/index.html');await p.waitForFunction(()=>window.__ready&&TOWNS.every(T=>T.im.complete));await p.waitForTimeout(300);
const shot=async n=>{await p.waitForTimeout(200);await p.screenshot({path:`ui_${n}.png`})};
await shot('01_start');
const setR=async(id,v)=>{await p.evaluate(({id,v})=>{const e=document.getElementById(id);e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}))},{id,v})};
const ids=await p.evaluate(()=>[...document.querySelectorAll('input[type=range]')].map(e=>e.id));
// every slider to its min, its max and back; the readout must change and the picture too
for(const s of [1,2]){await p.click(`#styleseg button[data-s="${s}"]`);for(const id of ids){const r=await p.evaluate(async id=>{const e=document.getElementById(id),v0=e.value,o0=document.getElementById('out').textContent;const h=()=>{__tune.draw();const d=cx.getImageData(0,0,1080,700).data;let s=0;for(let i=0;i<d.length;i+=16)s=(s*31+d[i]+d[i+1]*3+d[i+2]*7)>>>0;return s};const h0=h();const res=[];
   for(const v of [e.min,e.max]){e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));res.push(document.getElementById('out').textContent!==o0||v==v0,h()!==h0||v==v0)}e.value=v0;e.dispatchEvent(new Event('input',{bubbles:true}));return res.join(',')+' back:'+(h()===h0)},id);console.log('形'+s,id,r)}}
// timing of a redraw
console.log('draw ms',await p.evaluate(()=>{const t=performance.now();for(let i=0;i<20;i++){__tune.draw();cx.getImageData(0,0,1,1)}return ((performance.now()-t)/20).toFixed(1)}),'measure ms',await p.evaluate(()=>{const t=performance.now();for(let i=0;i<10;i++)__tune.measure();return ((performance.now()-t)/10).toFixed(1)}));
await p.click('#styleseg button[data-s="2"]');await shot('02_style2');
await p.click('#zoomseg button[data-z="zoom"]');await shot('03_zoom');
const n=await p.evaluate(()=>TOWNS.length);for(let i=0;i<n;i++){await p.click(`#townseg button[data-t="${i}"]`);await shot('04_town'+i)}
await p.click('#zoomseg button[data-z="whole"]');
await setR('hx',0.6);await setR('hy',1.5);await setR('hp',40);await p.evaluate(()=>document.getElementById('hx').scrollIntoView({block:'center'}));await shot('05_haze');
await p.click('#sw_name button[data-c="#4a86c8"]');await setR('who_l',0.8);await p.evaluate(()=>document.getElementById('sw_name').scrollIntoView({block:'center'}));await shot('06_colour');
await p.click('#edgeseg button[data-e="2"]');await setR('mk',1);await p.evaluate(()=>document.getElementById('edgeseg').scrollIntoView({block:'center'}));await shot('07_edge');
await p.evaluate(()=>document.getElementById('mid').scrollTo(0,99999));await shot('08_bottom');
console.log('readout:',await p.evaluate(()=>document.getElementById('out').textContent));
await p.click('#reset');console.log('after reset:',await p.evaluate(()=>document.getElementById('out').textContent));
await p.click('#styleseg button[data-s="1"]');console.log('style1:',await p.evaluate(()=>document.getElementById('out').textContent),await p.evaluate(()=>[ct_name.textContent,ct_who.textContent].join(' / ')));
await p.click('#sw_name button[data-c="#1d3766"]');await p.waitForTimeout(200);console.log('navy on deep sky:',await p.evaluate(()=>ct_name.textContent));
await p.click('#reset');await p.evaluate(()=>document.getElementById('mid').scrollTo(0,0));await shot('09_style1');
await p.click('#styleseg button[data-s="2"]');console.log('style2 kept?',await p.evaluate(()=>document.getElementById('out').textContent),await p.evaluate(()=>[ct_name.textContent,ct_who.textContent].join(' / ')));
// overflow check
console.log('hscroll',await p.evaluate(()=>document.documentElement.scrollWidth+'/'+innerWidth+' mid '+mid.scrollWidth+'/'+mid.clientWidth));
console.log('errors',errs.length,errs.slice(0,5));await b.close()})();
