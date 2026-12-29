// node cap.js JOBS.json : one browser; for each job {page, hash, out, sizes}: open pk5b/page/<page>.html#hash, wait for the town, open the share sheet,
// and save each size's clip (mp4) or picture (png), the post text, the errors
const {chromium}=require('playwright');const fs=require('fs');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const jobs=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 for(const J of jobs){const t0=Date.now();const ctx=await b.newContext({permissions:['clipboard-read','clipboard-write'],viewport:{width:1100,height:900}});const p=await ctx.newPage();const errs=[];
  p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
  await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
  await p.addInitScript(()=>{setInterval(()=>{const d=document.getElementById('done');if(d&&!d.hidden)window.__sd=1},100)});
  await p.goto('file:///home/user/proposals/share/pk5b/page/'+J.page+'.html#'+encodeURIComponent(J.hash));
  try{
  await p.waitForFunction(()=>{const mk=document.getElementById('mk');return document.getElementById('tn').textContent&&mk.hidden&&document.getElementById('done').hidden&&!document.getElementById('opw')&&window.__sd},null,{timeout:300000});
  await p.waitForTimeout(3000);
  if(J.app)await p.screenshot({path:J.out+'_app.png'});
  console.log(J.out,'town',await p.evaluate(()=>document.getElementById('tn').textContent),'feat',await p.evaluate(()=>{try{return JSON.stringify(window.__feat||null)}catch(e){return ''}}));
  await p.evaluate(()=>document.getElementById('shb').scrollIntoView({block:'center'}));await p.waitForTimeout(300);await p.click('#shb');
  for(const k of J.sizes){
   /* the size buttons are off while a clip records: wait for them, so the click is not lost */
   await p.waitForFunction(()=>[...document.querySelectorAll('#shz [data-s]')].every(b=>!b.disabled)&&document.querySelector('#shp>*'),null,{timeout:1200000});
   await p.evaluate(k=>{const z=document.querySelector(`#shz [data-s="${k}"]`);window.__old=document.querySelector('#shp>*');if(z.getAttribute('aria-pressed')!=='true')z.click();else window.__old=null},k);
   if(k!=='wide'){await p.waitForFunction(()=>{const v=document.querySelector('#shp>video');return v&&v!==window.__old},null,{timeout:1200000});
     const v=await p.evaluate(async()=>{const e=document.querySelector('#shp>video'),bl=await (await fetch(e.src)).blob();const r=new FileReader();return await new Promise(res=>{r.onload=()=>res([bl.type,r.result]);r.readAsDataURL(bl)})});
     fs.writeFileSync(`${J.out}_${k}.mp4`,Buffer.from(v[1].split(',')[1],'base64'));console.log('video',k,v[0],v[1].length,((Date.now()-t0)/1000|0)+'s');continue}
   await p.waitForFunction(()=>{const e=document.querySelector('#shp>img');return e&&e!==window.__old&&e.complete&&e.naturalWidth/e.naturalHeight>1.2},null,{timeout:300000});
   const d=await p.evaluate(async()=>{const e=document.querySelector('#shp>img'),bl=await (await fetch(e.src)).blob();const r=new FileReader();return await new Promise(res=>{r.onload=()=>res(r.result);r.readAsDataURL(bl)})});
   fs.writeFileSync(`${J.out}_wide.png`,Buffer.from(d.split(',')[1],'base64'))}
  await p.click('#shln');await p.waitForTimeout(400);const txt=await p.evaluate(()=>navigator.clipboard.readText()).catch(e=>'ERR '+e.message);fs.writeFileSync(J.out+'_post.txt',txt);console.log('post',txt);
  }catch(e){console.log('FAIL',J.out,e.message.slice(0,300))}
  console.log('errors',J.out,errs.length,errs.slice(0,5).join(' | '),((Date.now()-t0)/1000|0)+'s');await ctx.close()}
 await b.close()})();
