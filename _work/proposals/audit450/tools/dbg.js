const {chromium}=require('playwright');const fs=require('fs');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';const O='/tmp/claude-0/s/053378638906/scratchpad/a450/';
const INST=O+'index_orig_shot.html';
const route=async p=>{await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}))};
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 {const p=await b.newPage({viewport:{width:1000,height:750}});p.on('pageerror',e=>console.log('ERR',e.message));await route(p);
 await p.goto('file://'+INST);await p.waitForFunction(()=>window.__R3g&&document.querySelector('#stage canvas'),null,{timeout:180000});
 await p.evaluate(()=>{document.getElementById('n1').value='雪虹';document.getElementById('b1').value='2000-01-01';document.getElementById('f').requestSubmit()});
 for(let i=0;i<8;i++){await p.waitForTimeout(5000);console.log(i,JSON.stringify(await p.evaluate(()=>{const s=document.getElementById('stage'),c=s.querySelector('canvas'),r=c.getBoundingClientRect();return {busy:!!window.__R3g.busy,par:s.parentElement.id||s.parentElement.className,cr:[r.x,r.y,r.width,r.height].map(Math.round),cam:window.__cam.position.toArray().map(x=>+x.toFixed(2)),wc:window.__world.children.length,calls:window.__renderer.info.render.calls,ws:window.__world.scale.x,wp:window.__world.position.toArray()}})));
  if(i%3==2)await p.screenshot({path:O+'dbg'+i+'.png'})}
 await p.evaluate(()=>window.__pose(0,0,0));await p.waitForTimeout(3000);await p.screenshot({path:O+'dbgpose.png'});await p.close()}
 {const SRC='/home/user/proposals/audit450/index_orig.html',PI=O+'probe.html';require('/tmp/claude-0/s/053378638906/scratchpad/lg33/q/tools/instr2.js')(SRC,PI);
 let h=fs.readFileSync(PI,'utf8');const a="window.__LMALL=";h=h.replace(a,()=>"window.__lay=(n,b)=>{const t=makeTown('one',n,b);t.lay=layout(t);return {n,b,name:t.name,time:t.time,season:t.season,fx:[...t.fx],shed:t.lay.all.filter(c=>c.use&&c.use.k==='shed').length}};"+a);fs.writeFileSync(PI,h);
 const p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));await route(p);await p.goto('file://'+PI);await p.waitForFunction(()=>window.__lay,null,{timeout:180000});
 const R=[];for(const n of ['夕子','月子','旭子','朝子','夕奈','月奈','朝奈','宵子','夕香','晩子','朝香','陽子','花子','旭','朝雪','雪虹','虹冬','冬虹','雪七','七雪','雫雪'])for(const m of [1,2,5,10,12]){const bd=`2000-${String(m).padStart(2,'0')}-01`;R.push(await p.evaluate(([n,bd])=>window.__lay(n,bd),[n,bd]))}
 fs.writeFileSync(O+'probe.json',JSON.stringify(R));R.forEach(r=>console.log(r.n,r.b,r.name,r.time,r.season,'shed',r.shed,r.fx.join(',')));await p.close()}
 await b.close()})();
