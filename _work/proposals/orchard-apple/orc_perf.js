// node orc_perf.js : whole-island view of the town 果林, per variant x season: draw calls and triangles of one rendered frame (shadow pass included),
// and the orchard's own share (triangles of the orchard geometry, and how many meshes / instanced meshes hold it)
const {chromium}=require('playwright');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const VS=(process.env.VS||'0,5,7,8,9').split(','),SS=(process.env.SS||'春,夏,秋,冬').split(',');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:1100,height:760}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
for(const v of VS)for(const s of SS){
 await p.goto(`file:///home/user/proposals/orchard-apple/index.html?v=${v}&s=${encodeURIComponent(s)}&t=${encodeURIComponent('昼')}`);
 await p.waitForFunction(()=>window.__R3&&document.getElementById('mk').hidden&&window.__orcCells,null,{timeout:90000});await p.waitForTimeout(3500);
 const r=await p.evaluate(async()=>{const {renderer,world}=window.__R3.dbg();document.getElementById('ovp').open=false;
   const inf=renderer.info;inf.autoReset=false;await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));inf.reset();await new Promise(r=>requestAnimationFrame(r));
   const out={calls:inf.render.calls,tris:inf.render.triangles};inf.autoReset=true;
   const R=window.__orcRec;let ot=0;R.forEach(o=>{ot+=(o.g.index?o.g.index.count:o.g.attributes.position.count)/3});out.orcTris=ot;
   let im=0,imTris=0;world.traverse(o=>{if(o.isInstancedMesh&&o.userData.orcInst){im++;imTris+=o.geometry.attributes.position.count/3*o.count}});out.orcInstMeshes=im;out.orcInstTris=imTris;
   let meshes=0;world.traverse(o=>{if(o.isMesh)meshes++});out.meshes=meshes;return out});
 console.log(v,s,JSON.stringify(r))}
console.log('errs',errs.slice(0,5).join('\n'));await b.close()})();
