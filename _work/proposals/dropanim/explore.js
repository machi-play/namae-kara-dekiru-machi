const {chromium}=require('playwright');const fs=require('fs');
const SP='/tmp/claude-0/s/053378638906/scratchpad/';const T3=SP+'t3/node_modules/three/';
let h=fs.readFileSync('/home/user/proposals/dropanim/app_src.html','utf8');
const rep=(a,b)=>{if(!h.includes(a))console.error('MISSING',a.slice(0,60));h=h.replace(a,b)};
rep('town.lay=layout(town);const T=town;','town.lay=layout(town);const T=town;window.__town=town;');
rep('world=new THREE.Group();scene.add(world);','world=new THREE.Group();scene.add(world);window.__world=world;');
const HTML=SP+'dz_explore.html';fs.writeFileSync(HTML,h);
const names=process.argv.slice(2);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:900,height:600}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
await p.goto('file://'+HTML);await p.waitForTimeout(1500);
for(const nm of names){const [n,m]=nm.split(':');await p.click('#m1');await p.fill('#n1',n);await p.selectOption('#b1m',m||'4');await p.click('#go');await p.waitForTimeout(2500);
 const r=await p.evaluate(()=>{const T=window.__town;let inst=0,meshes=0;window.__world.children.forEach(o=>{if(o.isInstancedMesh)inst+=o.count;else meshes++});
  return {ter:T.ter,fx:[...T.fx],flk:T.flk,N:T.lay&&T.lay.C.length,inst,meshes,season:T.season}});
 console.log(nm,JSON.stringify(r))}
console.log('ERR',errs.slice(0,3).join('\n'));await b.close()})();
