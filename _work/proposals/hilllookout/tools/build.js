// node build.js app.html out.json jobs.json : full 3D build (instr2 __mk) of each town; reports whether the lookout park got its gate (the walk reaches it), stairs, errors
const {chromium}=require('playwright');const fs=require('fs');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const [SRC,OUT,JOBS]=process.argv.slice(2);const INST=SRC.replace(/\.html$/,'_bld.html');
require('/tmp/claude-0/s/053378638906/scratchpad/lg33/q/tools/instr2.js')(SRC,INST);
{let h=fs.readFileSync(INST,'utf8');const a="  R3.spin=v=>{controls.autoRotate=v};",z="renderSaved();setMode('one');";if(h.split(a).length!==2||h.split(z).length!==2)throw 'anchor';h=h.replace(a,()=>a+'window.__R3g=R3;').replace(z,()=>z+'window.__seen=seenIn;');fs.writeFileSync(INST,h)}
const jobs=JSON.parse(fs.readFileSync(JOBS,'utf8'));
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});let p,errs=[];const out=[];
 const fresh=async()=>{if(p)await p.close();p=await b.newPage({viewport:{width:640,height:480}});p.on('pageerror',e=>errs.push(e.message));
  await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
  await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));await p.goto('file://'+INST);await p.waitForFunction(()=>window.__mk&&window.__R3g&&window.__seen,null,{timeout:120000})};
 for(let t=0;t<jobs.length;t++){if(t%6===0)await fresh();const [m,n,bd,n2,b2]=jobs[t];const e0=errs.length;
  try{await p.evaluate(([m,n,bd,n2,b2])=>window.__mk(n,bd,m==='two'?{mode:'two',n2,b2}:{}),[m,n,bd,n2,b2]);await p.waitForFunction(()=>window.__R3g&&!window.__R3g.busy,null,{timeout:600000});await p.waitForTimeout(300);
   const r=await p.evaluate(()=>{const T=window.__town,L=T.lay;const c=L.all.find(c=>c.o?.k==='lm'&&c.o.ref.lm==='lookout');const R=c&&c.o.ref;
     return {name:T.name,lms:L.lms,lk:!!R,gate:R?!!R.gate:null,gateT:R&&R.gate?R.gate.t:null,lkp:L.all.filter(c=>c.lkp).map(c=>c.t==='grass'&&!(c.o&&c.o.k==='b')?0:1).reduce((a,b)=>a+b,0),seen:window.__seen(T).lm,sym:[...document.querySelectorAll('#prof dd')].map(e=>e.textContent).join('/')}});
   out.push({j:jobs[t],...r,errs:errs.length-e0})}catch(e){out.push({j:jobs[t],fail:e.message.slice(0,200)});await fresh()}}
 fs.writeFileSync(OUT,JSON.stringify(out));console.log('ok',out.length,'errs',errs.length,errs.slice(0,3).join(' | '));await b.close();fs.unlinkSync(INST)})();
