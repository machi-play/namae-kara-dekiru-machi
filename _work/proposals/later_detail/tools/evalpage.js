// node evalpage.js html n b optsJSON exprFile : build a town and print JSON of the expression (a function body returning a value)
const {chromium}=require('playwright');const fs=require('fs');const SP='/tmp/claude-0/s/053378638906/scratchpad/';const T3=SP+'t3/node_modules/three/';
const [HTML,n,b,O,EX]=process.argv.slice(2);
(async()=>{const br=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await br.newPage({viewport:{width:600,height:400}});const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
 await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
 await p.goto('file://'+HTML);await p.waitForFunction(()=>window.__mk&&window.__THREE,null,{timeout:90000});
 const info=await p.evaluate(([n,b,o])=>{window.__CON=[];return window.__mk(n,b,o)},[n,b,JSON.parse(O||'{}')]);
 const r=await p.evaluate(new Function(fs.readFileSync(EX,'utf8')));console.log(JSON.stringify({info,r,errs}));await br.close()})();
