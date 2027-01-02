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
  /* ================= flicker: faces lying in one plane, over each other ================= */
  const SKS=I=>I.sk>=0?window.__SK.l[I.sk]:(MESH[I.mi].sk>=0?window.__SK.l[MESH[I.mi].sk]:'');
  const rayHits=(I,px,py,pz)=>{/* crossings of a ray from p (a fixed skew direction) with the island's triangles */const dx=.5377,dy=.7071,dz=.4591;let c=0;
    for(let t=I.t0;t<I.t0+I.n;t++){const o=t*9,ax=TP[o],ay=TP[o+1],az=TP[o+2],e1x=TP[o+3]-ax,e1y=TP[o+4]-ay,e1z=TP[o+5]-az,e2x=TP[o+6]-ax,e2y=TP[o+7]-ay,e2z=TP[o+8]-az;
      const hx=dy*e2z-dz*e2y,hy=dz*e2x-dx*e2z,hz=dx*e2y-dy*e2x,a=e1x*hx+e1y*hy+e1z*hz;if(a>-1e-16&&a<1e-16)continue;const f=1/a,sx=px-ax,sy=py-ay,sz=pz-az,u=f*(sx*hx+sy*hy+sz*hz);if(u<0||u>1)continue;
      const qx=sy*e1z-sz*e1y,qy=sz*e1x-sx*e1z,qz=sx*e1y-sy*e1x,w=f*(dx*qx+dy*qy+dz*qz);if(w<0||u+w>1)continue;if(f*(e2x*qx+e2y*qy+e2z*qz)>1e-7)c++}return c};
  /* is p inside a closed part (other than those in ex) */
  const insideAny=(px,py,pz,ex)=>{const chk=I=>{if(ex.includes(I)||I.proxy||I.n>6000||MESH[I.mi].fx)return false;const b=I.bb;if(px<b[0]||px>b[3]||py<b[1]||py>b[4]||pz<b[2]||pz>b[5])return false;return rayHits(I,px,py,pz)%2===1};
    for(const Bg of big)if(chk(Bg))return true;const L=BG.get(bkey(Math.floor(px/BC),Math.floor(py/BC),Math.floor(pz/BC)));if(L)for(const S of L)if(chk(S))return true;return false};
  const zf=[],zSameM=new Map();let zSame=0,zHidden=0;const tZ0=performance.now();
  if(opts.zf!==false){const PD=opts.zfD||.0003,QD=.0008,AMIN=opts.zfA||3e-6,BK=new Map(),triN=new Float32Array(nT*4);
    for(const I of ISL){if(I.proxy||MESH[I.mi].fx)continue;const mo=MESH[I.mi].o,mm=Array.isArray(mo.material)?mo.material[0]:mo.material;if(mm.depthTest===false)continue;
      for(let t=I.t0;t<I.t0+I.n;t++){const o=t*9,ux=TP[o+3]-TP[o],uy=TP[o+4]-TP[o+1],uz=TP[o+5]-TP[o+2],wx=TP[o+6]-TP[o],wy=TP[o+7]-TP[o+1],wz=TP[o+8]-TP[o+2];let nx=uy*wz-uz*wy,ny=uz*wx-ux*wz,nz=ux*wy-uy*wx;const l=Math.hypot(nx,ny,nz);if(l<1e-9)continue;nx/=l;ny/=l;nz/=l;
        triN[t*4]=nx;triN[t*4+1]=ny;triN[t*4+2]=nz;triN[t*4+3]=nx*TP[o]+ny*TP[o+1]+nz*TP[o+2];
        /* the plane without its facing */let s=1;if(Math.abs(nx)>1e-3?nx<0:Math.abs(ny)>1e-3?ny<0:nz<0)s=-1;const d=triN[t*4+3]*s,nk=((Math.round(nx*s*200)+200)*401+(Math.round(ny*s*200)+200))*401+(Math.round(nz*s*200)+200);
        for(let g=0;g<2;g++){const k=(nk*2+g)*262144+(Math.floor(d/QD+g*.5)+131072);let L=BK.get(k);if(!L){L=[];BK.set(k,L)}L.push(t,I.i)}}}
    /* the area two triangles share, in the plane's 2D (axes u,v) */
    const clipArea=(A,B)=>{let P=A;for(let e=0;e<3&&P.length;e++){const x0=B[e*2],y0=B[e*2+1],x1=B[(e*2+2)%6],y1=B[(e*2+3)%6],Q=[];for(let i=0;i<P.length;i+=2){const ax=P[i],ay=P[i+1],bx=P[(i+2)%P.length],by=P[(i+3)%P.length],sa=(x1-x0)*(ay-y0)-(y1-y0)*(ax-x0),sb=(x1-x0)*(by-y0)-(y1-y0)*(bx-x0);
        if(sa>=0)Q.push(ax,ay);if((sa>=0)!==(sb>=0)){const r=sa/(sa-sb);Q.push(ax+(bx-ax)*r,ay+(by-ay)*r)}}P=Q}
      let a=0,cx=0,cy=0;for(let i=0;i<P.length;i+=2){const j=(i+2)%P.length;a+=P[i]*P[j+1]-P[j]*P[i+1];cx+=P[i];cy+=P[i+1]}return [Math.abs(a)/2,P.length?cx/(P.length/2):0,P.length?cy/(P.length/2):0]};
    const pairs=new Map();
    BK.forEach(L=>{if(L.length<4)return;let one=true;for(let i=3;i<L.length;i+=2)if(L[i]!==L[1]){one=false;break}if(one)return;
      const t0=L[0],nx=triN[t0*4],ny=triN[t0*4+1],nz=triN[t0*4+2],ax=Math.abs(nx),ay=Math.abs(ny),az=Math.abs(nz),dm=ax>=ay&&ax>=az?0:ay>=az?1:2,U=(dm+1)%3,V=(dm+2)%3;
      const n=L.length/2,bbs=new Float32Array(n*4),T2=[];for(let i=0;i<n;i++){const o=L[i*2]*9,q=[TP[o+U],TP[o+V],TP[o+3+U],TP[o+3+V],TP[o+6+U],TP[o+6+V]];if((q[2]-q[0])*(q[5]-q[1])-(q[3]-q[1])*(q[4]-q[0])<0){const a=q[2],b=q[3];q[2]=q[4];q[3]=q[5];q[4]=a;q[5]=b}T2.push(q);
        bbs[i*4]=Math.min(q[0],q[2],q[4]);bbs[i*4+1]=Math.min(q[1],q[3],q[5]);bbs[i*4+2]=Math.max(q[0],q[2],q[4]);bbs[i*4+3]=Math.max(q[1],q[3],q[5])}
      const test=(i,j)=>{const ia=L[i*2+1],ib=L[j*2+1];if(ia===ib)return;if(bbs[i*4]>=bbs[j*4+2]||bbs[j*4]>=bbs[i*4+2]||bbs[i*4+1]>=bbs[j*4+3]||bbs[j*4+1]>=bbs[i*4+3])return;
        const ta=L[i*2],tb=L[j*2],dot=triN[ta*4]*triN[tb*4]+triN[ta*4+1]*triN[tb*4+1]+triN[ta*4+2]*triN[tb*4+2];if(Math.abs(dot)<.99996)return;const dd=Math.abs(triN[ta*4+3]-triN[tb*4+3]*(dot<0?-1:1));if(dd>PD)return;
        const [ar,cu,cv]=clipArea(T2[i],T2[j]);if(ar<1e-9)return;const lo=Math.min(ia,ib),hi=Math.max(ia,ib),pk=(lo*4194304+hi)+(dot<0?.5:0);let e=pairs.get(pk);
        if(!e){e={a:ISL[L[i*2+1]],b:ISL[L[j*2+1]],same:dot>0?1:0,area:0,best:0,dd,ta,tb,L,U,V};pairs.set(pk,e)}if(!e.seen)e.seen=new Set();const sk=ta<tb?ta*8388608+tb:tb*8388608+ta;if(e.seen.has(sk))return;e.seen.add(sk);
        e.area+=ar;if(ar>e.best){e.best=ar;const c=[0,0,0];c[U]=cu;c[V]=cv;const o=ta*9;/* onto the plane */const nd=triN[ta*4+dm];c[dm]=(triN[ta*4+3]-triN[ta*4+U]*cu-triN[ta*4+V]*cv)/nd;e.c=c;e.cu=cu;e.cv=cv;e.ta=ta;e.tb=tb;e.dd=dd}};
      if(n<=48){for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)test(i,j)}
      else{const G=new Map(),CS=.12;for(let i=0;i<n;i++){const x0=Math.floor(bbs[i*4]/CS),x1=Math.floor(bbs[i*4+2]/CS),y0=Math.floor(bbs[i*4+1]/CS),y1=Math.floor(bbs[i*4+3]/CS);if((x1-x0+1)*(y1-y0+1)>2500){/* a very large face: against all */for(let j=0;j<n;j++)if(j!==i)test(Math.min(i,j),Math.max(i,j));continue}
          for(let x=x0;x<=x1;x++)for(let y=y0;y<=y1;y++){const k=(x+4096)*8192+(y+4096);let q=G.get(k);if(!q){q=[];G.set(k,q)}for(const j of q)test(j,i);q.push(i)}}}});
    pairs.forEach(e=>{if(e.area<AMIN)return;const A=e.a,B=e.b,mA=MESH[A.mi],mB=MESH[B.mi],oa=mA.o,ob=mB.o,ma=Array.isArray(oa.material)?oa.material[0]:oa.material,mb=Array.isArray(ob.material)?ob.material[0]:ob.material;
      const dsA=ma.side===THREE.DoubleSide,dsB=mb.side===THREE.DoubleSide;if(!e.same&&!dsA&&!dsB)return;/* back to back: neither shows through the other */
      if(ma===mb||(mA.col===mB.col&&mA.col!=='vc'&&!ma.map&&!mb.map&&!ma.emissiveIntensity===!mb.emissiveIntensity)){zSame++;/* same look: nothing to see, but counted by maker so that a change can be traced */const f=s=>String(s||'').split('<').slice(0,3).join('<'),k=[f(SKS(A)),f(SKS(B))].sort().join(' | ')+' '+mA.col;zSameM.set(k,(zSameM.get(k)||0)+1);return}
      /* can the shared patch be seen: a point just off it, on the side the faces look to */
      const ta=e.ta,nx=triN[ta*4],ny=triN[ta*4+1],nz=triN[ta*4+2],c=e.c;
      /* a third face lying on the patch, looking the other way (the ground over a footing's underside, a wall against a back) covers it from that side */
      const cover=sg=>{const L=e.L,U=e.U,V=e.V;for(let i=0;i<L.length;i+=2){const t=L[i];if(L[i+1]===A.i||L[i+1]===B.i)continue;if((triN[t*4]*nx+triN[t*4+1]*ny+triN[t*4+2]*nz)*sg>-.9999)continue;const o=t*9,x0=TP[o+U],y0=TP[o+V],x1=TP[o+3+U],y1=TP[o+3+V],x2=TP[o+6+U],y2=TP[o+6+V],d1=(e.cu-x1)*(y0-y1)-(x0-x1)*(e.cv-y1),d2=(e.cu-x2)*(y1-y2)-(x1-x2)*(e.cv-y2),d3=(e.cu-x0)*(y2-y0)-(x2-x0)*(e.cv-y0);if(!((d1<0||d2<0||d3<0)&&(d1>0||d2>0||d3>0)))return true}return false};
      const seen=sg=>!insideAny(c[0]+nx*sg*.0006,c[1]+ny*sg*.0006,c[2]+nz*sg*.0006,[])&&!cover(sg);
      let exp=seen(1);if(!exp&&(dsA||dsB)&&e.same)exp=seen(-1);if(!e.same){const own=ta>=A.t0&&ta<A.t0+A.n,dsX=own?dsA:dsB,dsY=own?dsB:dsA;exp=(dsY&&seen(1))||(dsX&&seen(-1))}/* back to back: each is seen only from its own back */
      if(!exp){zHidden++;return}
      const pu=m=>m.polygonOffset?(m.polygonOffsetUnits||0)+(m.polygonOffsetFactor||0)*1:0;
      zf.push({area:+e.area.toExponential(2),dd:r4(e.dd),same:e.same,n:[r4(nx),r4(ny),r4(nz)],at:c.map(r4),du:+Math.abs(pu(ma)-pu(mb)).toFixed(3),ro:(oa.renderOrder||0)-(ob.renderOrder||0),tr:(ma.transparent?1:0)+(mb.transparent?1:0),
        a:{col:mA.col,sk:SKS(A),ud:mA.ud,dyn:mA.dyn,n:A.n},b:{col:mB.col,sk:SKS(B),ud:mB.ud,dyn:mB.dyn,n:B.n},lm:lmAt(c[0],c[2]),cell:cellAt(c[0],c[2])})})}
  const tZ1=performance.now();
  /* ================= piercing ================= */
  /* box-like parts as oriented boxes: centre, three axes, half sizes */
  const boxOf=I=>{if(I.box!==undefined)return I.box;I.box=null;if(I.n!==12||I.proxy)return null;const o=I.t0*9;/* the three edge directions from the triangles' right angles */const ax=[];
    for(let t=I.t0;t<I.t0+I.n&&ax.length<3;t++){const p=t*9;for(let e=0;e<3;e++){const i=p+e*3,j=p+((e+1)%3)*3,k=p+((e+2)%3)*3,ux=TP[j]-TP[i],uy=TP[j+1]-TP[i+1],uz=TP[j+2]-TP[i+2],wx=TP[k]-TP[i],wy=TP[k+1]-TP[i+1],wz=TP[k+2]-TP[i+2];
      if(Math.abs(ux*wx+uy*wy+uz*wz)<1e-7*Math.hypot(ux,uy,uz)*Math.hypot(wx,wy,wz)+1e-12){for(const d of [[ux,uy,uz],[wx,wy,wz]]){const l=Math.hypot(d[0],d[1],d[2]);if(l<1e-7)continue;const u=[d[0]/l,d[1]/l,d[2]/l];if(!ax.some(a=>Math.abs(a[0]*u[0]+a[1]*u[1]+a[2]*u[2])>.999))ax.push(u)}}}}
    if(ax.length!==3)return null;if(Math.abs(ax[0][0]*ax[1][0]+ax[0][1]*ax[1][1]+ax[0][2]*ax[1][2])>.01||Math.abs(ax[0][0]*ax[2][0]+ax[0][1]*ax[2][1]+ax[0][2]*ax[2][2])>.01||Math.abs(ax[1][0]*ax[2][0]+ax[1][1]*ax[2][1]+ax[1][2]*ax[2][2])>.01)return null;
    const lo=[1e9,1e9,1e9],hi=[-1e9,-1e9,-1e9];for(let i=o;i<o+I.n*9;i+=3)for(let a=0;a<3;a++){const q=TP[i]*ax[a][0]+TP[i+1]*ax[a][1]+TP[i+2]*ax[a][2];if(q<lo[a])lo[a]=q;if(q>hi[a])hi[a]=q}
    return I.box={ax,lo,hi,h:[(hi[0]-lo[0])/2,(hi[1]-lo[1])/2,(hi[2]-lo[2])/2]}};
  const depthIn=(bx,x,y,z)=>{let m=1e9;for(let a=0;a<3;a++){const q=x*bx.ax[a][0]+y*bx.ax[a][1]+z*bx.ax[a][2],d=Math.min(q-bx.lo[a],bx.hi[a]-q);if(d<=0)return 0;if(d<m)m=d}return m};
  /* what stands as a thing of its own: people, benches, vehicles, whatever an animation moves (its topmost moved node), and each instance of a model */
  const pierce=[],sink=[],bench=[];const tP0=performance.now();
  if(opts.pierce!==false){const nodes=[];world.traverse(o=>nodes.push(o));const lm0=nodes.map(o=>o.matrix.clone());let moved=new Set();
    const TS=opts.samples==null?10:opts.samples,base=opts.now||performance.now();
    if(anim){anim.forEach(f=>{try{f(41234)}catch(e){}});world.updateMatrixWorld(true);nodes.forEach((o,i)=>{if(!o.matrix.equals(lm0[i]))moved.add(o)});anim.forEach(f=>{try{f(base)}catch(e){}});world.updateMatrixWorld(true)}
    const rootOf=o=>{let r=null;for(let q=o;q&&q!==world;q=q.parent){if(moved.has(q)||q.userData.person||q.userData.bench||q.userData.car||q.userData.rvCar)r=q}return r};
    const OB=new Map();ISL.forEach(I=>{if(I.proxy||MESH[I.mi].fx||MESH[I.mi].inst>3)return;const r=rootOf(MESH[I.mi].o);if(!r)return;let e=OB.get(r);if(!e){e={r,L:[],dyn:0};OB.set(r,e)}e.L.push(I);I.obj=r});
    OB.forEach(e=>{for(let q=e.r;q&&q!==world;q=q.parent)if(moved.has(q))e.dyn=1});
    const boxes=[];ISL.forEach(I=>{if(I.obj||MESH[I.mi].fx||I.gnd||MESH[I.mi].dyn)return;const bx=boxOf(I);if(!bx||Math.min(bx.h[0],bx.h[1],bx.h[2])<.002)return;boxes.push(I)});
    const XG=new Map(),XC=.25,xk=(x,z)=>(x+512)*1024+(z+512);boxes.forEach(I=>{const b=I.bb;if((b[3]-b[0])*(b[5]-b[2])>40)return;for(let x=Math.floor(b[0]/XC);x<=Math.floor(b[3]/XC);x++)for(let z=Math.floor(b[2]/XC);z<=Math.floor(b[5]/XC);z++){const k=xk(x,z);let L=XG.get(k);if(!L){L=[];XG.set(k,L)}L.push(I)}});
    /* the ground under a point: the highest big sheet's surface not above y+.15 */
    const groundY=(x,y,z)=>{let best=-1e9,who=null;for(const Bg of big){if(MESH[Bg.mi].fx||MESH[Bg.mi].dyn)continue;const b=Bg.bb;if(x<b[0]||x>b[3]||z<b[2]||z>b[5])continue;const L=gridOf(Bg).get(gkey(Math.floor(x/GC),Math.floor(z/GC)));if(!L)continue;
        for(const t of L){const o=t*9,x0=TP[o],z0=TP[o+2],x1=TP[o+3],z1=TP[o+5],x2=TP[o+6],z2=TP[o+8],dn=(z1-z2)*(x0-x2)+(x2-x1)*(z0-z2);if(Math.abs(dn)<1e-12)continue;const u=((z1-z2)*(x-x2)+(x2-x1)*(z-z2))/dn,w=((z2-z0)*(x-x2)+(x0-x2)*(z-z2))/dn;if(u<0||w<0||u+w>1)continue;const yy=u*TP[o+1]+w*TP[o+4]+(1-u-w)*TP[o+7];if(yy<=y+.15&&yy>best){best=yy;who=Bg}}}return [best,who]};
    const D=new THREE.Matrix4(),M0i=new THREE.Matrix4(),p3=new THREE.Vector3();
    const runObj=(e,pts,ti)=>{/* pts: flat xyz in the town's frame */let lo=1e9,hi=-1e9,sx=0,sz=0;const n=pts.length/3;for(let i=0;i<n;i++){const y=pts[i*3+1];if(y<lo)lo=y;if(y>hi)hi=y;sx+=pts[i*3];sz+=pts[i*3+2]}sx/=n;sz/=n;
      const cut=lo+(hi-lo)*.22,hit=new Map();for(let i=0;i<n;i++){const x=pts[i*3],y=pts[i*3+1],z=pts[i*3+2];if(y<cut)continue;const L=XG.get(xk(Math.floor(x/XC),Math.floor(z/XC)));if(!L)continue;
        for(const I of L){const b=I.bb;if(x<b[0]||x>b[3]||y<b[1]||y>b[4]||z<b[2]||z>b[5])continue;const d=depthIn(I.box,x,y,z);if(d>0){let h=hit.get(I);if(!h){h={d:0,n:0,at:null};hit.set(I,h)}h.n++;if(d>h.d){h.d=d;h.at=[x,y,z]}}}}
      hit.forEach((h,I)=>{if(h.d<(opts.pierceD||.004))return;pierce.push({kind:e.kind,depth:r4(h.d),npts:h.n,of:n,t:ti,at:h.at.map(r4),obj:{ud:e.ud,sk:e.sk,col:e.col,dyn:e.dyn,size:[r4(hi-lo)]},box:{col:MESH[I.mi].col,sk:SKS(I),ud:MESH[I.mi].ud,size:I.box.h.map(x=>r4(x*2))},lm:lmAt(h.at[0],h.at[2]),cell:cellAt(h.at[0],h.at[2])})});
      const [gy,who]=groundY(sx,lo,sz);if(who&&Math.abs(gy-lo)>(opts.sinkD||.003))sink.push({kind:e.kind,sink:r4(gy-lo),t:ti,at:[r4(sx),r4(lo),r4(sz)],h:r4(hi-lo),obj:{ud:e.ud,sk:e.sk,col:e.col,dyn:e.dyn},on:{col:MESH[who.mi].col,sk:SKS(who),ud:MESH[who.mi].ud},lm:lmAt(sx,sz),cell:cellAt(sx,sz)})};
    const objs=[];OB.forEach(e=>{/* sample points: vertices and triangle centres, thinned */const tot=e.L.reduce((a,I)=>a+I.n,0),st=Math.max(1,Math.floor(tot/300)),q=[];let k=0;e.L.forEach(I=>{for(let t=I.t0;t<I.t0+I.n;t++,k++){if(k%st)continue;const o=t*9;q.push(TP[o],TP[o+1],TP[o+2],(TP[o]+TP[o+3]+TP[o+6])/3,(TP[o+1]+TP[o+4]+TP[o+7])/3,(TP[o+2]+TP[o+5]+TP[o+8])/3)}});
      const I0=e.L.reduce((a,b)=>b.n>a.n?b:a);e.kind=e.r.userData.person?'person':e.r.userData.bench?'bench':(e.r.userData.car||e.r.userData.rvCar)?'car':'moving';e.ud=udOf(e.r);e.sk=SKS(I0);e.col=MESH[I0.mi].col;e.p0=new Float32Array(q);e.m0=new THREE.Matrix4().copy(inv).multiply(e.r.matrixWorld);objs.push(e)});
    objs.forEach(e=>runObj(e,e.p0,0));
    /* every bench: its parts, how many groups of touching parts they make, how many of those reach the ground, and its lowest point against the ground sheet under it */
    objs.forEach(e=>{if(e.kind!=='bench')return;const cs=new Set(e.L.map(I=>find(I.i))),rooted=[...cs].filter(r=>comp.get(r).root).length;let lo=1e9,sx=0,sz=0;e.L.forEach(I=>{if(I.bb[1]<lo)lo=I.bb[1];sx+=(I.bb[0]+I.bb[3])/2/e.L.length;sz+=(I.bb[2]+I.bb[5])/2/e.L.length});const gy=groundY(sx,lo,sz)[0];
      bench.push({sk:e.sk,parts:e.L.length,groups:cs.size,rooted,lift:gy>-1e8?r4(lo-gy):null,col:e.col,ud:e.ud,lm:lmAt(sx,sz),cell:cellAt(sx,sz),at:[r4(sx),r4(lo),r4(sz)]})});
    /* models placed as instances: the stem of each (a plumb line from 15% to 40% of its height) */
    IG.forEach(parts=>{const o=parts[0].o,im=new THREE.Matrix4(),M=new THREE.Matrix4();let lo=1e9,hi=-1e9;parts.forEach(({o})=>{o.geometry.computeBoundingBox();lo=Math.min(lo,o.geometry.boundingBox.min.y);hi=Math.max(hi,o.geometry.boundingBox.max.y)});
      const e={kind:'model',ud:udOf(o),sk:'',col:MESH[parts[0].mi].col,dyn:0};for(let i=0;i<o.count;i++){o.getMatrixAt(i,im);M.copy(inv).multiply(o.matrixWorld).multiply(im);const q=[];for(let k=0;k<6;k++){p3.set(0,lo+(hi-lo)*(.15+.05*k),0).applyMatrix4(M);q.push(p3.x,p3.y,p3.z)}
        /* no ground reading from a stem: only what it stands inside */let lo2=1e9;const n=6,hit=new Map();for(let j=0;j<n;j++){const x=q[j*3],y=q[j*3+1],z=q[j*3+2];const L=XG.get(xk(Math.floor(x/XC),Math.floor(z/XC)));if(!L)continue;for(const I of L){const b=I.bb;if(x<b[0]||x>b[3]||y<b[1]||y>b[4]||z<b[2]||z>b[5])continue;const d=depthIn(I.box,x,y,z);if(d>0){let h=hit.get(I);if(!h||d>h.d)hit.set(I,{d,at:[x,y,z]})}}}
        hit.forEach((h,I)=>{if(h.d<.006)return;pierce.push({kind:'model',depth:r4(h.d),t:0,at:h.at.map(r4),obj:e,box:{col:MESH[I.mi].col,sk:SKS(I),ud:MESH[I.mi].ud,size:I.box.h.map(x=>r4(x*2))},lm:lmAt(h.at[0],h.at[2]),cell:cellAt(h.at[0],h.at[2])})})}});
    /* what moves, at other moments */
    if(anim&&TS>1){const dynO=objs.filter(e=>e.dyn);for(let s=1;s<TS;s++){const tt=base+s*(opts.step||7919);anim.forEach(f=>{try{f(tt)}catch(e){}});world.updateMatrixWorld(true);
        dynO.forEach(e=>{if(!vis(e.r))return;D.copy(inv).multiply(e.r.matrixWorld).multiply(M0i.copy(e.m0).invert());const n=e.p0.length/3,q=new Float32Array(n*3);for(let i=0;i<n;i++){p3.set(e.p0[i*3],e.p0[i*3+1],e.p0[i*3+2]).applyMatrix4(D);q[i*3]=p3.x;q[i*3+1]=p3.y;q[i*3+2]=p3.z}runObj(e,q,s)})}
      anim.forEach(f=>{try{f(base)}catch(e){}});world.updateMatrixWorld(true)}
    /* a part standing a hair proud of the face it comes through (both box-like, square to the axes) */
    const aab=I=>{if(I.aab!==undefined)return I.aab;const bx=boxOf(I);return I.aab=!!bx&&bx.ax.every(a=>Math.max(Math.abs(a[0]),Math.abs(a[1]),Math.abs(a[2]))>.99999)};
    const seenR=new Set();BG.forEach(L=>{if(L.length>400)return;for(let i=0;i<L.length;i++)for(let j=0;j<L.length;j++){if(i===j)continue;const A=L[i],B=L[j];if(A.n>60||B.n!==12||A.proxy||MESH[A.mi].fx||MESH[B.mi].fx)continue;const a=A.bb,b=B.bb;
        for(let d=0;d<3;d++){if(d!==1&&!(aab(A)&&aab(B)))continue;if(d===1&&!aab(B))continue;const u=(d+1)%3,w=(d+2)%3;if(!(a[u]>b[u]+.0004&&a[u+3]<b[u+3]-.0004&&a[w]>b[w]+.0004&&a[w+3]<b[w+3]-.0004))continue;
          for(const sg of [1,-1]){const pr=sg>0?a[d+3]-b[d+3]:b[d]-a[d],inn=sg>0?b[d+3]-a[d]:a[d+3]-b[d];if(pr>.00012&&pr<=.0012&&inn>.002){const pk=A.i*4194304+B.i+d*.1+(sg>0?.05:0);if(seenR.has(pk))continue;seenR.add(pk);
            pierce.push({kind:'ridge',depth:r4(pr),ax:'xyz'[d]+(sg>0?'+':'-'),at:[r4((a[0]+a[3])/2),r4((a[1]+a[4])/2),r4((a[2]+a[5])/2)],obj:{sk:SKS(A),col:MESH[A.mi].col,ud:MESH[A.mi].ud,size:[r4(a[3]-a[0]),r4(a[4]-a[1]),r4(a[5]-a[2])]},box:{sk:SKS(B),col:MESH[B.mi].col,ud:MESH[B.mi].ud,size:[r4(b[3]-b[0]),r4(b[4]-b[1]),r4(b[5]-b[2])]},lm:lmAt(a[0],a[2]),cell:cellAt(a[0],a[2])})}}}}})}
  const tP1=performance.now();
  return {zf,zSame,zSameBy:[...zSameM],zHidden,pierce,sink,bench,stats:{msZ:Math.round(tZ1-tZ0),msP:Math.round(tP1-tP0),tris:nT,islands:nI,big:big.length,meshes:MESH.length,skip,comps:comp.size,roots:nRoot,rootTris,narrow:nNarrow,ms:[Math.round(tCollect-t00),Math.round(tGraph-tCollect),Math.round(performance.now()-tGraph)]},findings,near:nearL}};
