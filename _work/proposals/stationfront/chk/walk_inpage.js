// in-page walkability check around the station, in the station's local frame.
// window.__WALK(info,{x0,x1,z0,z1,step,starts:[[x,z]],goals:{name:[x0,x1,z0,z1,(yMin)]}}) -> {reach:{name:bool}, grid stats}
(function(){
window.__WALK=function(info,o){const THREE=window.__THREE,W=window.__world;W.updateMatrixWorld(true);
 const cf=Math.cos(info.face),sf=Math.sin(info.face);
 // world -> local: dx,dz from station centre; local x = dx*cos - dz*sin ; local z = dx*sin + dz*cos
 const toL=(v)=>{const dx=v.x-info.x,dz=v.z-info.z;return [dx*cf-dz*sf,v.y-info.y,dx*sf+dz*cf]};
 const X0=o.x0-.1,X1=o.x1+.1,Z0=o.z0-.1,Z1=o.z1+.1,BS=.05,NX=Math.ceil((X1-X0)/BS),NZ=Math.ceil((Z1-Z0)/BS);const bins=Array.from({length:NX*NZ},()=>[]);
 const T=[];const A=new THREE.Vector3(),Bv=new THREE.Vector3(),Cv=new THREE.Vector3(),M=new THREE.Matrix4(),IM=new THREE.Matrix4();
 const skip=ob=>{for(let q=ob;q;q=q.parent){if(!q.visible)return true;if(q.userData&&q.userData.person)return true}const m=Array.isArray(ob.material)?ob.material[0]:ob.material;if(!m||m.visible===false)return true;if(m.clippingPlanes&&m.clippingPlanes.length)return true;/* the train */if(m.transparent&&m.opacity<.6)return true;return false};
 const addTri=(a,b,c)=>{const p=[toL(a),toL(b),toL(c)];const mnx=Math.min(p[0][0],p[1][0],p[2][0]),mxx=Math.max(p[0][0],p[1][0],p[2][0]),mnz=Math.min(p[0][2],p[1][2],p[2][2]),mxz=Math.max(p[0][2],p[1][2],p[2][2]),mny=Math.min(p[0][1],p[1][1],p[2][1]);
  if(mxx<X0||mnx>X1||mxz<Z0||mnz>Z1||mny>1.0)return;const ux=p[1][0]-p[0][0],uy=p[1][1]-p[0][1],uz=p[1][2]-p[0][2],vx=p[2][0]-p[0][0],vy=p[2][1]-p[0][1],vz=p[2][2]-p[0][2];
  let nx=uy*vz-uz*vy,ny=uz*vx-ux*vz,nz=ux*vy-uy*vx;const nl=Math.hypot(nx,ny,nz);if(nl<1e-12)return;nx/=nl;ny/=nl;nz/=nl;const id=T.length;T.push({p,n:[nx,ny,nz]});
  for(let i=Math.max(0,Math.floor((mnx-X0)/BS));i<=Math.min(NX-1,Math.floor((mxx-X0)/BS));i++)for(let j=Math.max(0,Math.floor((mnz-Z0)/BS));j<=Math.min(NZ-1,Math.floor((mxz-Z0)/BS));j++)bins[i*NZ+j].push(id)};
 const wc=new THREE.Vector3(info.x,info.y,info.z);
 W.traverse(ob=>{if(!(ob.isMesh||ob.isInstancedMesh))return;if(skip(ob))return;const g=ob.geometry,pos=g&&g.attributes.position;if(!pos)return;if(!g.boundingSphere)g.computeBoundingSphere();
  const idx=g.index,cnt=idx?idx.count:pos.count;const n=ob.isInstancedMesh?ob.count:1;
  for(let k=0;k<n;k++){if(ob.isInstancedMesh){ob.getMatrixAt(k,IM);M.multiplyMatrices(ob.matrixWorld,IM)}else M.copy(ob.matrixWorld);
   const s=g.boundingSphere.center.clone().applyMatrix4(M);const sr=g.boundingSphere.radius*M.getMaxScaleOnAxis();if(Math.hypot(s.x-wc.x,s.z-wc.z)-sr>4)continue;
   for(let t=0;t+2<cnt;t+=3){const a=idx?idx.getX(t):t,b=idx?idx.getX(t+1):t+1,c=idx?idx.getX(t+2):t+2;A.fromBufferAttribute(pos,a).applyMatrix4(M);Bv.fromBufferAttribute(pos,b).applyMatrix4(M);Cv.fromBufferAttribute(pos,c).applyMatrix4(M);addTri(A,Bv,Cv)}}});
 const binOf=(x,z)=>{const i=Math.floor((x-X0)/BS),j=Math.floor((z-Z0)/BS);return i<0||j<0||i>=NX||j>=NZ?[]:bins[i*NZ+j]};
 // vertical line hits: [{h,up}]
 const vhits=(x,z)=>{const out=[];for(const id of binOf(x,z)){const {p,n}=T[id];if(Math.abs(n[1])<1e-6)continue;
   const d0=[p[0][0]-x,p[0][2]-z],d1=[p[1][0]-x,p[1][2]-z],d2=[p[2][0]-x,p[2][2]-z];const c0=d0[0]*d1[1]-d0[1]*d1[0],c1=d1[0]*d2[1]-d1[1]*d2[0],c2=d2[0]*d0[1]-d2[1]*d0[0];
   if(!((c0>=0&&c1>=0&&c2>=0)||(c0<=0&&c1<=0&&c2<=0)))continue;const h=p[0][1]-(n[0]*(x-p[0][0])+n[2]*(z-p[0][2]))/n[1];out.push({h,up:n[1]>0})}return out.sort((a,b)=>a.h-b.h)};
 const surf=(x,z)=>{const H=vhits(x,z);let best=null;for(let k=0;k<H.length;k++){if(!H[k].up)continue;const h=H[k].h;if(h>.6||h<-.4)continue;let free=1;for(let q=0;q<H.length;q++){const d=H[q].h-h;if(d>.004&&d<free)free=d}if(free>=.16){best=h;break}}return best};
 // segment hits (horizontal)
 const segHit=(ax,ay,az,bx,bz)=>{const dx=bx-ax,dz=bz-az;const L=Math.hypot(dx,dz);const seen=new Set();const steps=Math.ceil(L/(BS/2))+1;
   for(let s=0;s<=steps;s++){const x=ax+dx*s/steps,z=az+dz*s/steps;for(const id of binOf(x,z)){if(seen.has(id))continue;seen.add(id);const {p}=T[id];
     // Moller-Trumbore
     const e1=[p[1][0]-p[0][0],p[1][1]-p[0][1],p[1][2]-p[0][2]],e2=[p[2][0]-p[0][0],p[2][1]-p[0][1],p[2][2]-p[0][2]],d=[dx,0,dz];
     const pv=[d[1]*e2[2]-d[2]*e2[1],d[2]*e2[0]-d[0]*e2[2],d[0]*e2[1]-d[1]*e2[0]];const det=e1[0]*pv[0]+e1[1]*pv[1]+e1[2]*pv[2];if(Math.abs(det)<1e-12)continue;const inv=1/det;
     const tv=[ax-p[0][0],ay-p[0][1],az-p[0][2]];const u=(tv[0]*pv[0]+tv[1]*pv[1]+tv[2]*pv[2])*inv;if(u<0||u>1)continue;const qv=[tv[1]*e1[2]-tv[2]*e1[1],tv[2]*e1[0]-tv[0]*e1[2],tv[0]*e1[1]-tv[1]*e1[0]];
     const v=(d[0]*qv[0]+d[1]*qv[1]+d[2]*qv[2])*inv;if(v<0||u+v>1)continue;const t=(e2[0]*qv[0]+e2[1]*qv[1]+e2[2]*qv[2])*inv;if(t>=0&&t<=1)return true}}return false};
 const st=o.step||.02,nx=Math.round((o.x1-o.x0)/st)+1,nz=Math.round((o.z1-o.z0)/st)+1,H=new Float32Array(nx*nz).fill(NaN);
 for(let i=0;i<nx;i++)for(let j=0;j<nz;j++){const s=surf(o.x0+i*st,o.z0+j*st);if(s!==null)H[i*nz+j]=s}
 const MAXS=o.maxStep||.045,R=.022;
 const pass=(i,j,i2,j2)=>{const a=H[i*nz+j],b=H[i2*nz+j2];if(isNaN(a)||isNaN(b)||Math.abs(a-b)>MAXS)return false;const ax=o.x0+i*st,az=o.z0+j*st,bx=o.x0+i2*st,bz=o.z0+j2*st,px=-(bz-az)/st,pz=(bx-ax)/st;
   for(const yo of [.03,.1,.17])for(const off of [-R,0,R]){const y0=Math.max(a,b)+yo;if(segHit(ax+px*off,y0,az+pz*off,bx+px*off,bz+pz*off))return false}return true};
 const nearest=(x,z)=>{let best=null,bd=1e9;for(let i=0;i<nx;i++)for(let j=0;j<nz;j++){if(isNaN(H[i*nz+j]))continue;const d=Math.hypot(o.x0+i*st-x,o.z0+j*st-z);if(d<bd){bd=d;best=[i,j]}}return bd<.04?best:null};
 const res={};const seen=new Uint8Array(nx*nz);const Q=[];
 for(const [sx,sz] of o.starts){const s=nearest(sx,sz);if(s&&!seen[s[0]*nz+s[1]]){seen[s[0]*nz+s[1]]=1;Q.push(s)}}
 res.start=Q.length;
 while(Q.length){const [i,j]=Q.pop();for(const [a,b] of [[1,0],[-1,0],[0,1],[0,-1]]){const i2=i+a,j2=j+b;if(i2<0||j2<0||i2>=nx||j2>=nz||seen[i2*nz+j2])continue;if(pass(i,j,i2,j2)){seen[i2*nz+j2]=1;Q.push([i2,j2])}}}
 const reach={};for(const k in o.goals){const [gx0,gx1,gz0,gz1,ymin]=o.goals[k];let r=false;for(let i=0;i<nx&&!r;i++)for(let j=0;j<nz&&!r;j++){const x=o.x0+i*st,z=o.z0+j*st;if(x>=gx0&&x<=gx1&&z>=gz0&&z<=gz1&&seen[i*nz+j]&&(ymin===undefined||H[i*nz+j]>=ymin))r=true}reach[k]=r}
 let nR=0;for(let k=0;k<seen.length;k++)nR+=seen[k];
 // a coarse map for debugging: rows of characters
 let map=null;if(o.map){map=[];for(let j=nz-1;j>=0;j-=2){let s='';for(let i=0;i<nx;i+=2){const h=H[i*nz+j];s+=seen[i*nz+j]?'o':isNaN(h)?' ':h>.12?'#':h>.06?'+':'.'}map.push(s)}}
 const probe=(o.probe||[]).map(([x,z])=>[x,z,surf(x,z),vhits(x,z).map(h=>+h.h.toFixed(3)+(h.up?'u':'d')).join(' ')]);return {probe,reach,start:res.start,tris:T.length,reached:nR,map}};
})();
