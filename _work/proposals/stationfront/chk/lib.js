const {chromium}=require('playwright');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
exports.launch=()=>chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
exports.ctx=async(b,vp={width:1280,height:860},o={})=>{const c=await b.newContext({viewport:vp,deviceScaleFactor:1,...o});
  await c.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
  if(process.env.NOFONT)await c.route('https://fonts.g*/**',r=>r.fulfill({body:'',contentType:'text/css'}));return c};
exports.page=async(c,file,hash='#v0')=>{const p=await c.newPage();p.errs=[];p.on('pageerror',e=>p.errs.push(e.message));p.on('console',m=>{if(m.type()==='error')p.errs.push('console:'+m.text())});
  await p.goto('file://'+file+hash);await p.waitForFunction(()=>window.__sfBuilt>=1,null,{timeout:120000});await p.waitForTimeout(800);return p};
exports.set=async(p,o)=>{const n=await p.evaluate(()=>window.__sfBuilt||0);await p.evaluate(o=>window.__sfSet(o),o);if(!(o.cam&&Object.keys(o).length===1))await p.waitForFunction(n=>window.__sfBuilt>n,n,{timeout:120000});await p.waitForTimeout(700)};
