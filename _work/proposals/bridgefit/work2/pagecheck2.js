// node pagecheck.js : open the test page (page2/index.html#v3), wait for the town and its 「できました」, press 「もう一度」 and wait again; screenshots + errors
const {chromium}=require('playwright');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';const D='/home/user/proposals/bridgefit/';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const errs=[];
 const p=await b.newPage({viewport:{width:1280,height:860}});p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
 await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
 await p.goto('file://'+D+'page2/index.html#v3',{timeout:0,waitUntil:'domcontentloaded'});
 const fr=async()=>{for(;;){const f=p.frames().find(f=>/v3\.html/.test(f.url()));if(f)return f;await p.waitForTimeout(500)}};
 const badge=async f=>{await f.waitForFunction(()=>{const d=document.getElementById('done');return d&&!d.hidden},null,{timeout:0,polling:300})};
 let f=await fr();await badge(f);await p.screenshot({path:D+'work2/f/page2_1.png'});console.log('first town done');
 await p.click('#again');await f.waitForFunction(()=>!document.getElementById('mk').hidden,null,{timeout:0,polling:200});console.log('rebuild started');
 await f.waitForFunction(()=>document.getElementById('done').hidden,null,{timeout:0,polling:300});await badge(f);await p.screenshot({path:D+'work2/f/page2_2.png'});console.log('second town done');
 console.log('errors',errs.length,errs.slice(0,3).join(' | '));await b.close()})();
