// node shoot.js html jobs.json outdir   jobs:[{tag,n,b,o,views:[{az(rel to face),el,dist,W,H}]}]
const {chromium}=require('playwright');const fs=require('fs');
const SP='/tmp/claude-0/s/053378638906/scratchpad/';const T3=SP+'t3/node_modules/three/';
const [HTML,JOBS,OUT]=process.argv.slice(2);const jobs=JSON.parse(fs.readFileSync(JOBS,'utf8'));fs.mkdirSync(OUT,{recursive:true});
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
let p=null,errs=[],k=0;const fresh=async()=>{if(p)await p.close().catch(()=>{});p=await b.newPage({viewport:{width:800,height:600}});p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
 await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));await p.route('https://fonts.gstatic.com/**',r=>r.fulfill({body:'',contentType:'font/woff2'}));
 await p.goto('file://'+HTML);await p.evaluate(d=>{window.__DPR=d},+(process.env.DPR||1));await p.waitForFunction(()=>window.__THREE&&window.__mk,null,{timeout:90000})};
for(const j of jobs){if(k++%5===0)await fresh();errs=[];
 try{const info=await p.evaluate(([n,bd,o,lgv])=>{window.__lms=[];if(lgv!==undefined)window.__LGV=lgv;const r=window.__mk(n,bd,o);r.lms=window.__lms.slice();return r},[j.n,j.b,j.o||{},j.lgv]);await p.waitForTimeout(1500);
  const L=info.lms.find(l=>l[0]===(j.o&&j.o.lm))||info.lms[0];
  for(let vi=0;vi<(j.views||[{}]).length;vi++){const v=(j.views||[{}])[vi];
   const url=await p.evaluate(([v,L])=>{const r=window.__renderer,c=window.__cam,THREE=window.__THREE;const W=v.W||800,H=v.H||600;r.setPixelRatio(+(window.__DPR||1));r.setSize(W,H,false);c.aspect=W/H;
    const Wd=window.__world;Wd.updateMatrixWorld(true);const f0=L[4],lx=v.lx||0,lz=v.lz||0;const t=v.wx!==undefined?Wd.localToWorld(new THREE.Vector3(v.wx,v.wy,v.wz)):Wd.localToWorld(new THREE.Vector3(L[1]+lx*Math.cos(f0)+lz*Math.sin(f0)+(v.dx||0),L[2]+(v.ly||0)+(v.dy||0),L[3]-lx*Math.sin(f0)+lz*Math.cos(f0)+(v.dz||0)));const az=(v.wx!==undefined?0:L[4])+(v.az||0),el=v.el===undefined?.6:v.el,d=v.dist||4;
    if(window.__ctl)window.__ctl.enabled=false;
    c.position.set(t.x+d*Math.cos(el)*Math.sin(az),t.y+d*Math.sin(el),t.z+d*Math.cos(el)*Math.cos(az));c.near=.02;c.fov=v.fov||45;c.updateProjectionMatrix();c.lookAt(t);c.updateMatrixWorld(true);
    (window.__getFade()||[]).forEach(f=>{try{f()}catch(e){}});
    if(window.__composer){window.__composer.setPixelRatio(+(window.__DPR||1));window.__composer.setSize(W,H);window.__composer.render()}else r.render(window.__scene,c);return r.domElement.toDataURL('image/png')},[v,L]);
   fs.writeFileSync(OUT+'/'+j.tag+'_'+vi+'.png',Buffer.from(url.split(',')[1],'base64'))}
  console.log(j.tag,info.ter,info.season,info.lm,info.lm2||'',JSON.stringify(info.lms.map(l=>[l[0],+l[1].toFixed(2),+l[3].toFixed(2),+(l[4]*180/Math.PI).toFixed(0),l[5]])),errs.slice(0,2).join(' | '))}
 catch(e){console.log(j.tag,'FAIL',e.message.slice(0,300));await fresh()}}
await Promise.race([b.close(),new Promise(r=>setTimeout(r,5000))]);process.exit(0)})();
