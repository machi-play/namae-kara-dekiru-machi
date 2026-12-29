const L=require('./lib.js');(async()=>{const b=await L.launch();for(const [w,h,f] of [[1280,900,'pg_d'],[390,800,'pg_m']]){const p=await b.newPage({viewport:{width:w,height:h}});const e=[];p.on('pageerror',x=>e.push(x.message));p.on('console',m=>{if(m.type()==='error')e.push(m.text())});
await p.route('https://fonts.googleapis.com/**',r=>r.abort());
await p.goto('file:///home/user/proposals/mountain/web/index.html#v2');await p.waitForTimeout(1500);await p.screenshot({path:'/tmp/claude-0/s/053378638906/scratchpad/'+f+'.png',fullPage:false});
const ov=await p.evaluate(()=>document.documentElement.scrollWidth);console.log(f,'errs',e.filter(x=>!/fonts/.test(x)),'scrollW',ov);await p.close()}await b.close()})();
