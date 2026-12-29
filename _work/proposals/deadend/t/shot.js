// node shot.js inst.html jobs.json outdir : jobs [{tag,n,b,o,views:[{eye:[x,y,z],tgt:[x,y,z],fov,W,H}]}] (world-local coords), pixel ratio 2
const L=require('./lib.js');const fs=require('fs');const [HTML,JOBS,OUT]=process.argv.slice(2);const jobs=JSON.parse(fs.readFileSync(JOBS,'utf8'));fs.mkdirSync(OUT,{recursive:true});
(async()=>{const o=await L.open(HTML,{width:900,height:700});await o.p.waitForFunction(()=>window.__mk&&window.__THREE,null,{timeout:90000});
 for(const j of jobs){await o.p.evaluate(([n,bd,op])=>{window.__DE=[];window.__mk(n,bd,op)},[j.n,j.b,j.o||{}]);await o.p.waitForTimeout(1500);
  for(let vi=0;vi<j.views.length;vi++){const v=j.views[vi];
   const url=await o.p.evaluate(v=>{const r=window.__renderer,c=window.__cam,T=window.__THREE,W=v.W||900,H=v.H||600;r.setPixelRatio(2);r.setSize(W,H,false);c.aspect=W/H;
    const Wd=window.__world;Wd.updateMatrixWorld(true);if(window.__ctl)window.__ctl.enabled=false;const e=Wd.localToWorld(new T.Vector3(...v.eye)),t=Wd.localToWorld(new T.Vector3(...v.tgt));
    c.position.copy(e);c.near=.005;c.fov=v.fov||40;c.updateProjectionMatrix();c.lookAt(t);c.updateMatrixWorld(true);(window.__getFade()||[]).forEach(f=>{try{f()}catch(e){}});
    if(window.__composer){window.__composer.setPixelRatio(2);window.__composer.setSize(W,H);window.__composer.render()}else r.render(window.__scene,c);return r.domElement.toDataURL('image/png')},v);
   fs.writeFileSync(OUT+'/'+j.tag+'_'+vi+'.png',Buffer.from(url.split(',')[1],'base64'))}
  console.log(j.tag,'ok',o.errs.slice(0,2))}
 await o.b.close()})();
