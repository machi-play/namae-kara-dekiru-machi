// errors, draw calls, frame time, town unchanged, clearance of the fireworks from buildings/tower
const L=require('./lib2.js');const fs=require('fs');
const CF=JSON.parse(process.argv[2]||'[]'),OUT=process.argv[3]||L.SP+'fw2/check.json';
(async()=>{const b=await L.launch();const res=[];let p=await L.open(b,'F0G0');
for(const c of CF){const t0=Date.now();try{await L.set(p,c);}catch(e){res.push({c,err:e.message});continue}
 const T=await p.evaluate(()=>window.__fw2.T);
 await L.at(p,0,T.r+T.p+.9);
 const r=await p.evaluate(()=>{const {THREE,world,renderer,scene,camera,composer,anim}=window.__R3.dbg();world.updateMatrixWorld(true);
  const isFW=o=>o.isPoints||o.isLine||o.isSprite||(o.material&&o.material.isShaderMaterial);
  // town checksum
  let h=0,nm=0;world.traverse(o=>{if(!o.isMesh||isFW(o))return;const a=o.geometry.attributes.position.array;let s=0;for(let i=0;i<a.length;i+=7)s+=a[i]*((i%13)+1);h+=s;nm++});
  // draw calls / frame time
  renderer.info.autoReset=false;renderer.info.reset();renderer.render(scene,camera);const calls=renderer.info.render.calls,pts=renderer.info.render.points;renderer.info.autoReset=true;
  let fwCalls=0;world.traverse(o=>{if(isFW(o)&&o.visible&&(o.isPoints||o.isLine||o.isSprite||o.isMesh))fwCalls++});
  const fa=anim.slice(-8);let ta=performance.now();for(let i=0;i<60;i++)anim.forEach(f=>f(4192000+i*16));const tAnim=(performance.now()-ta)/60;
  let tr=performance.now();for(let i=0;i<6;i++)composer.render();const tFrame=(performance.now()-tr)/6;
  // height field of everything but the fireworks: max y of each triangle over its xz box (conservative), cells .05
  const N=window.__R3.dbg().N,G=.05,n=Math.ceil((N+2)/G),HF=new Float32Array(n*n).fill(-9),inv=new THREE.Matrix4().copy(world.matrixWorld).invert(),M=new THREE.Matrix4(),v=new THREE.Vector3();
  const ix=x=>Math.max(0,Math.min(n-1,Math.floor((x+N/2+1)/G)));
  world.traverse(o=>{if(!o.isMesh||isFW(o)||!o.visible)return;const g=o.geometry,P=g.attributes.position;if(!P)return;
    const inst=o.isInstancedMesh?o.count:1;for(let q=0;q<inst;q++){M.multiplyMatrices(inv,o.matrixWorld);if(o.isInstancedMesh){const im=new THREE.Matrix4();o.getMatrixAt(q,im);M.multiply(im)}
      const idx=g.index,nt=idx?idx.count/3:P.count/3;const X=[0,0,0],Y=[0,0,0],Z=[0,0,0];
      for(let t=0;t<nt;t++){for(let k=0;k<3;k++){v.fromBufferAttribute(P,idx?idx.getX(t*3+k):t*3+k).applyMatrix4(M);X[k]=v.x;Y[k]=v.y;Z[k]=v.z}
        const y=Math.max(...Y);if(y>40)continue;const a0=ix(Math.min(...X)),a1=ix(Math.max(...X)),b0=ix(Math.min(...Z)),b1=ix(Math.max(...Z));if((a1-a0)*(b1-b0)>4000)continue;
        for(let a=a0;a<=a1;a++)for(let bb=b0;bb<=b1;bb++)if(HF[a*n+bb]<y)HF[a*n+bb]=y}}});
  const hAt=(x,z)=>HF[ix(x)*n+ix(z)];let tallest=-9;for(const y of HF)if(y>tallest)tallest=y;
  // every star and tail sample of every shell over its life
  const F=window.__fw2,out=[];F.sh.forEach((s,b)=>{let mn=1e9,lo=1e9,where=null;const o=[0,0,0];
    if(s.FU&&s.FU.n){const U=s.FU;for(let k=0;k<U.n;k++)for(let a=0;a<=U.LF[k];a+=.08)for(let j=0;j<=U.S;j++){const aj=a-j*U.dt;if(aj<0)break;U.at(k,aj+U.T0[k]*0,o);
        // at() takes the star's own age
        o[1]-=U.SG*(j*U.dt)**2;if(o[1]<U.FL)continue;const cl=o[1]-hAt(o[0],o[2]);if(cl<mn){mn=cl;where=[+o[0].toFixed(2),+o[1].toFixed(2),+o[2].toFixed(2),+hAt(o[0],o[2]).toFixed(2)]}if(o[1]<lo)lo=o[1]}}
    else{/* the flat disc / E2: lowest reach by-1.08R-.55R anywhere within 1.08R of the centre */const r=1.08*s.R;let hm=-9;for(let x=s.c[0]-r;x<=s.c[0]+r;x+=G)for(let z=s.c[2]-r;z<=s.c[2]+r;z+=G)if(Math.hypot(x-s.c[0],z-s.c[2])<=r)hm=Math.max(hm,hAt(x,z));lo=s.c[1]-1.63*s.R;mn=lo-hm;where=['disc',+hm.toFixed(2)]}
    // the rise column above the barge
    let col=-9;for(let x=s.l[0]-.08;x<=s.l[0]+.08;x+=G/2)for(let z=s.l[2]-.08;z<=s.l[2]+.08;z+=G/2)col=Math.max(col,hAt(x,z));
    out.push({b,st:s.st,FL:s.FU&&s.FU.FL!=null?+s.FU.FL.toFixed(2):null,R:+s.R.toFixed(2),cy:+s.c[1].toFixed(2),y0:+s.l[1].toFixed(2),lowest:+lo.toFixed(2),minClear:+mn.toFixed(2),where,riseColMax:+(col-s.l[1]).toFixed(3)})});
  const boats=[];world.traverse(o=>{if(o.isPointLight&&o.color.getHexString()==='ffa850')boats.push(1)});
  return {h:+h.toFixed(3),nm,calls,pts,fwCalls,tAnim:+tAnim.toFixed(2),tFrame:+tFrame.toFixed(1),tallest:+tallest.toFixed(2),out,lanternLights:boats.length,T:F.T}});
 r.c=c;r.errs=p.errs.slice();r.secs=(Date.now()-t0)/1000;res.push(r);console.log(JSON.stringify(r));fs.writeFileSync(OUT,JSON.stringify(res,null,1))}
await b.close()})();
