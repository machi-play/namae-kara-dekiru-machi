// node gshot.js html jobs.json outdir   jobs:[{tag,n,b,o,views:[{az,el,d,W,H,at:[x,y,z]|'gdn'}],person:1}]
// builds each town (instrumented page), aims at the centroid of the garden lots (c.gdn) or the field, saves PNGs; prints info + garden lots
const {chromium}=require('playwright');const fs=require('fs');
const SP='/tmp/claude-0/s/053378638906/scratchpad/';const T3=SP+'t3/node_modules/three/';
const [HTML,JOBS,OUT]=process.argv.slice(2);const jobs=JSON.parse(fs.readFileSync(JOBS,'utf8'));fs.mkdirSync(OUT,{recursive:true});
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
let p=null,errs=[],k=0;const fresh=async()=>{if(p)await p.close().catch(()=>{});p=await b.newPage({viewport:{width:800,height:600}});p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
 await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));await p.route('https://fonts.gstatic.com/**',r=>r.fulfill({body:'',contentType:'font/woff2'}));
 await p.goto('file://'+HTML,{timeout:0,waitUntil:'domcontentloaded'});await p.waitForFunction(()=>window.__THREE&&window.__mk,null,{timeout:120000})};
for(const j of jobs){if(k++%4===0)await fresh();errs=[];
 try{await p.evaluate(([n,bd,o])=>{window.__r0=window.__mk(n,bd,o)},[j.n,j.b,j.o||{}]);await p.waitForFunction(()=>window.__R3&&!window.__R3.busy,null,{timeout:300000});const info=await p.evaluate(([n,bd,o])=>{const r=window.__r0;const T=window.__town,L=T.lay,N=L.N;
    const gd=L.all.filter(c=>c.gdn),fl=L.all.filter(c=>c.fld),cs=gd.length?gd:fl;r.gk=T.gk||null;r.gdn=gd.map(c=>[c.i,c.j]);r.nfld=fl.length;r.mean=document.getElementById('mean').textContent;
    if(gd.length){const c=gd[0],C=L.C,s=(c.__s&&(c.__s[0]||c.__s[1]))?c.__s:[[1,0],[-1,0],[0,1],[0,-1]].find(([a,b])=>C[c.i+a]?.[c.j+b]?.o?.k==='b')||[[1,0],[-1,0],[0,1],[0,-1]].find(([a,b])=>{const n=C[c.i+a]?.[c.j+b];return !n||n.t!=='grass'})||[0,-1];r.saz=Math.atan2(-s[0],-s[1])*180/Math.PI}else r.saz=16;r.at=cs.length?[cs[0].i-N/2+.5,cs[0].e*.3,cs[0].j-N/2+.5]:[0,0,0];return r},[j.n,j.b,j.o||{}]);
  await p.waitForFunction(()=>window.__R3&&!window.__R3.busy,null,{timeout:300000});await p.waitForTimeout(500);
  for(let vi=0;vi<(j.views||[{}]).length;vi++){const v=(j.views||[{}])[vi];
   const url=await p.evaluate(([v,at,saz,person])=>{const r=window.__renderer,c=window.__cam,THREE=window.__THREE;const W=v.W||800,H=v.H||600;r.setPixelRatio(1);r.setSize(W,H,false);c.aspect=W/H;
    const Wd=window.__world;if(person&&!window.__pp){const g=new THREE.Group(),m=col=>new THREE.MeshStandardMaterial({color:col,roughness:.8});[-1,1].forEach(e=>{const l=new THREE.Mesh(new THREE.CylinderGeometry(.011,.012,.05,6),m('#4a4d55'));l.position.set(e*.014,.053,0);g.add(l)});
      const bd=new THREE.Mesh(new THREE.CapsuleGeometry(.033,.045,3,8),m('#e2574c'));bd.position.y=.113;const hd=new THREE.Mesh(new THREE.SphereGeometry(.032,10,8),m('#f1c9a5'));hd.position.y=.198;g.add(bd,hd);
      g.traverse(o=>{o.castShadow=true});g.position.set(person[0],person[1],person[2]);Wd.add(g);window.__pp=g}
    Wd.updateMatrixWorld(true);const P=v.at||(v.tw?[at[0]-v.tw*Math.sin(saz*Math.PI/180),at[1],at[2]-v.tw*Math.cos(saz*Math.PI/180)]:at),t=Wd.localToWorld(new THREE.Vector3(P[0],P[1]+(v.dy||0),P[2]));const az=((v.rel?saz:0)+(v.az??35))*Math.PI/180,el=(v.el??32)*Math.PI/180,d=v.d||3;
    if(window.__ctl)window.__ctl.enabled=false;
    c.position.set(t.x+d*Math.cos(el)*Math.sin(az),t.y+d*Math.sin(el),t.z+d*Math.cos(el)*Math.cos(az));c.near=.02;c.fov=v.fov||40;c.updateProjectionMatrix();c.lookAt(t);c.updateMatrixWorld(true);
    (window.__getFade()||[]).forEach(f=>{try{f()}catch(e){}});
    if(window.__composer){window.__composer.setPixelRatio(1);window.__composer.setSize(W,H);window.__composer.render()}else r.render(window.__scene,c);return r.domElement.toDataURL('image/png')},[v,info.at,info.saz,j.pc?(()=>{const v0=j.views[0],A=((v0.rel?info.saz:0)+(v0.az??35))*Math.PI/180;const [f,l]=j.pc;return [info.at[0]+f*Math.sin(A)+l*Math.cos(A),info.at[1],info.at[2]+f*Math.cos(A)-l*Math.sin(A)]})():j.person?[info.at[0]+(j.person[0]||0),info.at[1]+(j.person[1]||0),info.at[2]+(j.person[2]||0)]:null]);
   fs.writeFileSync(OUT+'/'+j.tag+'_'+vi+'.png',Buffer.from(url.split(',')[1],'base64'));fs.writeFileSync(OUT+'/'+j.tag+'_'+vi+'.json',JSON.stringify(await p.evaluate(()=>{const THREE=window.__THREE,c=window.__cam,S=window.__scene;let L=null;S.traverse(o=>{if(o.isDirectionalLight&&o.castShadow&&!L)L=o});const W=window.__renderer.domElement;const t=new THREE.Vector3();c.getWorldDirection(t);const tg=c.position.clone().add(t.multiplyScalar(2));const d=L?L.position.clone().sub(L.target.position).normalize():null;if(!d)return null;const h=new THREE.Vector3(d.x,0,d.z).normalize().multiplyScalar(.6);const pr=v=>{const q=v.clone().project(c);return [(q.x+1)/2,(1-q.y)/2]};return {a:pr(tg.clone().add(h)),b:pr(tg),el:Math.asin(d.y)*180/Math.PI}})))}
  await p.evaluate(()=>{if(window.__pp){window.__pp.parent.remove(window.__pp);window.__pp=null}});
  console.log(j.tag,info.ter,info.season,'gk='+info.gk,'flk='+info.flk,'gdn='+JSON.stringify(info.gdn),'fld='+info.nfld,'at='+JSON.stringify(info.at),'|',info.mean.slice(0,90),errs.slice(0,2).join(' | '))}
 catch(e){console.log(j.tag,'FAIL',e.message.slice(0,300));await fresh()}}
await Promise.race([b.close(),new Promise(r=>setTimeout(r,5000))]);process.exit(0)})();
