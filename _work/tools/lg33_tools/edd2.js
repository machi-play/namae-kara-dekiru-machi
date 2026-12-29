// door reachability (walk graph over cells, as the 70 connectivity audit's section 3-4, logic only): window.__EV -> {doors, unreach:[...]}
window.__EVD=function(j){const T=window.__town,L=T.lay,C=L.C,BX=window.__BX,topY=BX.topY,at=(c,a,b)=>C[c.i+a]?.[c.j+b],D4=[[1,0],[-1,0],[0,1],[0,-1]];
 const isW=c=>c.t==='sea'||c.t==='river'||c.t==='bridge',isRd=c=>c&&(c.t==='road'||c.t==='bridge'),axOK=(c,a)=>c.dir==='x'||c.dir===(a?'i':'j');
 const lv=c=>Math.round(topY(c)*100),land=c=>c&&!isW(c)&&!c.bsn,walkable=c=>land(c)&&!(c.o&&c.o.k==='lm')&&c.t!=='field'&&!c.wet;/* as the 70 audit: a house's own plot is passable round the house */
 const adj=new Map(),link=(p,q)=>{if(!adj.has(p))adj.set(p,[]);if(!adj.has(q))adj.set(q,[]);adj.get(p).push(q);adj.get(q).push(p)};
 L.all.forEach(c=>{if(!walkable(c)&&!isRd(c))return;[[1,0],[0,1]].forEach(([a,b])=>{const n=at(c,a,b);if(!n||!(walkable(n)||isRd(n)))return;
   if(c.t==='bridge'||n.t==='bridge'){const br=c.t==='bridge'?c:n,o=br===c?n:c;if(isRd(o)&&axOK(br,a))link(c,n);return}if(lv(c)===lv(n))link(c,n)})});
 /* a flight up to one house's door is that house's own: not a way for anyone else (its own door counts through its front cell) */(BX.LSTAIR||[]).forEach(({c,a,b})=>{if(c.o?.k==='b')return;const n=at(c,a,b);if(n)link(c,n)});
 BX.STAIRS.forEach((e,c)=>{if(typeof c!=='object'||e.mid)return;const n=at(c,e.a,e.b);if(n)link(c,n)});
 L.all.forEach(c=>{if(c.fst){const up=at(c,-c.fst[0],-c.fst[1]);if(up)link(c,up)}});
 const reach=new Set(),q=L.all.filter(c=>c.t==='road');q.forEach(c=>reach.add(c));for(let k=0;k<q.length;k++)(adj.get(q[k])||[]).forEach(n=>{if(!reach.has(n)){reach.add(n);q.push(n)}});
 const out={doors:0,unreach:[],lvjump:[],nb:0};
 L.all.forEach(c=>{if(c.o?.k!=='b')return;out.doors++;const d=BX.doorOf(c),[a,b]=d,n=at(c,a,b);if(!n||isW(n))return out.unreach.push([c.i,c.j,'edge/water']);
   const dh=topY(c)-topY(n),st=BX.lsAt(c,a,b)||BX.stairAt(c,a,b);if(Math.abs(dh)>.05&&!st)out.lvjump.push([c.i,c.j,+dh.toFixed(2)]);
   if(!reach.has(n)&&n.t!=='road')out.unreach.push([c.i,c.j,n.t,n.e])});
 out.ls=(BX.LSTAIR||[]).length;return out};
// the four stair-edge remarks, measured on the drawn world by ray casts: window.__EV -> {fl, sunk:[...], bare:[...], off:[...]}
//  sunk: a notch floor beside a wall flight lower than the street's pavement next to it (> 5 mm)
//  bare: the top of a stone return facing a notch or a flight's recess left without coping (its own stone colour seen from above at the wall's top)
//  off : a flight with a landing whose landing and steps show their street-side faces in two planes (> 3 mm apart)
window.__EVE=function(){const T=window.__town,L=T.lay,C=L.C,BX=window.__BX,topY=BX.topY,THREE=window.__THREE,W=window.__world;W.updateMatrixWorld(true);
 const all=[];W.traverse(o=>{if(o.isMesh&&o.visible){if(!o.geometry.boundingSphere)o.geometry.computeBoundingSphere();const s=o.geometry.boundingSphere.clone().applyMatrix4(o.matrixWorld);all.push([o,s])}});let ms=[];const rc=new THREE.Raycaster();
 const hex=h=>h.object.material&&h.object.material.color?'#'+h.object.material.color.getHexString():'';
 const cast=(p,dir)=>{const o=W.localToWorld(new THREE.Vector3(...p)),d=dir.clone().transformDirection(W.matrixWorld);rc.set(o,d);rc.near=0;rc.far=5;const h=rc.intersectObjects(ms,false)[0];if(!h)return null;return {y:W.worldToLocal(h.point.clone()).y,p:W.worldToLocal(h.point.clone()),c:hex(h)}};
 const down=new THREE.Vector3(0,-1,0),out={fl:0,sunk:[],bare:[],off:[]};
 BX.STAIRS.forEach((e,c)=>{if(typeof c!=='object'||c.t==='road')return;const a=e.a,b=e.b,n=C[c.i+a]?.[c.j+b];if(!n||n.t!=='road'||topY(c)-topY(n)<=.05)return;out.fl++;
  const x0=c.i-L.N/2+.5,z0=c.j-L.N/2+.5,wc=W.localToWorld(new THREE.Vector3(x0,topY(c),z0));ms=all.filter(([o,s])=>s.center.distanceTo(wc)<s.radius+2).map(q=>q[0]);const ty=topY(c),tx=b?1:0,tz=a?1:0,P=(u,d,y)=>[x0+a*d+tx*u,y,z0+b*d+tz*u];
  /* sunk: floor beside the steps (d .497) vs the pavement (d .6) */
  let lo=0;for(let u=-.47;u<=.47;u+=.02){const f=cast(P(u,.497,ty+.5),down),pv=cast(P(u,.6,ty+.5),down);if(!f||!pv)continue;if(f.c==='#e4ded2'&&pv.c==='#dcdcd8'&&pv.y-f.y>.005)lo=Math.max(lo,pv.y-f.y)}
  if(lo)out.sunk.push([c.i,c.j,+lo.toFixed(3)]);
  /* bare return tops: at both ends of the strip, and one recess further on (a cut-back corner) */
  [-1,1].forEach(sg=>[.485,.6,.62,.56].forEach(u0=>{if(u0<.5){const m=C[c.i+tx*sg]?.[c.j+tz*sg];if(!m||Math.abs(topY(m)-ty)>.005)return}/* a return under a higher neighbour's wall is not a coped corner */for(const d of [.40,.44]){const h=cast(P(sg*u0,d,ty+.5),down);if(h&&h.c==='#bdb5a8'&&Math.abs(h.y-ty)<.006){out.bare.push([c.i,c.j,sg,u0,d]);return}}}));
  /* side planes: rays from the street toward the wall, at heights in the upper half of the flight */
  if(e.mid){const fr=new Set();for(let k=1;k<=3;k++){const y=topY(n)+(ty-topY(n))*(.5+k*.12);for(let u=-.47;u<=.47;u+=.015){const h=cast(P(u,.9,y),new THREE.Vector3(-a,0,-b));if(!h||h.c!=='#cfc6b6')continue;fr.add(Math.round((a?(h.p.x-x0)*a:(h.p.z-z0)*b)*1000))}}
   const fs=[...fr].filter(v=>v>440).sort((p,q)=>p-q);if(fs.length>1&&fs[fs.length-1]-fs[0]>3)out.off.push([c.i,c.j,fs])}});
 return out};

// flights of steps whose footprints meet: window.__EV -> {ls, pairs:[[i,j,a,b,nw,op, i,j,a,b,nw,op, kind]]}  kind: 'over' (areas overlap), 'touch' (share an edge or a corner)
window.__EVL=function(){const T=window.__town,L=T.lay,C=L.C,BX=window.__BX,topY=BX.topY;
 const R=[];(BX.LSTAIR||[]).forEach(f=>{const {c,a,b}=f,n=C[c.i+a]?.[c.j+b];if(!n)return;const H=topY(c)-topY(n),ns=Math.max(4,Math.ceil(H/.04)),D=ns*.045,hw=.23+.035;
  const x0=c.i+.5,z0=c.j+.5;let r;if(a)r=[x0+a*.5,x0+a*(.5+D),z0-hw,z0+hw];else r=[x0-hw,x0+hw,z0+b*.5,z0+b*(.5+D)];
  const o=f.o||0;if(a){r[2]+=o;r[3]+=o}else{r[0]+=o;r[1]+=o}R.push({f,r:[Math.min(r[0],r[1]),Math.max(r[0],r[1]),r[2],r[3]],n})});
 const out={ls:R.length,pairs:[]},e=1e-6;
 for(let p=0;p<R.length;p++)for(let q=p+1;q<R.length;q++){const A=R[p].r,B=R[q].r;const ox=Math.min(A[1],B[1])-Math.max(A[0],B[0]),oz=Math.min(A[3],B[3])-Math.max(A[2],B[2]);
  if(ox<-e||oz<-e)continue;const k=ox>e&&oz>e?'over':'touch',F=x=>[x.f.c.i,x.f.c.j,x.f.a,x.f.b,x.f.nw?1:0,x.f.op?1:0];out.pairs.push([...F(R[p]),...F(R[q]),k,+Math.min(ox,oz).toFixed(3)])}
 return out};
window.__EV=function(j){return {d:window.__EVD(j),e:window.__EVE(j),l:window.__EVL(j)}};
