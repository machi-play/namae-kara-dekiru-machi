// node multi.js <page> <hash> <tag> <themes.json>   : one town, its share picture under each morning theme of themes.json ({key: override of S6TH.朝 or null = as the page has it})
const {chromium}=require('playwright'),fs=require('fs');const [,,pg,h,tag,tf]=process.argv;const TH=tf?JSON.parse(fs.readFileSync(tf)):{x:null};
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:1100,height:900}});const errs=[];p.on('pageerror',e=>errs.push(e.message));const t0=Date.now();
try{await p.goto('http://127.0.0.1:8913/'+pg+'.html#'+encodeURIComponent(h));
await p.waitForFunction(()=>window.__dbg&&__dbg.town&&!document.getElementById('s6b').disabled,null,{timeout:480000});await p.waitForTimeout(4000);
await p.click('#s6b');await p.waitForFunction(()=>document.querySelector('#s6p img')?.naturalWidth>0&&window.__pre,null,{timeout:400000});
for(const [k,ov] of Object.entries(TH)){const r=await p.evaluate(ov=>{const {S6TH,s6Card,s6Cv,S:s6S}=__s6;window.__o=window.__o||JSON.stringify(S6TH.朝);S6TH.朝=ov?{...JSON.parse(__o),...ov}:JSON.parse(__o);const v=s6Cv(1080,1350);s6Card(v.getContext('2d'),1080,1350,s6S);
  return {full:v.toDataURL(),pre:__pre,bg:__bg,nm:__nm,T:{name:s6S.T.name,who:s6S.who,time:s6S.T.time,season:s6S.T.season,fx:[...s6S.T.fx]}}},ov);
 for(const n of ['full','pre','bg'])fs.writeFileSync(`${pg}_${tag}_${k}_${n}.png`,Buffer.from(r[n].split(',')[1],'base64'));fs.writeFileSync(`${pg}_${tag}_${k}.json`,JSON.stringify({nm:r.nm,T:r.T,ov}));
 console.log(pg,tag,k,Math.round((Date.now()-t0)/1000)+'s',JSON.stringify(r.T),'errors',errs.length,errs.slice(0,2))}}catch(e){console.log(pg,tag,'FAIL',e.message.slice(0,200),errs.slice(0,3))}await b.close()})();
