// in-page connectivity audit: window.__CONN() -> {info, issues:[...], stats}
(function(){
const D4=[[1,0],[-1,0],[0,1],[0,-1]];
window.__TRI=null;
// ---------- triangle grid in world-local coords ----------
function buildTri(){const THREE=window.__THREE,W=window.__world;W.updateMatrixWorld(true);const inv=new THREE.Matrix4().copy(W.matrixWorld).invert();
 const dyn=new Set(window.__DYNSET||[]);const meshes=[];W.traverse(o=>{if(o.isMesh||o.isInstancedMesh)meshes.push(o)});
 const vis=o=>{for(let q=o;q&&q!==W;q=q.parent)if(!q.visible)return false;return true};
 const T=[],M=[],A=new THREE.Vector3(),B=new THREE.Vector3(),C=new THREE.Vector3(),MM=new THREE.Matrix4(),IM=new THREE.Matrix4();
 meshes.forEach((o,mi)=>{if(!vis(o))return;const g=o.geometry,p=g&&g.attributes.position;if(!p)return;const mt=[].concat(o.material)[0];if(!mt||mt.visible===false||mt.colorWrite===false)return;
  let person=false;for(let r=o;r&&r!==W;r=r.parent)if(r.userData.person)person=true;
  const info={c:mt.color?'#'+mt.color.getHexString():'',tr:+!!mt.transparent,op:mt.opacity,person,dyn:dyn.has(o.id),merged:!!o.userData.__merged,inst:!!o.isInstancedMesh,nm:o.name||'',id:o.id,st:o.userData.__st||''};
  for(let q=o.parent;!info.st&&q;q=q.parent)info.st=q.userData&&q.userData.__st||'';
  const mid=M.length;M.push(info);const idx=g.index,cnt=idx?idx.count:p.count;
  const doMat=mat=>{for(let t=0;t+2<cnt;t+=3){const a=idx?idx.getX(t):t,b=idx?idx.getX(t+1):t+1,c=idx?idx.getX(t+2):t+2;A.fromBufferAttribute(p,a).applyMatrix4(mat);B.fromBufferAttribute(p,b).applyMatrix4(mat);C.fromBufferAttribute(p,c).applyMatrix4(mat);T.push(A.x,A.y,A.z,B.x,B.y,B.z,C.x,C.y,C.z,mid)}};
  if(o.isInstancedMesh){for(let k=0;k<o.count;k++){o.getMatrixAt(k,IM);MM.multiplyMatrices(o.matrixWorld,IM).premultiply(inv);doMat(MM)}}else{MM.multiplyMatrices(inv,o.matrixWorld);doMat(MM)}});
 const F=new Float32Array(T.length);F.set(T);const nt=F.length/10,BS=.05,N=window.__town.lay.N,G=Math.ceil((N+6)/BS),off=(N+6)/2,grid=new Map();
 for(let t=0;t<nt;t++){const o=t*10;let x0=Math.min(F[o],F[o+3],F[o+6]),x1=Math.max(F[o],F[o+3],F[o+6]),z0=Math.min(F[o+2],F[o+5],F[o+8]),z1=Math.max(F[o+2],F[o+5],F[o+8]);
  const i0=Math.max(0,Math.floor((x0+off)/BS)),i1=Math.min(G-1,Math.floor((x1+off)/BS)),j0=Math.max(0,Math.floor((z0+off)/BS)),j1=Math.min(G-1,Math.floor((z1+off)/BS));
  if((i1-i0+1)*(j1-j0+1)>4000)continue;
  for(let i=i0;i<=i1;i++)for(let j=j0;j<=j1;j++){const k=i*G+j;let l=grid.get(k);if(!l)grid.set(k,l=[]);l.push(t)}}
 window.__TRI={F,M,grid,BS,G,off,nt};return window.__TRI}
// all hits of a vertical ray at (x,z): [{y,m}] sorted high to low
function vhits(x,z,flt){const R=window.__TRI,{F,M,grid,BS,G,off}=R;const i=Math.floor((x+off)/BS),j=Math.floor((z+off)/BS),l=grid.get(i*G+j);const out=[];if(!l)return out;
 for(const t of l){const o=t*10,m=M[F[o+9]];if(flt&&!flt(m))continue;const ax=F[o],az=F[o+2],bx=F[o+3],bz=F[o+5],cx=F[o+6],cz=F[o+8];
  const d=(bz-cz)*(ax-cx)+(cx-bx)*(az-cz);if(Math.abs(d)<1e-12)continue;const l1=((bz-cz)*(x-cx)+(cx-bx)*(z-cz))/d,l2=((cz-az)*(x-cx)+(ax-cx)*(z-cz))/d,l3=1-l1-l2;
  if(l1<-1e-6||l2<-1e-6||l3<-1e-6)continue;out.push({y:l1*F[o+1]+l2*F[o+4]+l3*F[o+7],m})}
 out.sort((a,b)=>b.y-a.y);return out}
// horizontal segment test: does the segment P->Q (at height y) cross any triangle? returns nearest {d,m}
function hseg(px,py,pz,qx,qy,qz,flt){const R=window.__TRI,{F,M,grid,BS,G,off}=R;const L=Math.hypot(qx-px,qy-py,qz-pz),n=Math.ceil(L/BS)+1,seen=new Set();let best=null;
 const dx=(qx-px)/L,dy=(qy-py)/L,dz=(qz-pz)/L;
 for(let s=0;s<=n;s++){const x=px+(qx-px)*s/n,z=pz+(qz-pz)*s/n;for(let a=-1;a<=1;a++)for(let b=-1;b<=1;b++){const k=(Math.floor((x+off)/BS)+a)*G+Math.floor((z+off)/BS)+b,l=grid.get(k);if(!l)continue;
  for(const t of l){if(seen.has(t))continue;seen.add(t);const o=t*10,m=M[F[o+9]];if(flt&&!flt(m))continue;
   // Moller-Trumbore
   const e1x=F[o+3]-F[o],e1y=F[o+4]-F[o+1],e1z=F[o+5]-F[o+2],e2x=F[o+6]-F[o],e2y=F[o+7]-F[o+1],e2z=F[o+8]-F[o+2];
   const hx=dy*e2z-dz*e2y,hy=dz*e2x-dx*e2z,hz=dx*e2y-dy*e2x,a2=e1x*hx+e1y*hy+e1z*hz;if(Math.abs(a2)<1e-10)continue;const f=1/a2,sx=px-F[o],sy=py-F[o+1],sz=pz-F[o+2],u=f*(sx*hx+sy*hy+sz*hz);if(u<0||u>1)continue;
   const qx2=sy*e1z-sz*e1y,qy2=sz*e1x-sx*e1z,qz2=sx*e1y-sy*e1x,v=f*(dx*qx2+dy*qy2+dz*qz2);if(v<0||u+v>1)continue;const tt=f*(e2x*qx2+e2y*qy2+e2z*qz2);if(tt>1e-5&&tt<=L&&(!best||tt<best.d))best={d:tt,m}}}}
 return best}
window.__vhits=vhits;window.__hseg=hseg;window.__buildTri=buildTri;
const solid=m=>!m.person&&!m.dyn&&!(m.tr&&m.op<.5);
// top surface near an expected height
function topNear(x,z,y0,lo=.12,hi=.06,flt=solid){const h=vhits(x,z,flt).filter(h=>h.y<=y0+hi&&h.y>=y0-lo);return h.length?h[0]:null}
window.__CONN=function(opt={}){const t0=Date.now();if(!window.__TRI||opt.rebuild)buildTri();
 const T=window.__town,L=T.lay,C=L.C,N=L.N,BX=window.__BX,topY=BX.topY,WX=i=>i-N/2,at=(c,a,b)=>C[c.i+a]?.[c.j+b];
 const isW=c=>c.t==='sea'||c.t==='river'||c.t==='bridge',isRd=c=>c&&(c.t==='road'||c.t==='bridge');
 const iss=[];const add=(k,c,o={})=>iss.push(Object.assign({k,i:c?c.i:null,j:c?c.j:null},o));
 const axOK=(c,a)=>c.dir==='x'||c.dir===(a?'i':'j');
 const cxz=c=>[WX(c.i)+.5,WX(c.j)+.5];
 // ===== 1. roads =====
 L.all.forEach(c=>{if(!isRd(c))return;const [x0,z0]=cxz(c),ty=c.t==='bridge'?.3:topY(c);
  D4.forEach(([a,b])=>{if(!axOK(c,a))return;const n=at(c,a,b);
   if(!n){add('road_end_edge',c,{d:[a,b]});return}
   if(isRd(n)){if(!axOK(n,a)){add('road_T_noJunction',c,{d:[a,b],nd:n.dir,nt:n.t});return}
     if(a<0||b<0)return;// each edge once
     const ex=x0+a*.5,ez=z0+b*.5,ny=n.t==='bridge'?.3:topY(n),offs=[-.47,-.435,-.4,-.3,-.15,-.05,0,.05,.15,.3,.4,.435,.47],R=[];
     for(const u of offs){const px=a?0:u,pz=a?u:0;const h1=topNear(ex-a*.012+px,ez-b*.012+pz,ty),h2=topNear(ex+a*.012+px,ez+b*.012+pz,ny);
      R.push([u,h1&&+h1.y.toFixed(4),h2&&+h2.y.toFixed(4),h1&&h1.m.c,h2&&h2.m.c])}
     const bad=R.filter(([u,y1,y2,c1,c2])=>y1==null||y2==null||Math.abs(y1-y2)>.002||c1!==c2);
     if(bad.length)add('road_seam',c,{d:[a,b],nt:n.t,ct:c.t,bad,pt:[ex,ty,ez]});return}
   // dead end
   const tun=!isW(n)&&topY(n)>topY(c)+.3&&BX.tunAt(c,a,b);
   add(tun?'road_end_tunnel':'road_end_'+(isW(n)?n.t:topY(n)>topY(c)+.05?'hill':n.o?.k==='lm'?'lm':n.t),c,{d:[a,b],nt:n.t,ne:n.e,ct:c.t,pt:[x0+a*.5,ty,z0+b*.5]});
   if(c.t==='bridge')add('bridge_end_open',c,{d:[a,b],nt:n.t,pt:[x0+a*.5,ty,z0+b*.5]})})});
 // ===== 2. water =====
 {const wet=c=>c&&(c.t==='river'||c.t==='bridge'),seen=new Set(),comps=[];L.all.forEach(c=>{if(!wet(c)||seen.has(c))return;const q=[c];seen.add(c);for(let k=0;k<q.length;k++)D4.forEach(([a,b])=>{const n=at(q[k],a,b);if(wet(n)&&!seen.has(n)){seen.add(n);q.push(n)}});comps.push(q)});
  comps.forEach(q=>{const ends=new Set();q.forEach(c=>D4.forEach(([a,b])=>{const n=at(c,a,b);if(!n)ends.add('edge'+(a?(a>0?'+i':'-i'):(b>0?'+j':'-j')));else if(n.t==='sea')ends.add('sea')}));
   if(ends.size<2)add('river_ends',q[0],{n:q.length,ends:[...ends]})});
  if(comps.length>1)add('river_components',null,{n:comps.map(q=>q.length)});
  // water surface across cell edges (river-river, river-bridge, river-sea)
  L.all.forEach(c=>{if(!(c.t==='river'||c.t==='sea'||c.t==='bridge'))return;const [x0,z0]=cxz(c);[[1,0],[0,1]].forEach(([a,b])=>{const n=at(c,a,b);if(!n||!(n.t==='river'||n.t==='sea'||n.t==='bridge'))return;
    const wf=m=>m.tr&&!m.dyn,R=[];for(const u of [-.4,0,.4]){const px=a?0:u,pz=a?u:0,ex=x0+a*.5+px,ez=z0+b*.5+pz;const f=(x,z)=>{const h=vhits(x,z,wf).filter(h=>Math.abs(h.y-.2)<.03);return h.length?+h[0].y.toFixed(4):null};
     const y1=f(ex-a*.01,ez-b*.01),y2=f(ex+a*.01,ez+b*.01);if(y1==null||y2==null||Math.abs(y1-y2)>.002)R.push([u,y1,y2])}
    if(R.length)add('water_seam',c,{d:[a,b],ct:c.t,nt:n.t,R,pt:[x0+a*.5,.2,z0+b*.5]})})})}
 // ===== 3. walk graph: levels, stairs, reachability =====
 const lv=c=>Math.round(topY(c)*100);const land=c=>c&&!isW(c)&&!c.bsn;
 const walkable=c=>land(c)&&!(c.o&&c.o.k==='lm')&&c.t!=='field'&&!c.wet;
 const adj=new Map();const link=(p,q,why)=>{if(!adj.has(p))adj.set(p,[]);if(!adj.has(q))adj.set(q,[]);adj.get(p).push([q,why]);adj.get(q).push([p,why])};
 L.all.forEach(c=>{if(!walkable(c)&&!isRd(c))return;[[1,0],[0,1]].forEach(([a,b])=>{const n=at(c,a,b);if(!n||!(walkable(n)||isRd(n)))return;
   if(c.t==='bridge'||n.t==='bridge'){const br=c.t==='bridge'?c:n,o=br===c?n:c;if(isRd(o)&&axOK(br,a))link(c,n,'br');return}
   if(lv(c)===lv(n))link(c,n,'lv')})});
 (BX.LSTAIR||[]).forEach(({c,a,b})=>{const n=at(c,a,b);if(n)link(c,n,'ls')});
 BX.STAIRS.forEach((e,c)=>{if(typeof c!=='object')return;const n=at(c,e.a,e.b);if(n)link(c,n,'st')});
 L.all.forEach(c=>{if(c.fst){const up=at(c,-c.fst[0],-c.fst[1]);if(up)link(c,up,'fst')}});
 const reach=new Set();{const q=L.all.filter(c=>c.t==='road');q.forEach(c=>reach.add(c));for(let k=0;k<q.length;k++)(adj.get(q[k])||[]).forEach(([n])=>{if(!reach.has(n)){reach.add(n);q.push(n)}})}
 // lm plots: walkable inside the plot
 // ===== 4. house doors =====
 L.all.forEach(c=>{if(c.o?.k!=='b')return;const d=BX.doorOf(c),[a,b]=d,n=at(c,a,b),[x0,z0]=cxz(c),ty=topY(c);const pt=[x0+a*.5,ty,z0+b*.5];
  if(!c.door)add('door_noway_logic',c,{d,pt});
  if(!n){add('door_to_edge',c,{d,pt});return}
  if(isW(n)){add('door_to_water',c,{d,nt:n.t,pt});return}
  const dh=topY(c)-topY(n),st=BX.lsAt(c,a,b)||BX.stairAt(c,a,b);
  if(Math.abs(dh)>.05&&!st)add('door_level_jump',c,{d,dh:+dh.toFixed(2),nt:n.t,pt});
  if(n.o&&(n.o.k==='b'||n.o.k==='lm'))add('door_into_building',c,{d,nk:n.o.k,pt});
  if(n.t==='field'||n.fld||n.grv||n.pond||n.wet)add('door_into_'+(n.t==='field'?'paddy':n.fld?'flowerfield':n.grv?'grove':n.pond?'pond':'wet'),c,{d,pt});
  if(!reach.has(n)&&!(n.t==='road'))add('door_unreachable',c,{d,nt:n.t,pt});
  // geometry: just outside the door: obstruction in the strip from the cell edge .25 out, at shin height
  {const y=Math.max(ty,topY(n))+.09,h=hseg(x0+a*.5,y,z0+b*.5,x0+a*.75,y,z0+b*.75,solid);if(h)add('door_front_obstructed',c,{d,hit:h.m.c,st:(h.m.st||'').split('\n').slice(2,5).join('|').replace(/file:\/\/[^:]*:/g,''),dist:+h.d.toFixed(3),nt:n.t,pt:[x0+a*(.5+h.d),y,z0+b*(.5+h.d)]})}
 });
 // ===== 5. landmarks =====
 {const seen=new Set();L.all.forEach(c=>{const R=c.o?.k==='lm'&&c.o.ref;if(!R||seen.has(R))return;seen.add(R);const S=R.S||2,fo=faceOf(R),a=Math.round(Math.sin(fo.r)),b=Math.round(Math.cos(fo.r));
   const i0=R.i0,j0=R.j0,front=Array.from({length:S},(_,k)=>a===1?[i0+S,j0+k]:a===-1?[i0-1,j0+k]:b===1?[i0+k,j0+S]:[i0+k,j0-1]).map(([i,j])=>C[i]?.[j]);
   const ok=front.some(q=>q&&(q.t==='road'||q.fore||reach.has(q)));
   if(!ok)add('lm_front_unreached',c,{lm:R.lm,d:[a,b],fd:fo.d,front:front.map(q=>q?q.t+(q.e!==undefined?q.e:''):'none')});
   if(fo.d>2)add('lm_front_far',c,{lm:R.lm,d:[a,b],fd:fo.d})})}
 function faceOf(R){try{return BX.faceOf(R.gi,R.gj,false,R.S||2)}catch(e){return {r:0,d:0}}}
 // ===== 6. levels with buildings not reachable =====
 {const unr=L.all.filter(c=>walkable(c)&&!reach.has(c)&&!c.rail&&c.o?.k!=='b');/* group */const seen=new Set();unr.forEach(c=>{if(seen.has(c))return;const q=[c];seen.add(c);for(let k=0;k<q.length;k++)(adj.get(q[k])||[]).forEach(([n])=>{if(!seen.has(n)&&!reach.has(n)){seen.add(n);q.push(n)}});
   const nb=q.filter(c=>D4.some(([a,b])=>{const h=at(c,a,b);return h&&h.o?.k==='b'&&BX.doorOf(h)[0]===-a&&BX.doorOf(h)[1]===-b})).length;if(nb)add('level_island_with_doors',c,{n:q.length,doors:nb,e:c.e})})}
 // ===== 7. stairs geometry: foot and top =====
 (BX.LSTAIR||[]).forEach(({c,a,b})=>{const n=at(c,a,b);if(!n)return add('lstair_off_edge',c,{d:[a,b]});if(isW(n)||n.t==='bridge')add('lstair_into_water',c,{d:[a,b]});
   if(n.o&&(n.o.k==='b'||n.o.k==='lm'))add('lstair_into_building',c,{d:[a,b],nk:n.o.k});if(n.t==='field'||n.fld||n.grv)add('lstair_into_'+(n.t==='field'?'paddy':n.fld?'flowerfield':'grove'),c,{d:[a,b]})});
 // ===== 8. station rail =====
 {const ref=L.all.find(c=>c.o?.k==='lm'&&c.o.ref.lm==='station')?.o.ref;if(ref){const RL=ref.rail;
   if(!RL)add('rail_none',null,{});else{const cells=[...RL.neg.cells,...RL.pos.cells];
    const railF=m=>m.c==='#c3c7cd';
    cells.forEach(c=>{const [x0,z0]=cxz(c);let hit=0;for(let u=-.4;u<=.4;u+=.1)for(let v=-.4;v<=.4;v+=.1)if(vhits(x0+u,z0+v,railF).length)hit++;if(!hit)add('rail_cell_no_track',c,{t:c.t})});
    add('rail_info',null,{neg:RL.neg.cells.length+':'+RL.neg.end,pos:RL.pos.cells.length+':'+RL.pos.end})}}}
 return {ms:Date.now()-t0,nt:window.__TRI.nt,iss}};
})();
// moving things vs what is under them: per moving root, at each time the gap between its lowest point and the static surface under its footprint
window.__DYNCHK=function(times){const THREE=window.__THREE,W=window.__world;if(!window.__TRI)window.__buildTri();const dynIds=new Set(window.__DYNSET||[]);
 const roots=new Map();W.traverse(o=>{if(!dynIds.has(o.id))return;let r=o;while(r.parent&&r.parent!==W)r=r.parent;
  // the moving node: highest ancestor whose matrix changes is unknown; use the mesh's nearest ancestor group with userData.person flag as person
  let person=false;for(let q=o;q&&q!==W;q=q.parent)if(q.userData.person)person=true;if(person)return;
  let k=o;/* climb while the parent is not the world and has a single child chain */while(k.parent&&k.parent!==W&&k.parent.children.length<40)k=k.parent;if(!roots.has(k))roots.set(k,[]);roots.get(k).push(o)});
 const inv=new THREE.Matrix4().copy(W.matrixWorld).invert(),bb=new THREE.Box3(),tb=new THREE.Box3(),res=[];const stat=m=>!m.dyn&&!m.person&&!(m.tr&&m.op<.3);
 const R=[...roots.entries()].slice(0,400);const rec=R.map(([k,ms])=>({nm:k.name||'',nmesh:ms.length,st:(k.userData.__st||ms[0].userData.__st||'').split('\n').slice(2,4).join('|').replace(/file:\/\/[^:]*:/g,''),s:[]}));
 for(const t of times){window.__STEP(t);W.updateMatrixWorld(true);
  R.forEach(([k,ms],ri)=>{bb.makeEmpty();let vis=false;ms.forEach(o=>{let v=true;for(let q=o;q&&q!==W;q=q.parent)if(!q.visible)v=false;if(!v||!o.geometry)return;vis=true;if(!o.geometry.boundingBox)o.geometry.computeBoundingBox();tb.copy(o.geometry.boundingBox).applyMatrix4(o.matrixWorld).applyMatrix4(inv);bb.union(tb)});
   if(!vis){rec[ri].s.push(null);return}const cx=(bb.min.x+bb.max.x)/2,cz=(bb.min.z+bb.max.z)/2,hx=(bb.max.x-bb.min.x)*.3,hz=(bb.max.z-bb.min.z)*.3,y0=bb.min.y;
   const P=[[cx,cz],[cx-hx,cz-hz],[cx+hx,cz-hz],[cx-hx,cz+hz],[cx+hx,cz+hz]].map(([x,z])=>{const h=window.__vhits(x,z,stat).filter(h=>h.y<=y0+.04);return h.length?[+(y0-h[0].y).toFixed(3),h[0].m.c]:[null,null]});
   rec[ri].s.push({t,c:[+cx.toFixed(2),+y0.toFixed(3),+cz.toFixed(2)],sz:[+(bb.max.x-bb.min.x).toFixed(2),+(bb.max.y-bb.min.y).toFixed(2),+(bb.max.z-bb.min.z).toFixed(2)],g:P})})}
 return rec};
window.__TUNCHK=function(){if(!window.__TRI)window.__buildTri();const L=window.__town.lay,C=L.C,N=L.N,BX=window.__BX,topY=BX.topY,out=[];
 const solid=m=>!m.person&&!m.dyn&&!(m.tr&&m.op<.5);
 L.all.forEach(c=>{if(c.t!=='road')return;[[1,0],[-1,0],[0,1],[0,-1]].forEach(([a,b])=>{if(!BX.tunAt(c,a,b))return;const n=C[c.i+a]?.[c.j+b];if(!n||topY(n)<=topY(c)+.3)return;
  const x0=c.i-N/2+.5,z0=c.j-N/2+.5,ty=topY(c),R=[];for(const u of [-.42,-.3,-.15,0,.15,.3,.42])for(const o of [-.03,.03,.1,.2]){const px=x0+a*(.5+o)+(a?0:u),pz=z0+b*(.5+o)+(a?u:0);const h=window.__vhits(px,pz,solid).filter(h=>h.y<=ty+.1&&h.y>=ty-.1);R.push([u,o,h.length?+h[0].y.toFixed(4):null,h.length?h[0].m.c:null])}
  out.push({i:c.i,j:c.j,d:[a,b],ty,R})})});return out};
// stair feet and landmark fronts: is the way on clear?
window.__WAYCHK=function(){if(!window.__TRI)window.__buildTri();const L=window.__town.lay,C=L.C,N=L.N,BX=window.__BX,topY=BX.topY,out=[];
 const solid=m=>!m.person&&!m.dyn&&!(m.tr&&m.op<.5);const WX=i=>i-N/2;
 const st=h=>h?{c:h.m.c,d:+h.d.toFixed(3),st:(h.m.st||'').split('\n').slice(2,5).join('|').replace(/\s+at /g,' ').replace(/file:\/\/[^:]*:|https:[^ ]*three.module.js:/g,'')}:null;
 BX.LSTAIR.forEach(({c,a,b})=>{const n=C[c.i+a]?.[c.j+b];if(!n)return;const ty=topY(c),tn=topY(n),H=ty-tn,ns=Math.max(4,Math.ceil(H/.04)),d0=.5+ns*.045+.012,x0=WX(c.i)+.5,z0=WX(c.j)+.5;
  for(const u of [-.15,0,.15]){const px=x0+a*d0+(a?0:u),pz=z0+b*d0+(a?u:0),y=tn+.07;const h=window.__hseg(px,y,pz,px+a*.3,y,pz+b*.3,solid);if(h)out.push({k:'lstair_foot_blocked',i:c.i,j:c.j,d:[a,b],u,hit:st(h),pt:[px+a*h.d,y,pz+b*h.d]})}
  // top: from the face back into the upper cell
  for(const u of [-.15,0,.15]){const px=x0+a*.49+(a?0:u),pz=z0+b*.49+(a?u:0),y=ty+.07;const h=window.__hseg(px,y,pz,px-a*.25,y,pz-b*.25,solid);if(h)out.push({k:'lstair_top_blocked',i:c.i,j:c.j,d:[a,b],u,hit:st(h),pt:[px-a*h.d,y,pz-b*h.d]})}});
 // landmark fronts: along the plot's axis from the plot edge to 1 cell out
 const seen=new Set();L.all.forEach(c=>{const R=c.o?.k==='lm'&&c.o.ref;if(!R||seen.has(R))return;seen.add(R);const S=R.S||2,fo=BX.faceOf(R.gi,R.gj,false,S),a=Math.round(Math.sin(fo.r)),b=Math.round(Math.cos(fo.r));
  const cx=WX(R.i0)+S/2,cz=WX(R.j0)+S/2,ty=topY(c);for(const u of [-.1,0,.1]){const px=cx+a*(S/2+.02)+(a?0:u),pz=cz+b*(S/2+.02)+(a?u:0),y=ty+.07;const h=window.__hseg(px,y,pz,px+a*(fo.d||1)*.9,y,pz+b*(fo.d||1)*.9,solid);
   if(h)out.push({k:'lm_front_blocked',lm:R.lm,i:c.i,j:c.j,d:[a,b],fd:fo.d,u,hit:st(h),pt:[px+a*h.d,y,pz+b*h.d]})}});
 return out};
