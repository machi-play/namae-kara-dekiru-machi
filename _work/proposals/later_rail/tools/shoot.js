// node shoot.js html jobs.json outdir : jobs [{tag,n,b,views:[{tag,t:[x,y,z],c:[x,y,z],fov,W,H}]}]  coordinates in the station's local frame
const L=require('./lib.js'),fs=require('fs');
const [HTML,JOBS,OUT]=process.argv.slice(2);const jobs=JSON.parse(fs.readFileSync(JOBS,'utf8'));fs.mkdirSync(OUT,{recursive:true});
(async()=>{const b=await L.launch();let p=null;
 for(const j of jobs){if(p)await p.close();p=await L.open(b,HTML,{width:j.W||900,height:j.H||620});
  const info=await p.evaluate(([n,bd,lm])=>{window.__lms=[];const r=window.__mk(n,bd,lm?{lm}:{});const st=window.__lms.find(l=>l[0]==='station');window.__ST=st;return {r,st}},[j.n,j.b,j.lm]);
  await p.waitForTimeout(j.wait||2500);
  if(j.t!=null)await p.evaluate(T=>{window.__simHold=1;const A=window.__getAnim();for(let t=T-4000;t<=T;t+=16)A.forEach(f=>{try{f(t)}catch(e){}})},j.t);
  if(j.js)await p.evaluate(j.js);
  for(const v of j.views){const url=await p.evaluate(v=>{const THREE=window.__THREE,r=window.__renderer,c=window.__cam,st=window.__ST,W=v.W||900,H=v.H||620;
    const toW=a=>{const q=new THREE.Vector3(a[0],a[1],a[2]).applyAxisAngle(new THREE.Vector3(0,1,0),st[4]).add(new THREE.Vector3(st[1],st[2],st[3]));return window.__world.localToWorld(q)};
    window.__world.updateMatrixWorld(true);if(window.__ctl)window.__ctl.enabled=false;r.setPixelRatio(1);r.setSize(W,H,false);c.aspect=W/H;c.fov=v.fov||45;c.near=.02;
    const t=toW(v.t),cp=toW(v.c);c.position.copy(cp);c.updateProjectionMatrix();c.lookAt(t);c.updateMatrixWorld(true);
    if(window.__ctl){window.__ctl.target.copy(t)}
    (window.__getFade()||[]).forEach(f=>{try{f()}catch(e){}});
    if(window.__composer){window.__composer.setPixelRatio(1);window.__composer.setSize(W,H);window.__composer.render()}else r.render(window.__scene,c);return r.domElement.toDataURL('image/png')},v);
   fs.writeFileSync(OUT+'/'+j.tag+'_'+v.tag+'.png',Buffer.from(url.split(',')[1],'base64'))}
  console.log(j.tag,JSON.stringify(info.r).slice(0,200),'errs',p.errs.length,p.errs.slice(0,2).join('|'))}
 await b.close()})();
