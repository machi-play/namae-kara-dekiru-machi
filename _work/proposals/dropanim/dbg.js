const {chromium}=require('playwright');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:900,height:640}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
await p.goto('file:///home/user/proposals/dropanim/index.html?nobuild#v1-s100-t1');await p.waitForTimeout(3000);
await p.evaluate(()=>{__RVC.chk=true;window.__ev=[];const d=document.getElementById('done');new MutationObserver(()=>__ev.push([performance.now()|0,'done.hidden',d.hidden])).observe(d,{attributes:true});window.__rvAgain()});
for(let i=0;i<40;i++){await p.waitForTimeout(500);const s=await p.evaluate(()=>[__RVC.doneAt,__RVC.same,__RVC.lo,__ev.slice(-3),__RVC.diff]);if(s[0]){console.log(JSON.stringify(s));if(s[3].length>1)break}}
console.log(errs);await b.close()})();
