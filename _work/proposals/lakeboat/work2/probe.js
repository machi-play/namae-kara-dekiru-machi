// node probe.js app.html : build 湖太 and sample the boats out on the lake: heading (rotation.y of the hull group) every 100 ms of scene time
const {chromium}=require('playwright');const fs=require('fs');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const SRC=process.argv[2],INST=SRC.replace(/\.html$/,'_pr.html');require('/tmp/claude-0/s/053378638906/scratchpad/lg33/q/tools/instr2.js')(SRC,INST);
let h=fs.readFileSync(INST,'utf8');h=h.replace("  R3.spin=v=>{controls.autoRotate=v};","  R3.spin=v=>{controls.autoRotate=v};window.__R3g=R3;");fs.writeFileSync(INST,h);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:400,height:300}});
await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>r.fulfill({path:T3+r.request().url().split('three@0.160.0/')[1],contentType:'application/javascript'}));
await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
await p.goto('file://'+INST,{timeout:0,waitUntil:'domcontentloaded'});await p.waitForFunction(()=>window.__mk&&window.__R3g,null,{timeout:0});
await p.evaluate(()=>window.__mk('湖太','2000-07-01',{time:'昼'}));await p.waitForFunction(()=>!window.__R3g.busy,null,{timeout:0});
const r=await p.evaluate(()=>{const W=window.__world,A=window.__getAnim();const before=new Map();W.traverse(o=>{if(o.isGroup)before.set(o,o.position.x+','+o.position.z)});
 A.forEach(f=>f(10000));const mv=[];W.traverse(o=>{if(o.isGroup&&before.has(o)&&before.get(o)!==o.position.x+','+o.position.z)mv.push(o)});
 A.forEach(f=>f(10100));const mv2=mv.filter(o=>Math.abs(o.rotation.y)>=0);const out=[];
 // keep groups that keep moving and whose parent is the world (the boats)
 const boats=mv2.filter(o=>o.parent===W);for(const g of boats){const ys=[];for(let t=10000;t<70000;t+=100){A.forEach(f=>f(t));ys.push(g.rotation.y)}
  let mx=0,sum=0,n=0;for(let i=1;i<ys.length;i++){let d=ys[i]-ys[i-1];d=Math.atan2(Math.sin(d),Math.cos(d));d=Math.abs(d);mx=Math.max(mx,d);sum+=d;n++}
  let j=0;for(let i=2;i<ys.length;i++){let a=ys[i]-ys[i-1],c=ys[i-1]-ys[i-2];a=Math.atan2(Math.sin(a),Math.cos(a));c=Math.atan2(Math.sin(c),Math.cos(c));j=Math.max(j,Math.abs(a-c))}
  out.push({maxStep:+(mx*57.3).toFixed(2),meanStep:+(sum/n*57.3).toFixed(3),maxJerk:+(j*57.3).toFixed(2)})}return out});
console.log(JSON.stringify(r));await b.close()})();
