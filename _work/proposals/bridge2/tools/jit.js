// node jit.js inst.html jobs.json outdir : close-ups of each bridge end from both sides; two renders with a tiny camera jitter, and their difference
const {chromium}=require('playwright');const fs=require('fs');const SP='/tmp/claude-0/s/053378638906/scratchpad/';const T3=SP+'t3/node_modules/three/';
const [HTML,JOBS,OUT]=process.argv.slice(2);const jobs=JSON.parse(fs.readFileSync(JOBS,'utf8'));fs.mkdirSync(OUT,{recursive:true});
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:700,height:500}});const errs=[];
 p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
 await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
 await p.goto('file://'+HTML);await p.waitForFunction(()=>window.__mk&&window.__THREE,null,{timeout:90000});
 for(const j of jobs){await p.evaluate(([n,bd,o])=>{window.__mk(n,bd,o)},[j.n,j.b,j.o||{}]);await p.waitForTimeout(800);
  const res=await p.evaluate(()=>{const L=window.__town.lay,N=L.N,br=L.all.filter(c=>c.t==='bridge'),al=br[0].dir==='i',r=br[0]._br,THREE=window.__THREE,Wd=window.__world,c=window.__cam,R=window.__renderer;
   const W=(u,y,o)=>Wd.localToWorld(new THREE.Vector3((al?r.s0+u:0)+(al?0:o)+(al?0:0),y,0).set(al?r.s0+u:(br[0].i-N/2+.5)+o,y,al?(br[0].j-N/2+.5)+o:r.s0+u));
   R.setPixelRatio(1);R.setSize(700,500,false);c.aspect=1.4;c.fov=40;c.near=.02;c.updateProjectionMatrix();if(window.__ctl)window.__ctl.enabled=false;(window.__getFade()||[]).forEach(f=>{try{f()}catch(e){}});
   const shots=[];for(const e of [0,1])for(const s of [-1,1])for(const [du,dy,dout] of [[.35,.12,.75],[.22,.02,.28],[.7,.06,.12]]){const U=e?r.L:0,ue=e?-1:1,t=W(U,.27,s*.5),pos=W(U+ue*du,.27+dy,s*(.5+dout));const one=jit=>{c.position.copy(pos).add(new THREE.Vector3(jit,jit*.7,-jit*.5));c.lookAt(t);c.updateMatrixWorld(true);
      if(window.__composer){window.__composer.setPixelRatio(1);window.__composer.setSize(700,500);window.__composer.render()}else R.render(window.__scene,c);return R.domElement.toDataURL('image/png')};
     shots.push([e,s,du,one(0),one(.0004)])}return shots});
  for(const [e,s,du,a,b2] of res){const tag=`${j.tag}_e${e}_s${s>0?'p':'m'}_${du>.5?"c":du>.3?"a":"b"}`;fs.writeFileSync(`${OUT}/${tag}_0.png`,Buffer.from(a.split(',')[1],'base64'));fs.writeFileSync(`${OUT}/${tag}_1.png`,Buffer.from(b2.split(',')[1],'base64'))}
  console.log(j.tag,res.length,'errs',errs.length)}
 await b.close()})();
