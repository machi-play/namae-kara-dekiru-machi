// node shot.js html jobs.json outdir   jobs:[{tag,n,b,o,views:[{at:'gdn'|'arch'|'way'|[dx,dz], az,el,d,W,H,dy,fov}],person:'arch',video:{frames,secs}}]
// builds each town, aims at the garden (the middle of its lots), its arch, or its way in, saves PNGs; video: frames of the arch's visitor walking under it
const {chromium}=require('playwright');const fs=require('fs');
const SP='/tmp/claude-0/s/053378638906/scratchpad/';const T3=SP+'t3/node_modules/three/';
const [HTML,JOBS,OUT]=process.argv.slice(2);const jobs=JSON.parse(fs.readFileSync(JOBS,'utf8'));fs.mkdirSync(OUT,{recursive:true});
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
let p=null,errs=[];const fresh=async()=>{if(p)await p.close().catch(()=>{});p=await b.newPage({viewport:{width:800,height:600}});p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
 await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));await p.route('https://fonts.gstatic.com/**',r=>r.fulfill({body:'',contentType:'font/woff2'}));
 await p.goto('file://'+HTML);await p.waitForFunction(()=>window.__THREE&&window.__mk,null,{timeout:120000})};
let k=0;for(const j of jobs){if(k++%3===0)await fresh();errs=[];
 try{await p.evaluate(([n,bd,o])=>{window.__r0=window.__mk(n,bd,o)},[j.n,j.b,j.o||{}]);await p.waitForFunction(()=>window.__R3&&!window.__R3.busy,null,{timeout:300000});await p.waitForTimeout(400);
  const info=await p.evaluate(()=>{const T=window.__town,L=T.lay,N=L.N,G=L.all.filter(c=>c.gdn),pos=c=>[c.i-N/2+.5,c.e*.3,c.j-N/2+.5];
    const m=G.length?G.map(pos).reduce((a,v)=>a.map((x,i)=>x+v[i]/G.length),[0,0,0]):[0,0,0];
    /* the arch: a garden lot whose middle walk has posts drawn (dark green frame batch near its head) */
    const ar=G.filter(c=>(c.i+c.j)%2===0).map(pos);return {gdn:G.map(c=>c.i+','+c.j),m,ar,season:T.season,N,ty:G[0]?G[0].e*.3:0}});
  for(let vi=0;vi<j.views.length;vi++){const v=j.views[vi];
   const az0=v.az??0;const at=v.lot?[v.lot[0]-info.N/2+.5+(v.lot[2]||0),info.ty,v.lot[1]-info.N/2+.5+(v.lot[3]||0)]:v.at==='arch'?[info.ar[v.ai||0][0],info.ar[v.ai||0][1],info.ar[v.ai||0][2]+(v.az0??-.38)]:Array.isArray(v.at)?[info.m[0]+v.at[0],info.m[1],info.m[2]+v.at[1]]:info.m;
   /* seek: the time the visitor nearest the target passes it (searched over 3 minutes), the frames centred on it */
   if(v.seek){v.t=await p.evaluate(([at,v])=>{const Wd=window.__world,P=[];Wd.traverse(o=>{if(o.userData.person)P.push(o)});let best=[1e9,0];
     for(let t=0;t<180000;t+=100){(window.__getAnim()||[]).forEach(f=>{try{f(t)}catch(e){}});P.forEach(o=>{const x=o.parent.position.x+o.position.x,z=o.parent.position.z+o.position.z,d=Math.hypot(x-at[0],z-at[2]);if(d<best[0])best=[d,t]})}
     return best[1]-(v.frames/2)*v.dt},[at,v])}
   const frames=v.frames||1;for(let fi=0;fi<frames;fi++){
   const url=await p.evaluate(([v,at,fi,frames])=>{const r=window.__renderer,c=window.__cam,THREE=window.__THREE;const W=v.W||800,H=v.H||600;r.setPixelRatio(v.dpr||1);r.setSize(W,H,false);c.aspect=W/H;
    const Wd=window.__world;if(v.person&&!window.__pp){const g=new THREE.Group(),m=col=>new THREE.MeshStandardMaterial({color:col,roughness:.8});[-1,1].forEach(e=>{const l=new THREE.Mesh(new THREE.CylinderGeometry(.011,.012,.05,6),m('#4a4d55'));l.position.set(e*.014,.053,0);g.add(l)});
      const bd=new THREE.Mesh(new THREE.CapsuleGeometry(.033,.045,3,8),m('#3d78b0'));bd.position.y=.113;const hd=new THREE.Mesh(new THREE.SphereGeometry(.032,10,8),m('#f1c9a5'));hd.position.y=.198;g.add(bd,hd);
      g.traverse(o=>{o.castShadow=true});g.position.set(at[0]+(v.person[0]||0),at[1]+.01,at[2]+(v.person[1]||0));Wd.add(g);window.__pp=g}
    if(v.t!==undefined)(window.__getAnim()||[]).forEach(f=>{try{f(v.t+fi*(v.dt||0))}catch(e){}});
    Wd.updateMatrixWorld(true);const t=Wd.localToWorld(new THREE.Vector3(at[0],at[1]+(v.dy||0),at[2]));const az=(v.az??0)*Math.PI/180,el=(v.el??32)*Math.PI/180,d=v.d||3;
    if(window.__ctl)window.__ctl.enabled=false;
    c.position.set(t.x+d*Math.cos(el)*Math.sin(az),t.y+d*Math.sin(el),t.z+d*Math.cos(el)*Math.cos(az));c.near=.02;c.fov=v.fov||40;c.updateProjectionMatrix();c.lookAt(t);c.updateMatrixWorld(true);
    (window.__getFade()||[]).forEach(f=>{try{f()}catch(e){}});
    if(window.__composer){window.__composer.setPixelRatio(v.dpr||1);window.__composer.setSize(W,H);window.__composer.render()}else r.render(window.__scene,c);return r.domElement.toDataURL('image/png')},[v,at,fi,frames]);
   fs.writeFileSync(OUT+'/'+j.tag+'_'+vi+(frames>1?'_'+String(fi).padStart(3,'0'):'')+'.png',Buffer.from(url.split(',')[1],'base64'))}
   await p.evaluate(()=>{if(window.__pp){window.__pp.parent.remove(window.__pp);window.__pp=null}})}
  console.log(j.tag,info.season,JSON.stringify(info.gdn),'arch-lots',JSON.stringify(info.ar.map(a=>a.map(x=>+x.toFixed(2)))),errs.slice(0,2).join(' | '))}
 catch(e){console.log(j.tag,'FAIL',e.message.slice(0,300));await fresh()}}
await Promise.race([b.close(),new Promise(r=>setTimeout(r,5000))]);process.exit(0)})();
