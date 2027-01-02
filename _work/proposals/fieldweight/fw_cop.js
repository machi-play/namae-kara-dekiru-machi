// node fw_cop.js : coplanar-overlap scan of the thick field for each card and flower town.
// Every shown blossom (head, centre, stem) is placed as the vertex shader places it, at the near state (vT=0) and the far state (vT=1);
// its triangles are checked against those of every other blossom and against the ground / anything else in the field's box:
// same-facing or opposite-facing within .5 deg, plane distance below the depth resolution at the normal camera, overlap area > 0.
const {chromium}=require('playwright');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:900,height:640}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push('console:'+m.text())});
await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>r.fulfill({path:T3+r.request().url().split('three@0.160.0/')[1],contentType:'application/javascript'}));
for(const k of ['natsu','aki'])for(const v of (process.env.VS||'0,1,2,3').split(',')){
 await p.goto('about:blank');await p.goto(`file:///home/user/proposals/fieldweight/index.html#v${v}${k==='natsu'?'':'-'+k}`);
 await p.waitForFunction(()=>window.__R3&&window.__R3.ready&&document.getElementById('mk').hidden&&window.__fwBuildMs,null,{timeout:180000});await p.evaluate(()=>window.__fwShow());await p.waitForTimeout(1500);
 const r=await p.evaluate(()=>{const {THREE,world,camera}=window.__R3.dbg(),V=THREE.Vector3,REG=window.__fwRegs(),U=window.__fwU,out={};world.updateMatrixWorld(true);
  const sc=world.getWorldScale(new V()).x;
  /* depth resolution at the normal camera for the farthest blossom (24-bit depth), in town units */
  const box=new THREE.Box3();REG.forEach(r=>box.union(r.box.clone().applyMatrix4(r.ims[0].matrixWorld)));
  let Dm=0;for(let i=0;i<8;i++){const c=new V((i&1)?box.max.x:box.min.x,(i&2)?box.max.y:box.min.y,(i&4)?box.max.z:box.min.z);Dm=Math.max(Dm,c.distanceTo(camera.position))}
  const n=camera.near,f=camera.far,eps=Dm*Dm*(f-n)/(f*n*2**24)/sc;out.depthRes=+eps.toExponential(2);
  const lbox=box.clone();lbox.applyMatrix4(world.matrixWorld.clone().invert());
  const T=[];const tri=(A,B,C,src,fl)=>{const nn=new V().subVectors(B,A).cross(new V().subVectors(C,A)),ar=nn.length()/2;if(ar<1e-10)return;nn.normalize();T.push({a:A,b:B,c:C,n:nn,d:nn.dot(A),src,fl})};
  const mx=(a,b,t)=>a+(b-a)*t,ss=(a,b,x)=>{const t=Math.min(1,Math.max(0,(x-a)/(b-a)));return t*t*(3-2*t)};
  const states=[0,1];const res={};
  for(const vT of states){T.length=0;let shown=0;
    REG.forEach((r,ri)=>((vT===1&&r.lod)?r.lod:r.ims).forEach((im,pi)=>{const g=im.geometry,P=g.attributes.position,I=g.index,aF=g.attributes.aF,stem=g.type==='CylinderGeometry',Mi=new THREE.Matrix4(),M3=new THREE.Matrix3(),W=r.ims[pi].matrix;
      const cnt=aF?aF.count:0;
      for(let i=0;i<cnt;i++){const h=aF.getX(i),hs=aF.getY(i),fv=Math.min(1,Math.max(0,((U.a.value>.5?1.03:mx(U.n.value,U.f.value,vT))-hs)/.04+.5)),L=mx(.45,.3,vT)*fv;if(fv<=0)continue;shown++;
        im.getMatrixAt(i,Mi);const pts=[];for(let q=0;q<P.count;q++){const p=new V().fromBufferAttribute(P,q);
          if(stem){p.x*=.45*fv;p.z*=.45*fv;p.y=L*(p.y+1)-1;p.applyMatrix4(Mi)}else{p.multiplyScalar(1.4*fv);p.applyMatrix4(Mi);p.y+=(L-1)*h}
          pts.push(p.applyMatrix4(W))}
        const tc=I?I.count/3:P.count/3;for(let t=0;t<tc;t++){const i0=I?I.getX(3*t):3*t,i1=I?I.getX(3*t+1):3*t+1,i2=I?I.getX(3*t+2):3*t+2;tri(pts[i0],pts[i1],pts[i2],ri+':'+pi+':'+i,true)}}}));
    out.shown=shown;
    /* everything else in the field's box: the ground plates, kerbs, other plants */
    world.traverse(m=>{if(!m.isMesh||m.isInstancedMesh||!m.geometry?.attributes?.position)return;const g=m.geometry;g.computeBoundingBox();if(!g.boundingBox.clone().applyMatrix4(m.matrix).intersectsBox(lbox))return;
      const P=g.attributes.position,I=g.index,tc=I?I.count/3:P.count/3,A=new V(),B=new V(),C=new V();
      for(let t=0;t<tc;t++){const i0=I?I.getX(3*t):3*t,i1=I?I.getX(3*t+1):3*t+1,i2=I?I.getX(3*t+2):3*t+2;A.fromBufferAttribute(P,i0).applyMatrix4(m.matrix);B.fromBufferAttribute(P,i1).applyMatrix4(m.matrix);C.fromBufferAttribute(P,i2).applyMatrix4(m.matrix);
        if(Math.max(A.x,B.x,C.x)<lbox.min.x||Math.min(A.x,B.x,C.x)>lbox.max.x||Math.max(A.z,B.z,C.z)<lbox.min.z||Math.min(A.z,B.z,C.z)>lbox.max.z)continue;tri(A.clone(),B.clone(),C.clone(),'m'+m.id,false)}});
    /* scan */
    const K=40,bk=new Map(),kOf=nn=>[Math.floor(nn.x*K),Math.floor(nn.y*K),Math.floor(nn.z*K)];T.forEach((t,i)=>{const k=kOf(t.n).join();if(!bk.has(k))bk.set(k,[]);bk.get(k).push(i)});bk.forEach(L=>L.sort((x,y)=>T[x].d-T[y].d));
    const cosT=Math.cos(.5*Math.PI/180),clip=(P,a,b)=>{const o=[],cr=p=>(b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0]);for(let i=0;i<P.length;i++){const p=P[i],q=P[(i+1)%P.length],cp=cr(p),cq=cr(q);if(cp>=0)o.push(p);if((cp>=0)!==(cq>=0)){const t=cp/(cp-cq);o.push([p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t])}}return o},
      area2=P=>{let s=0;for(let i=0;i<P.length;i++){const p=P[i],q=P[(i+1)%P.length];s+=p[0]*q[1]-q[0]*p[1]}return s/2},
      ovl=(A,B)=>{const nn=A.n,u=new V(1,0,0);if(Math.abs(nn.x)>.9)u.set(0,1,0);const e1=new V().crossVectors(nn,u).normalize(),e2=new V().crossVectors(nn,e1),pr=t=>[[t.a.dot(e1),t.a.dot(e2)],[t.b.dot(e1),t.b.dot(e2)],[t.c.dot(e1),t.c.dot(e2)]];
        let P=pr(A),Q=pr(B);if(area2(P)<0)P.reverse();if(area2(Q)<0)Q.reverse();let O=P;for(let i=0;i<3&&O.length;i++)O=clip(O,Q[i],Q[(i+1)%3]);return O.length>=3?Math.abs(area2(O)):0};
    let zf=0,zfFF=0,zfFG=0,minSep=1,ex=[];
    T.forEach((A,i)=>{if(!A.fl)return;const k=kOf(A.n);for(const sg of [1,-1]){const kk=sg>0?k:kOf(A.n.clone().negate()),dA=sg*A.d;
      for(let a=-1;a<=1;a++)for(let b2=-1;b2<=1;b2++)for(let c=-1;c<=1;c++){const L=bk.get([kk[0]+a,kk[1]+b2,kk[2]+c].join());if(!L)continue;let lo=0,hi=L.length;while(lo<hi){const m=(lo+hi)>>1;if(T[L[m]].d<dA-.01)lo=m+1;else hi=m}
        for(let x=lo;x<L.length&&T[L[x]].d<=dA+.01;x++){const j=L[x];if(j===i)continue;const B=T[j];if(B.src===A.src)continue;if(B.fl&&j<i&&sg>0)continue;if(sg*A.n.dot(B.n)<cosT)continue;const dd=Math.abs(dA-B.d);if(dd>=.01)continue;
          const ar=ovl(A,B);if(ar<=1e-9)continue;if(dd<eps){zf++;B.fl?zfFF++:zfFG++;if(ex.length<4)ex.push([A.src,B.src,+dd.toExponential(1),+ar.toExponential(1)])}else if(dd<minSep)minSep=dd}}}});
    res['vT'+vT]={shown,tris:T.length,zf,blossomVsBlossom:zfFF,blossomVsOther:zfFG,minSepAbove:minSep<1?+minSep.toExponential(2):null,ex}}
  out.res=res;return out});
 console.log(k,v,JSON.stringify(r))}
console.log('errs',errs.length,JSON.stringify(errs.slice(0,5)));await b.close()})();
