// node errgate.js inst.html jobs.json : build each town, count page errors
const {chromium}=require('playwright');const fs=require('fs');const SP='/tmp/claude-0/s/053378638906/scratchpad/';const T3=SP+'t3/node_modules/three/';
const [HTML,JOBS]=process.argv.slice(2);const jobs=JSON.parse(fs.readFileSync(JOBS,'utf8'));
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});let p,errs=[],tot=0,n=0;
 const fresh=async()=>{if(p)await p.close();p=await b.newPage({viewport:{width:400,height:300}});p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
  await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
  await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
  await p.goto('file://'+HTML);await p.waitForFunction(()=>window.__mk&&window.__THREE,null,{timeout:90000})};
 let k=0;for(const j of jobs){if(k++%8===0)await fresh();errs=[];
  try{await p.evaluate(([n,bd,o])=>window.__mk(n,bd,o),[j.n,j.b,j.o||{}]);n++}catch(e){errs.push('FAIL '+e.message)}
  if(errs.length){tot+=errs.length;console.log(j.n,j.b,JSON.stringify(j.o),errs.slice(0,2).join(' | ').slice(0,300))}}
 console.log('built',n,'of',jobs.length,'errors',tot);await b.close()})();
