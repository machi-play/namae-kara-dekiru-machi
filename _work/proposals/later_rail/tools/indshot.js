// node indshot.js html jobs.json outdir : jobs [{tag,n,b,o,flags:{__LRV..}}]. Steps one train period, logs each change of the direction indicators with the
// automatic check (a lit arrow points the way the train runs, in the world and on the screen of a road user facing that post), and shoots each post face-on at three moments
const L=require('./lib.js'),fs=require('fs');
const [HTML,JOBS,OUT]=process.argv.slice(2);const jobs=JSON.parse(fs.readFileSync(JOBS,'utf8'));fs.mkdirSync(OUT,{recursive:true});
(async()=>{const b=await L.launch();let p=null;
 for(const j of jobs){if(p)await p.close();p=await L.open(b,HTML,{width:j.W||900,height:j.H||700});
  await p.evaluate(f=>{Object.assign(window,f);window.__simHold=1},j.flags||{});
  await p.evaluate(([n,bd,o])=>window.__mk(n,bd,o||{}),[j.n,j.b,j.o]);await p.waitForTimeout(1500);
  const res=await p.evaluate(()=>{const THREE=window.__THREE,W=window.__world,A=window.__getAnim();W.updateMatrixWorld(true);
    const ar=[];W.traverse(o=>{if(o.isMesh&&o.userData.ar)ar.push(o)});const tr=[];W.traverse(o=>{if(o.isGroup&&o.children.length&&o.children.every(c=>c.isMesh)&&o.children.some(c=>c.material&&c.material.clippingPlanes&&c.material.clippingPlanes.length))tr.push(o)});
    const ctr=o=>{o.geometry.computeBoundingBox();return o.geometry.boundingBox.getCenter(new THREE.Vector3()).applyMatrix4(o.matrixWorld)};
    /* posts: pairs of arrows (same lx, within 6 cm) */const posts=[];ar.forEach(o=>{const c=ctr(o);let q=posts.find(P=>P.lx===o.userData.lx&&P.a.length<2&&P.c0.distanceTo(c)<.06);if(!q){q={lx:o.userData.lx,a:[],c0:c};posts.push(q)}q.a.push(o)});
    const g=ar[0]&&(()=>{let o=ar[0];while(o.parent&&o.parent!==W)o=o.parent;return o})();
    /* each post faces away from the track (its z in the station's frame against the middle of the pair at that crossing) */
    posts.forEach(P=>{P.c=ctr(P.a[0]).add(ctr(P.a[1])).multiplyScalar(.5);P.lz=g.worldToLocal(P.c.clone()).z});
    posts.forEach(P=>{const pr=posts.filter(Q=>Q.lx===P.lx),zm=pr.reduce((a,Q)=>a+Q.lz,0)/pr.length;P.f=Math.sign(P.lz-zm);P.n=new THREE.Vector3(0,0,P.f).transformDirection(g.matrixWorld)});
    const X=window.__R3.trainX;const ch=[];let prev='';const bad=[];
    for(let t=200000;t<220000;t+=16){A.forEach(f=>{try{f(t)}catch(e){}});
      const st=ar.map(o=>o.material.emissiveIntensity>0?1:0).join('');if(st!==prev){prev=st;
        const x0=X(t);let x1=x0;for(let k=1;k<=120&&Math.abs(x1-x0)<1e-4;k++)x1=X(t+k*50);/* the way the train runs next (it may be standing out of sight) */const dv=new THREE.Vector3(Math.sign(x1-x0),0,0).transformDirection(g.matrixWorld);
        const lit=[];posts.forEach((P,pi)=>P.a.forEach(o=>{if(o.material.emissiveIntensity>0){const d=ctr(o).sub(P.c);const okW=d.dot(dv)>0;
          /* road user's camera facing the post: screen right = up x (toward the post) */const cam=new THREE.PerspectiveCamera(45,1,.01,50);cam.position.copy(P.c).addScaledVector(P.n,.6);cam.lookAt(P.c);cam.updateMatrixWorld(true);
          const s=v=>v.clone().project(cam).x,okS=Math.sign(s(ctr(o))-s(P.c))===Math.sign(s(P.c.clone().add(dv))-s(P.c));lit.push([pi,okW,okS]);if(!okW||!okS)bad.push([t,pi])}}));
        ch.push({t,x:+x0.toFixed(2),v:Math.sign(x1-x0),st,lit})}}
    window.__IND={posts,g};return {nposts:posts.length,ch,bad:bad.length}});
  console.log(j.tag,JSON.stringify(res).slice(0,3000));
  /* shots: each post face-on (road user's view, 0.5 back) and a wide view, at moments with the - arrow, the + arrow and none lit */
  const times=[];{const c=res.ch;const f=v=>c.find(q=>q.v===v&&q.lit.length);const a=f(-1),bb=f(1),idle=c.find(q=>!q.lit.length);[[a,'m'],[bb,'p'],[idle,'idle']].forEach(([q,k])=>{if(q)times.push([q.t+600*(k==='idle'?0:1),k])})}
  /* and two moments with the train in sight, its front about .5 short of the road, running each way */
  for(const v of [-1,1]){const T=await p.evaluate(v=>{const X=window.__R3.trainX,P=window.__IND.posts[0],h=window.__tHL;for(let t=200000;t<220000;t+=16){const x=X(t),d=(x-P.lx)*-v;if((X(t+100)-x)*v>0&&d>h+.25&&d<h+.75)return t}return null},v);if(T)times.push([T,v<0?'mnear':'pnear'])}
  for(const [T,k] of times){await p.evaluate(T=>{const A=window.__getAnim();for(let t=T-3000;t<=T;t+=16)A.forEach(f=>{try{f(t)}catch(e){}})},T);
    const n=await p.evaluate(()=>window.__IND.posts.length);
    for(let pi=0;pi<n;pi++)for(const [vk,d,fov] of k.endsWith('near')?[['near',.8,55]]:[['face',.32,40],['wide',1.6,50]]){const url=await p.evaluate(([pi,d,fov])=>{const THREE=window.__THREE,r=window.__renderer,c=window.__cam,P=window.__IND.posts[pi],Wd=900,H=700;
      if(window.__ctl)window.__ctl.enabled=false;r.setPixelRatio(2);r.setSize(Wd,H,false);c.aspect=Wd/H;c.fov=fov;c.near=.01;const g=window.__IND.g,tw=new THREE.Vector3();let tr=null;g.traverse(o=>{if(o.isGroup&&o.children.length&&o.children.every(c=>c.isMesh)&&o.children.some(c=>c.material&&c.material.clippingPlanes&&c.material.clippingPlanes.length))tr=o});
      if(fov===55&&tr){tr.getWorldPosition(tw);const tx=new THREE.Vector3(1,0,0).transformDirection(g.matrixWorld),side=Math.sign(tw.clone().sub(P.c).dot(tx));/* the eye on the road in front of the post, a little to the side away from the train, so the train shows behind the post */
        c.position.copy(P.c).addScaledVector(P.n,d).addScaledVector(tx,-side*.45).add(new THREE.Vector3(0,.1,0));c.updateProjectionMatrix();c.lookAt(P.c.clone().lerp(tw,.3))}
      else{c.position.copy(P.c).addScaledVector(P.n,d).add(new THREE.Vector3(0,d*.18,0));c.updateProjectionMatrix();c.lookAt(P.c.clone().add(new THREE.Vector3(0,d>1?-.1:0,0)))}c.updateMatrixWorld(true);
      (window.__getFade()||[]).forEach(f=>{try{f()}catch(e){}});if(window.__composer){window.__composer.setPixelRatio(2);window.__composer.setSize(Wd,H);window.__composer.render()}else r.render(window.__scene,c);return r.domElement.toDataURL('image/png')},[pi,d,fov]);
      fs.writeFileSync(`${OUT}/${j.tag}_${k}_post${pi}_${vk}.png`,Buffer.from(url.split(',')[1],'base64'))}}
  console.log(j.tag,'errs',p.errs.length,p.errs.slice(0,2).join('|'))}
 await b.close()})();
