/* In-page part of detect_floating.js: the contact graph of everything in the built town (world-local units: 1 = 10 m).
   window.__detect(opts) -> {stats, findings, near}
   - every visible Mesh / InstancedMesh is cut into connected triangle islands (vertices welded at 1e-4)
   - two islands are attached when their surfaces come within tol (flat decals: tolFlat) or cross
   - a component is grounded when it holds ground / water / a big sheet; the others are findings, with the gap to the nearest other part
   - near: pairs of axis-aligned parts that face each other across a small air gap (their boxes overlap on two axes, apart on the third) */
window.__detect=function(opts){opts=opts||{};
  const {world,THREE,T,lms,anim}=window.__dw;const TOL=opts.tol||.0016,TOLF=opts.tolFlat||.0031,GR=opts.gapR||.25,NEAR=opts.near==null?.02:opts.near;
  const t00=performance.now();world.updateMatrixWorld(true);
  /* what the animations move */
  const all=[];world.traverse(o=>{if(o.isMesh)all.push(o)});const m0=all.map(o=>o.matrixWorld.clone());
  if(anim){anim.forEach(f=>{try{f(41234)}catch(e){}});world.updateMatrixWorld(true)}
  const dyn=new Set(all.filter((o,i)=>!o.matrixWorld.equals(m0[i])));
  if(anim){anim.forEach(f=>{try{f(opts.now||performance.now())}catch(e){}});world.updateMatrixWorld(true)}
  const inv=new THREE.Matrix4().copy(world.matrixWorld).invert();
  let cap=1<<19,TP=new Float32Array(cap*9),nT=0;const grow=n=>{if(nT+n>cap){while(nT+n>cap)cap*=2;const q=new Float32Array(cap*9);q.set(TP.subarray(0,nT*9));TP=q}};
  const ISL=[],MESH=[],skip={};
  const vis=o=>{for(let q=o;q&&q!==world.parent;q=q.parent)if(!q.visible)return false;return true};
  const udOf=o=>{const k=[];for(let q=o;q&&q!==world;q=q.parent){const u=Object.keys(q.userData).filter(x=>x!=='rvT'&&x!=='skT'&&x!=='__sk'&&q.userData[x]!=null&&q.userData[x]!==false);if(u.length||q.name)k.push((q.name?q.name+':':'')+u.join(','))}return k.join('/')};
  const fxOf=m=>m.blending===THREE.AdditiveBlending?'additive':(m.transparent&&m.depthWrite===false)?'nodepth':(m.transparent&&m.opacity<.3)?'faint':m.colorWrite===false?'nocolor':'';
  const colOf=m=>m.vertexColors?'vc':m.color?'#'+m.color.getHexString():m.type;
  const v=new THREE.Vector3();
  /* the triangles of a geometry under matrix M, as a flat array (9 per triangle) and the source triangle of each */
  const trisOf=(g,M)=>{const ps=g.attributes.position;if(!ps)return null;const ix=g.index,n=Math.floor((ix?ix.count:ps.count)/3),P=new Float32Array(ps.count*3);
    for(let i=0;i<ps.count;i++){v.fromBufferAttribute(ps,i).applyMatrix4(M);P[i*3]=v.x;P[i*3+1]=v.y;P[i*3+2]=v.z}
    const out=new Float32Array(n*9),src=new Int32Array(n);let w=0;
    for(let t=0;t<n;t++){const a=ix?ix.getX(t*3):t*3,b=ix?ix.getX(t*3+1):t*3+1,c=ix?ix.getX(t*3+2):t*3+2;
      const ax=P[a*3],ay=P[a*3+1],az=P[a*3+2],ux=P[b*3]-ax,uy=P[b*3+1]-ay,uz=P[b*3+2]-az,wx=P[c*3]-ax,wy=P[c*3+1]-ay,wz=P[c*3+2]-az;
      const nx=uy*wz-uz*wy,ny=uz*wx-ux*wz,nz=ux*wy-uy*wx;if(!(nx*nx+ny*ny+nz*nz>1e-16))continue;/* degenerate */
      out.set([ax,ay,az,P[b*3],P[b*3+1],P[b*3+2],P[c*3],P[c*3+1],P[c*3+2]],w*9);src[w++]=t}
    return {p:out.subarray(0,w*9),src:src.subarray(0,w),n:w}};
  const addIsland=(p,n,mi,extra)=>{grow(n);const t0=nT;TP.set(p,nT*9);nT+=n;let a0=1e9,a1=1e9,a2=1e9,b0=-1e9,b1=-1e9,b2=-1e9;
    for(let i=0;i<n*9;i+=3){const x=p[i],y=p[i+1],z=p[i+2];if(x<a0)a0=x;if(x>b0)b0=x;if(y<a1)a1=y;if(y>b1)b1=y;if(z<a2)a2=z;if(z>b2)b2=z}
    const I=Object.assign({t0,n,mi,bb:[a0,a1,a2,b0,b1,b2]},extra);I.flat=Math.min(b0-a0,b1-a1,b2-a2)<.0012;ISL.push(I);return I};
  /* split into islands by welding */
  const split=(tr,mi,rvT,skT,extra)=>{const n=tr.n,p=tr.p,vid=new Int32Array(n*3),mp=new Map();let nv=0;
    for(let i=0;i<n*3;i++){const k=((Math.round(p[i*3]*1e4)+524288)*1048576+(Math.round(p[i*3+1]*1e4)+524288))*1+0,kz=Math.round(p[i*3+2]*1e4);
      let e=mp.get(k);if(!e){e=new Map();mp.set(k,e)}let id=e.get(kz);if(id==null){id=nv++;e.set(kz,id)}vid[i]=id}
    const par=new Int32Array(nv);for(let i=0;i<nv;i++)par[i]=i;const find=x=>{while(par[x]!==x){par[x]=par[par[x]];x=par[x]}return x};
    for(let t=0;t<n;t++){const a=find(vid[t*3]),b=find(vid[t*3+1]),c=find(vid[t*3+2]);if(b!==a)par[b]=a;const c2=find(c);if(c2!==a)par[c2]=a}
    const by=new Map();for(let t=0;t<n;t++){const r=find(vid[t*3]);let L=by.get(r);if(!L){L=[];by.set(r,L)}L.push(t)}
    by.forEach(L=>{const q=new Float32Array(L.length*9);let gnd=0,sk=-1;L.forEach((t,i)=>{q.set(p.subarray(t*9,t*9+9),i*9);const s=tr.src[t];if(rvT&&rvT[s]===1)gnd=1;if(skT&&sk<0)sk=skT[s]});
      addIsland(q,L.length,mi,Object.assign({gnd,sk},extra))})};
  /* instanced parts that share their instances are one model */
  const IG=new Map();
  all.forEach(o=>{if(!vis(o)){skip.hidden=(skip.hidden||0)+1;return}const m=Array.isArray(o.material)?o.material[0]:o.material,g=o.geometry;if(!g||!g.attributes.position){skip.nogeo=(skip.nogeo||0)+1;return}
    const fx=fxOf(m),info={ud:udOf(o),col:colOf(m),fx,dyn:dyn.has(o)?1:0,sk:o.userData.__sk==null?-1:o.userData.__sk,inst:o.isInstancedMesh?o.count:0,o};const mi=MESH.push(info)-1;
    if(o.isInstancedMesh&&o.count>3){const e=o.instanceMatrix.array,k=o.parent.uuid+'|'+o.count+'|'+Array.from(e.subarray(0,16)).map(x=>x.toFixed(4)).join(',')/* parts differ by their own offset: key on the last instance's place too */;
      const k2=o.parent.uuid+'|'+o.count+'|'+e[12].toFixed(2)+','+e[14].toFixed(2)+','+e[(o.count-1)*16+12].toFixed(2)+','+e[(o.count-1)*16+14].toFixed(2);(IG.get(k2)||IG.set(k2,[]).get(k2)).push({o,mi});return}
    const M=new THREE.Matrix4();
    if(o.isInstancedMesh){const im=new THREE.Matrix4();for(let i=0;i<o.count;i++){o.getMatrixAt(i,im);M.copy(inv).multiply(o.matrixWorld).multiply(im);const tr=trisOf(g,M);if(tr&&tr.n)split(tr,mi,null,null,{ii:i})}return}
    M.copy(inv).multiply(o.matrixWorld);const tr=trisOf(g,M);if(tr&&tr.n)split(tr,mi,o.userData.rvT,o.userData.skT,null)});
  IG.forEach(parts=>{const cnt=parts[0].o.count,im=new THREE.Matrix4(),M=new THREE.Matrix4();
    for(let i=0;i<cnt;i++){/* the first of each model whole, the others by their foot only */
      if(i===0){parts.forEach(({o,mi})=>{o.getMatrixAt(0,im);M.copy(inv).multiply(o.matrixWorld).multiply(im);const tr=trisOf(o.geometry,M);if(tr&&tr.n)split(tr,mi,null,null,{ii:0})});continue}
      let lo=1e9,hi=-1e9;const TR=parts.map(({o,mi})=>{o.getMatrixAt(i,im);M.copy(inv).multiply(o.matrixWorld).multiply(im);const tr=trisOf(o.geometry,M);if(tr)for(let k=1;k<tr.n*9;k+=3){if(tr.p[k]<lo)lo=tr.p[k];if(tr.p[k]>hi)hi=tr.p[k]}return {tr,mi}});
      const lim=lo+Math.max(.004,(hi-lo)*.04),q=[];let pm=-1;TR.forEach(({tr,mi})=>{if(!tr)return;for(let t=0;t<tr.n;t++){const y=Math.min(tr.p[t*9+1],tr.p[t*9+4],tr.p[t*9+7]);if(y<=lim&&q.length<90*9){for(let k=0;k<9;k++)q.push(tr.p[t*9+k]);if(pm<0)pm=mi}}});
      if(q.length)addIsland(new Float32Array(q),q.length/9,pm,{ii:i,proxy:1,gnd:0,sk:-1})}});
  const tCollect=performance.now();
  /* ---- geometry ---- */
  let QX=0,QY=0,QZ=0;/* closest point on a triangle (at offset o) to p */
  const ptTri=(px,py,pz,o)=>{const ax=TP[o],ay=TP[o+1],az=TP[o+2],bx=TP[o+3],by=TP[o+4],bz=TP[o+5],cx=TP[o+6],cy=TP[o+7],cz=TP[o+8];
    const abx=bx-ax,aby=by-ay,abz=bz-az,acx=cx-ax,acy=cy-ay,acz=cz-az,apx=px-ax,apy=py-ay,apz=pz-az;
    const d1=abx*apx+aby*apy+abz*apz,d2=acx*apx+acy*apy+acz*apz;let u,w;
    if(d1<=0&&d2<=0){u=0;w=0}else{const bpx=px-bx,bpy=py-by,bpz=pz-bz,d3=abx*bpx+aby*bpy+abz*bpz,d4=acx*bpx+acy*bpy+acz*bpz;
      if(d3>=0&&d4<=d3){u=1;w=0}else{const vc=d1*d4-d3*d2;if(vc<=0&&d1>=0&&d3<=0){u=d1/(d1-d3);w=0}else{const cpx=px-cx,cpy=py-cy,cpz=pz-cz,d5=abx*cpx+aby*cpy+abz*cpz,d6=acx*cpx+acy*cpy+acz*cpz;
        if(d6>=0&&d5<=d6){u=0;w=1}else{const vb=d5*d2-d1*d6;if(vb<=0&&d2>=0&&d6<=0){u=0;w=d2/(d2-d6)}else{const va=d3*d6-d5*d4;
          if(va<=0&&(d4-d3)>=0&&(d5-d6)>=0){w=(d4-d3)/((d4-d3)+(d5-d6));u=1-w}else{const dn=1/(va+vb+vc);u=vb*dn;w=vc*dn}}}}}}
    QX=ax+abx*u+acx*w;QY=ay+aby*u+acy*w;QZ=az+abz*u+acz*w;const dx=px-QX,dy=py-QY,dz=pz-QZ;return dx*dx+dy*dy+dz*dz};
  let S1X=0,S1Y=0,S1Z=0,S2X=0,S2Y=0,S2Z=0;
  const segSeg=(p1x,p1y,p1z,q1x,q1y,q1z,p2x,p2y,p2z,q2x,q2y,q2z)=>{const d1x=q1x-p1x,d1y=q1y-p1y,d1z=q1z-p1z,d2x=q2x-p2x,d2y=q2y-p2y,d2z=q2z-p2z,rx=p1x-p2x,ry=p1y-p2y,rz=p1z-p2z;
    const a=d1x*d1x+d1y*d1y+d1z*d1z,e=d2x*d2x+d2y*d2y+d2z*d2z,f=d2x*rx+d2y*ry+d2z*rz;let s,t;
    if(a<=1e-18&&e<=1e-18){s=t=0}else if(a<=1e-18){s=0;t=Math.min(1,Math.max(0,f/e))}else{const c=d1x*rx+d1y*ry+d1z*rz;
      if(e<=1e-18){t=0;s=Math.min(1,Math.max(0,-c/a))}else{const b=d1x*d2x+d1y*d2y+d1z*d2z,dn=a*e-b*b;s=dn>1e-18?Math.min(1,Math.max(0,(b*f-c*e)/dn)):0;t=(b*s+f)/e;
        if(t<0){t=0;s=Math.min(1,Math.max(0,-c/a))}else if(t>1){t=1;s=Math.min(1,Math.max(0,(b-c)/a))}}}
    S1X=p1x+d1x*s;S1Y=p1y+d1y*s;S1Z=p1z+d1z*s;S2X=p2x+d2x*t;S2Y=p2y+d2y*t;S2Z=p2z+d2z*t;const dx=S1X-S2X,dy=S1Y-S2Y,dz=S1Z-S2Z;return dx*dx+dy*dy+dz*dz};
  /* does the segment p-q cross the triangle at o */
  const segTri=(px,py,pz,qx,qy,qz,o)=>{const ax=TP[o],ay=TP[o+1],az=TP[o+2],e1x=TP[o+3]-ax,e1y=TP[o+4]-ay,e1z=TP[o+5]-az,e2x=TP[o+6]-ax,e2y=TP[o+7]-ay,e2z=TP[o+8]-az,dx=qx-px,dy=qy-py,dz=qz-pz;
    const hx=dy*e2z-dz*e2y,hy=dz*e2x-dx*e2z,hz=dx*e2y-dy*e2x,a=e1x*hx+e1y*hy+e1z*hz;if(a>-1e-14&&a<1e-14)return false;const f=1/a,sx=px-ax,sy=py-ay,sz=pz-az,u=f*(sx*hx+sy*hy+sz*hz);if(u<0||u>1)return false;
    const qx2=sy*e1z-sz*e1y,qy2=sz*e1x-sx*e1z,qz2=sx*e1y-sy*e1x,w=f*(dx*qx2+dy*qy2+dz*qz2);if(w<0||u+w>1)return false;const t=f*(e2x*qx2+e2y*qy2+e2z*qz2);if(t<0||t>1)return false;QX=px+dx*t;QY=py+dy*t;QZ=pz+dz*t;return true};
  let WA=[0,0,0],WB=[0,0,0];
  const triTri=(a,b,stop2)=>{let best=Infinity;
    for(let i=0;i<9;i+=3){let d=ptTri(TP[a+i],TP[a+i+1],TP[a+i+2],b);if(d<best){best=d;WA=[TP[a+i],TP[a+i+1],TP[a+i+2]];WB=[QX,QY,QZ];if(best<=stop2)return best}
      d=ptTri(TP[b+i],TP[b+i+1],TP[b+i+2],a);if(d<best){best=d;WB=[TP[b+i],TP[b+i+1],TP[b+i+2]];WA=[QX,QY,QZ];if(best<=stop2)return best}}
    for(let i=0;i<9;i+=3){const i2=(i+3)%9;for(let j=0;j<9;j+=3){const j2=(j+3)%9,d=segSeg(TP[a+i],TP[a+i+1],TP[a+i+2],TP[a+i2],TP[a+i2+1],TP[a+i2+2],TP[b+j],TP[b+j+1],TP[b+j+2],TP[b+j2],TP[b+j2+1],TP[b+j2+2]);
      if(d<best){best=d;WA=[S1X,S1Y,S1Z];WB=[S2X,S2Y,S2Z];if(best<=stop2)return best}}}
    for(let i=0;i<9;i+=3){const i2=(i+3)%9;if(segTri(TP[a+i],TP[a+i+1],TP[a+i+2],TP[a+i2],TP[a+i2+1],TP[a+i2+2],b)||segTri(TP[b+i],TP[b+i+1],TP[b+i+2],TP[b+i2],TP[b+i2+1],TP[b+i2+2],a)){WA=[QX,QY,QZ];WB=[QX,QY,QZ];return 0}}
    return best};
  /* per-island triangle grid on xz (big islands) */
  const GC=.2,gkey=(ix,iz)=>(ix+8192)*16384+(iz+8192);
  const gridOf=I=>{if(I.grid)return I.grid;const G=new Map();for(let t=I.t0;t<I.t0+I.n;t++){const o=t*9,x0=Math.floor(Math.min(TP[o],TP[o+3],TP[o+6])/GC),x1=Math.floor(Math.max(TP[o],TP[o+3],TP[o+6])/GC),z0=Math.floor(Math.min(TP[o+2],TP[o+5],TP[o+8])/GC),z1=Math.floor(Math.max(TP[o+2],TP[o+5],TP[o+8])/GC);
      for(let x=x0;x<=x1;x++)for(let z=z0;z<=z1;z++){const k=gkey(x,z);let L=G.get(k);if(!L){L=[];G.set(k,L)}L.push(t)}}return I.grid=G};
  let NB=null;/* the best pair of the last narrow() */
  /* the least distance² between two islands, no further than bound; early: stop at the first pair within bound */
  const narrow=(A,B,bound,early)=>{let Q=A,Tg=B,sw=false;if(A.n>B.n){Q=B;Tg=A;sw=true}let best=Infinity,lim=bound,l2=lim*lim;NB=null;const bb=Tg.bb;
    const useG=Tg.big||Tg.grid||Q.n*Tg.n>20000,G=useG?gridOf(Tg):null;
    for(let t=Q.t0;t<Q.t0+Q.n;t++){const o=t*9,x0=Math.min(TP[o],TP[o+3],TP[o+6])-lim,x1=Math.max(TP[o],TP[o+3],TP[o+6])+lim,y0=Math.min(TP[o+1],TP[o+4],TP[o+7])-lim,y1=Math.max(TP[o+1],TP[o+4],TP[o+7])+lim,z0=Math.min(TP[o+2],TP[o+5],TP[o+8])-lim,z1=Math.max(TP[o+2],TP[o+5],TP[o+8])+lim;
      if(x0>bb[3]||x1<bb[0]||y0>bb[4]||y1<bb[1]||z0>bb[5]||z1<bb[2])continue;
      const test=u=>{const p=u*9;if(Math.min(TP[p+1],TP[p+4],TP[p+7])>y1||Math.max(TP[p+1],TP[p+4],TP[p+7])<y0||Math.min(TP[p],TP[p+3],TP[p+6])>x1||Math.max(TP[p],TP[p+3],TP[p+6])<x0||Math.min(TP[p+2],TP[p+5],TP[p+8])>z1||Math.max(TP[p+2],TP[p+5],TP[p+8])<z0)return false;
        const d=triTri(o,p,early?l2:0);if(d<best){best=d;NB=sw?[WB,WA]:[WA,WB];if(early&&d<=l2)return true;if(!early&&d<l2){l2=d;lim=Math.sqrt(d)}}return false};
      if(G){const gx0=Math.floor(x0/GC),gx1=Math.floor(x1/GC),gz0=Math.floor(z0/GC),gz1=Math.floor(z1/GC);for(let x=gx0;x<=gx1;x++)for(let z=gz0;z<=gz1;z++){const L=G.get(gkey(x,z));if(L)for(let i=0;i<L.length;i++)if(test(L[i]))return best}}
      else for(let u=Tg.t0;u<Tg.t0+Tg.n;u++)if(test(u))return best}
    return best};
  /* ---- contact graph ---- */
  const nI=ISL.length,par=new Int32Array(nI);for(let i=0;i<nI;i++)par[i]=i;const find=x=>{while(par[x]!==x){par[x]=par[par[x]];x=par[x]}return x};
  const ext=I=>Math.max(I.bb[3]-I.bb[0],I.bb[4]-I.bb[1],I.bb[5]-I.bb[2]);
  const big=[],small=[];ISL.forEach((I,i)=>{I.i=i;I.big=ext(I)>=1||I.n>4000;(I.big?big:small).push(I)});
  const tolOf=(A,B)=>(A.flat||B.flat)?TOLF:TOL;
  const bbGap=(a,b)=>Math.max(a[0]-b[3],b[0]-a[3],a[1]-b[4],b[1]-a[4],a[2]-b[5],b[2]-a[5]);
  let nNarrow=0;const link=(A,B)=>{const ra=find(A.i),rb=find(B.i);if(ra===rb)return;const tol=tolOf(A,B);if(bbGap(A.bb,B.bb)>tol)return;nNarrow++;if(narrow(A,B,tol,true)<=tol*tol)par[ra]=rb};
  for(let i=0;i<big.length;i++)for(let j=i+1;j<big.length;j++)link(big[i],big[j]);
  for(const S of small)for(const Bg of big)link(S,Bg);
  const BC=.25,bkey=(x,y,z)=>((x+512)*1024+(y+512))*1024+(z+512),BG=new Map();
  for(const S of small){const b=S.bb,x0=Math.floor((b[0]-TOLF)/BC),x1=Math.floor((b[3]+TOLF)/BC),y0=Math.floor((b[1]-TOLF)/BC),y1=Math.floor((b[4]+TOLF)/BC),z0=Math.floor((b[2]-TOLF)/BC),z1=Math.floor((b[5]+TOLF)/BC);
    for(let x=x0;x<=x1;x++)for(let y=y0;y<=y1;y++)for(let z=z0;z<=z1;z++){const k=bkey(x,y,z);let L=BG.get(k);if(!L){L=[];BG.set(k,L)}L.push(S)}}
  const near=new Map();
  BG.forEach((L,k)=>{const cz=k%1024-512,cy=Math.floor(k/1024)%1024-512,cx=Math.floor(k/1048576)-512;
    for(let i=0;i<L.length;i++){const A=L[i],a=A.bb;for(let j=i+1;j<L.length;j++){const B=L[j],b=B.bb;
      /* each pair once: in the cell that holds the low corner of the two boxes' meeting */
      if(Math.floor((Math.max(a[0],b[0])-TOLF)/BC)!==cx||Math.floor((Math.max(a[1],b[1])-TOLF)/BC)!==cy||Math.floor((Math.max(a[2],b[2])-TOLF)/BC)!==cz)continue;
      link(A,B)}}});
  const tGraph=performance.now();
  /* ---- components ---- */
  const comp=new Map();ISL.forEach(I=>{const r=find(I.i);let c=comp.get(r);if(!c){c={L:[],n:0,bb:[1e9,1e9,1e9,-1e9,-1e9,-1e9],root:0};comp.set(r,c)}c.L.push(I);c.n+=I.n;for(let k=0;k<3;k++){if(I.bb[k]<c.bb[k])c.bb[k]=I.bb[k];if(I.bb[k+3]>c.bb[k+3])c.bb[k+3]=I.bb[k+3]}
    const ex=I.bb[3]-I.bb[0],ez=I.bb[5]-I.bb[2];if((I.gnd&&(ex>=.9||ez>=.9))||(ex>=1.5&&ez>=1.5&&!MESH[I.mi].dyn))c.root=1});
  const N=T.lay.N,C=T.lay.C,cellAt=(x,z)=>{const i=Math.floor(x+N/2),j=Math.floor(z+N/2),c=C[i]&&C[i][j];if(!c)return 'off';const o=c.o||{};const f=[];for(const k in c){const q=c[k];if(k!=='i'&&k!=='j'&&k!=='o'&&(typeof q==='string'||typeof q==='number'||q===true))f.push(k+'='+q)}for(const k in o){const q=o[k];if(typeof q==='string'||typeof q==='number'||q===true)f.push('o.'+k+'='+q)}return f.join(' ')};
  const lmAt=(x,z)=>{let b=null;(lms||[]).forEach(l=>{const d=Math.max(Math.abs(x-l[1]),Math.abs(z-l[3]));if(d<=l[5]*.5+.6&&(!b||d<b[1]))b=[l[0],d]});return b?b[0]:''};
  const r4=x=>Math.round(x*1e4)/1e4;
  const findings=[];let nRoot=0,rootTris=0;
  comp.forEach(c=>{if(c.root){nRoot++;rootTris+=c.n;return}
    const ms=[...new Set(c.L.map(I=>I.mi))].map(i=>MESH[i]);const fxAll=ms.every(m=>m.fx),dynAny=ms.some(m=>m.dyn)?1:0;
    /* the gap to the nearest part outside the component */
    let best=GR,bp=null,bo=null;const cb=c.bb,inC=new Set(c.L);
    const cand=[];for(const Bg of big)if(!inC.has(Bg)&&bbGap(cb,Bg.bb)<best)cand.push(Bg);
    {const x0=Math.floor((cb[0]-GR)/BC),x1=Math.floor((cb[3]+GR)/BC),y0=Math.floor((cb[1]-GR)/BC),y1=Math.floor((cb[4]+GR)/BC),z0=Math.floor((cb[2]-GR)/BC),z1=Math.floor((cb[5]+GR)/BC),seen=new Set();
      if((x1-x0+1)*(y1-y0+1)*(z1-z0+1)<40000)for(let x=x0;x<=x1;x++)for(let y=y0;y<=y1;y++)for(let z=z0;z<=z1;z++){const L=BG.get(bkey(x,y,z));if(L)for(const S of L)if(!seen.has(S)&&!inC.has(S)){seen.add(S);if(bbGap(cb,S.bb)<best)cand.push(S)}}}
    cand.sort((p,q)=>bbGap(cb,p.bb)-bbGap(cb,q.bb));
    for(const O of cand){if(bbGap(cb,O.bb)>=best)break;for(const I of c.L){if(bbGap(I.bb,O.bb)>=best)continue;const d=narrow(I,O,best,false);if(d<best*best){best=Math.sqrt(d);bp=NB;bo=O}}}
    const I0=c.L.reduce((a,b)=>b.n>a.n?b:a),m0=MESH[I0.mi],cols={};c.L.forEach(I=>{const k=MESH[I.mi].col;cols[k]=(cols[k]||0)+I.n});
    const sks=[...new Set(c.L.map(I=>I.sk>=0?I.sk:MESH[I.mi].sk).filter(s=>s>=0))].slice(0,4).map(s=>window.__SK.l[s]);
    const cx=(cb[0]+cb[3])/2,cz=(cb[2]+cb[5])/2;
    findings.push({isl:c.L.length,tris:c.n,bb:cb.map(r4),size:[r4(cb[3]-cb[0]),r4(cb[4]-cb[1]),r4(cb[5]-cb[2])],gap:bp?r4(best):null,gv:bp?[r4(bp[1][0]-bp[0][0]),r4(bp[1][1]-bp[0][1]),r4(bp[1][2]-bp[0][2])]:null,
      to:bo?{col:MESH[bo.mi].col,ud:MESH[bo.mi].ud,sk:(bo.sk>=0?window.__SK.l[bo.sk]:MESH[bo.mi].sk>=0?window.__SK.l[MESH[bo.mi].sk]:''),gnd:bo.gnd||0,fx:MESH[bo.mi].fx}:null,
      cols:Object.entries(cols).sort((a,b)=>b[1]-a[1]).slice(0,4).map(e=>e[0]).join(' '),ud:[...new Set(ms.map(m=>m.ud))].slice(0,3).join(' | '),sk:sks,fx:fxAll?ms[0].fx:'',dyn:dynAny,inst:m0.inst,proxy:c.L.some(I=>I.proxy)?1:0,
      lm:lmAt(cx,cz),cell:cellAt(cx,cz)})});
  /* ---- near misses: two boxes facing each other across a small air gap ---- */
  const nearL=[];
  if(NEAR>0){const seenP=new Set();BG.forEach((L,k)=>{if(L.length>400)return;for(let i=0;i<L.length;i++){const A=L[i],a=A.bb;if(A.n>60||A.proxy)continue;for(let j=i+1;j<L.length;j++){const B=L[j],b=B.bb;if(B.n>60||B.proxy)continue;
      let ax=-1,g=0,ok=true;for(let d=0;d<3;d++){const s=Math.max(a[d]-b[d+3],b[d]-a[d+3]);if(s>0){if(ax>=0){ok=false;break}ax=d;g=s}}
      if(!ok||ax<0||g<=tolOf(A,B)||g>NEAR)continue;
      /* overlap on the other two axes: at least 60% of the smaller part's face */let fr=1;for(let d=0;d<3;d++)if(d!==ax){const ov=Math.min(a[d+3],b[d+3])-Math.max(a[d],b[d]),mn=Math.min(a[d+3]-a[d],b[d+3]-b[d]);fr*=mn>1e-6?ov/mn:1}
      if(fr<.6)continue;const pk=A.i<B.i?A.i*4194304+B.i:B.i*4194304+A.i;if(seenP.has(pk))continue;seenP.add(pk);
      const d=narrow(A,B,g*1.02,false);if(!(d<=g*g*1.04))continue;/* only a plain gap between two faces */
      const sa=A.sk>=0?window.__SK.l[A.sk]:(MESH[A.mi].sk>=0?window.__SK.l[MESH[A.mi].sk]:''),sb=B.sk>=0?window.__SK.l[B.sk]:(MESH[B.mi].sk>=0?window.__SK.l[MESH[B.mi].sk]:'');
      nearL.push({ax:'xyz'[ax],g:r4(g),a:{sk:sa,col:MESH[A.mi].col,bb:a.map(r4)},b:{sk:sb,col:MESH[B.mi].col,bb:b.map(r4)},same:find(A.i)===find(B.i)?1:0,lm:lmAt((a[0]+a[3])/2,(a[2]+a[5])/2),cell:cellAt((a[0]+a[3])/2,(a[2]+a[5])/2)})}}})}
  return {stats:{tris:nT,islands:nI,big:big.length,meshes:MESH.length,skip,comps:comp.size,roots:nRoot,rootTris,narrow:nNarrow,ms:[Math.round(tCollect-t00),Math.round(tGraph-tCollect),Math.round(performance.now()-tGraph)]},findings,near:nearL}};
