// node foc.js page towns(csv) : the landmark spots (__lgFoc) of the page's towns
const {chromium}=require('playwright');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';const [HTML,TT]=process.argv.slice(2);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:400,height:300}});
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
 await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));await p.goto('file://'+HTML+'#v0');await p.waitForFunction(()=>window.__lgReady,null,{timeout:600000});
 for(const t of TT.split(',').map(Number)){const n0=await p.evaluate(()=>{window.__lgFoc=[];return window.__lgBuilt||0});await p.evaluate(t=>window.__lgSet({town:t,v:8,scene:'春',cam:'path'}),t);
  await p.waitForFunction(n=>(window.__lgBuilt||0)>n&&!window.__R3.busy,n0,{timeout:600000});console.log(t,JSON.stringify(await p.evaluate(()=>window.__lgFoc)))}await b.close()})();
