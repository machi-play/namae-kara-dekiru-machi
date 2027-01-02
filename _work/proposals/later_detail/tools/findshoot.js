// node findshoot.js html jobs.json outdir   jobs:[{tag,n,b,o,find:{hex,geo,r,idx},views:[{az(rel. to the found mesh's world yaw),el,dist,W,H,dy}]}]
const {chromium}=require('playwright');const fs=require('fs');
const SP='/tmp/claude-0/s/053378638906/scratchpad/';const T3=SP+'t3/node_modules/three/';
const [HTML,JOBS,OUT]=process.argv.slice(2);const jobs=JSON.parse(fs.readFileSync(JOBS,'utf8'));fs.mkdirSync(OUT,{recursive:true});
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
let p=null,errs=[],k=0;const fresh=async()=>{if(p)await p.close().catch(()=>{});p=await b.newPage({viewport:{width:800,height:600}});p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
 await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));await p.route('https://fonts.gstatic.com/**',r=>r.fulfill({body:'',contentType:'font/woff2'}));
 await p.goto('file://'+HTML);await p.evaluate(d=>{window.__DPR=d},+(process.env.DPR||1));await p.waitForFunction(()=>window.__THREE&&window.__mk,null,{timeout:90000})};
for(const j of jobs){if(k++%5===0)await fresh();errs=[];
 try{const info=await p.evaluate(([n,bd,o])=>window.__mk(n,bd,o),[j.n,j.b,j.o||{}]);await p.waitForTimeout(+(j.wait||1500));
  for(let vi=0;vi<j.views.length;vi++){const v=j.views[vi];
   const r=await p.evaluate(([v,F])=>{const R=window.__renderer,c=window.__cam,THREE=window.__THREE,Wd=window.__world;Wd.updateMatrixWorld(true);
    const hits=[];Wd.traverse(o=>{if(!o.isMesh||o.isInstancedMesh)return;const m=Array.isArray(o.material)?o.material[0]:o.material;if(!m||!m.color)return;if(F.hex&&m.color.getHexString()!==F.hex)return;if(F.geo&&o.geometry.type!==F.geo)return;
      if(F.r!==undefined){const pr=o.geometry.parameters||{};if(Math.abs((pr.radiusTop??pr.radius??-1)-F.r)>1e-4)return}hits.push(o)});
    if(!hits.length)return {n:0};const o=hits[Math.min(F.idx||0,hits.length-1)];const t=o.getWorldPosition(new THREE.Vector3());t.y+=(v.dy||0);const q=o.getWorldQuaternion(new THREE.Quaternion());const e=new THREE.Euler().setFromQuaternion(q,'YXZ');
    const W=v.W||800,H=v.H||600;R.setPixelRatio(1);R.setSize(W,H,false);c.aspect=W/H;const az=(F.noyaw?0:e.y)+(v.az||0),el=v.el??.3,d=v.dist||.5;if(window.__ctl)window.__ctl.enabled=false;
    c.position.set(t.x+d*Math.cos(el)*Math.sin(az),t.y+d*Math.sin(el),t.z+d*Math.cos(el)*Math.cos(az));c.near=.005;c.fov=v.fov||45;c.updateProjectionMatrix();c.lookAt(t);c.updateMatrixWorld(true);
    (window.__getFade()||[]).forEach(f=>{try{f()}catch(e){}});if(window.__composer){window.__composer.setPixelRatio(+(window.__DPR||1));window.__composer.setSize(W,H);window.__composer.render()}else R.render(window.__scene,c);
    return {n:hits.length,url:R.domElement.toDataURL('image/png'),pos:[t.x,t.y,t.z].map(x=>+x.toFixed(3))}},[v,j.find]);
   if(r.url)fs.writeFileSync(OUT+'/'+j.tag+'_'+vi+'.png',Buffer.from(r.url.split(',')[1],'base64'));if(vi===0)console.log(j.tag,'hits',r.n,JSON.stringify(r.pos),info.lm,errs.slice(0,2).join('|'))}}
 catch(e){console.log(j.tag,'FAIL',e.message.slice(0,300));await fresh()}}
await Promise.race([b.close(),new Promise(r=>setTimeout(r,5000))]);process.exit(0)})();
