const L=require('./lib.js');const {G,settle,shot,st,sleep}=L;(async()=>{const b=await L.launch();
for(const phone of [false,true]){const p=await L.open(b,{phone,v:3});
 for(const t of [1,2]){await p.click(`#cct button[data-t="${t}"]`);await p.waitForFunction(()=>document.getElementById('mk').hidden,null,{timeout:60000});await sleep(4000);await settle(p);const s=await st(p);console.log(phone?'phone':'desk','town',t,'N',s.N,'hash',await p.evaluate(()=>location.hash),'tip',await p.evaluate(()=>document.getElementById('tip').textContent))}
 await p.click('#ccv button[data-v="4"]');await settle(p);console.log('pan on',await p.evaluate(()=>[window.__ctl.enablePan,location.hash,document.getElementById('tip').textContent]));
 await p.evaluate(()=>{window.__noRender=false;scrollTo(0,0)});await sleep(3000);await p.screenshot({path:`/home/user/proposals/camctl/t/page_${phone?'m':'d'}.png`});console.log('errs',p.errs);await p.ctx.close()}
await b.close()})();
