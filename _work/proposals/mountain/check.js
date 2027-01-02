// check.js: per town x season x variant: page errors, cost (draw calls / triangles of the whole world, and minus the no-mountain baseline),
// coplanar scan of the new mountain triangles against everything near them, objects' feet vs the ground (float / sink), holes (rays straight down over the mountain cells),
// and the layout (houses, landmarks, tunnels, flights) compared with variant 0.
const L=require('./lib.js');const fs=require('fs');
const TOWNS=(process.env.TOWNS||'嶺,峠路,山田').split(','),VS=(process.env.VS||'0,1a,1b,1c,1d,3a,3b,3c,4').split(','),SEAS=(process.env.SEAS||'夏,冬').split(',');
const OUT=process.env.OUT||'/home/user/proposals/mountain/check_out.json';
(async()=>{const b=await L.launch();const out=[];
for(const n of TOWNS){const p=await L.open(b,`v0&s=${SEAS[0]}&t=昼&n=${encodeURIComponent(n)}`,{width:900,height:620},()=>{window.__SCAN=1});
  await p.evaluate(()=>{document.getElementById('mvp').open=false;const st=document.createElement('style');st.textContent='#done{display:none!important}';document.head.appendChild(st)});
  const setV=async code=>{const v=+code[0],o=code[1]||'a',w=+(code[2]||1);const b0=await p.evaluate(()=>window.__mtB);await p.evaluate(([v,o,w])=>window.__mtSet(v,o,w),[v,o,w]);await p.waitForFunction(b0=>window.__mtB>b0,b0,{timeout:180000});await p.waitForTimeout(800)};
  const click=async sel=>{const b0=await p.evaluate(()=>window.__mtB);await p.evaluate(s=>document.querySelector(s).click(),sel);await p.waitForFunction(b0=>window.__mtB>b0,b0,{timeout:180000});await p.waitForTimeout(800)};
  const reb=async()=>{const b0=await p.evaluate(()=>window.__mtB);await p.evaluate(()=>window.__rebuild());await p.waitForFunction(b0=>window.__mtB>b0,b0,{timeout:180000});await p.waitForTimeout(500)};
  let curS=SEAS[0];
  for(const s of SEAS){if(s!==curS){await click(`[data-s="${s}"]`);curS=s}
    const stats=async()=>p.evaluate(()=>{const {world}=__R3.dbg();const dc={calls:0,tris:0};world.updateMatrixWorld(true);world.traverse(o=>{let v=true;for(let q=o;q;q=q.parent)if(!q.visible)v=false;if(!v||!o.isMesh||!o.geometry)return;const g=o.geometry,n=(g.index?g.index.count:g.attributes.position.count)/3;dc.calls+=1;dc.tris+=n*(o.isInstancedMesh?o.count:1)});
      /* the layout: houses, landmarks, roads, tunnel cells, flights */const lay=window.__layKey?window.__layKey():null;return {dc,lay}});
    /* baseline: no mountain cells drawn at all */
    await p.evaluate(()=>{window.__MNONE=1});await setV('0');const base=await stats();await p.evaluate(()=>{window.__MNONE=0});
    for(const v of VS){await setV(v);
      const errs0=p.errs.length;
      const r=await p.evaluate(()=>{const {world,THREE}=__R3.dbg();world.updateMatrixWorld(true);
        const dc={calls:0,tris:0};world.traverse(o=>{let v=true;for(let q=o;q;q=q.parent)if(!q.visible)v=false;if(!v||!o.isMesh||!o.geometry)return;const g=o.geometry,n=(g.index?g.index.count:g.attributes.position.count)/3;dc.calls+=1;dc.tris+=n*(o.isInstancedMesh?o.count:1)});
        const res={dc,lay:window.__layKey?window.__layKey():null,objs:(window.__mtObjs||[]).length,cells:(window.__mtCells||[]).length};
        /* feet */const S=window.__mtSurf;if(S){let fl=0,sk=0,flN=0,ex=[],bk={};(window.__mtObjs||[]).forEach(([x,z,y,r,k])=>{let mn=1e9,mx=-1e9;for(let q=0;q<=6;q++){const a=q*Math.PI/3,px=q?x+Math.cos(a)*r:x,pz=q?z+Math.sin(a)*r:z,h=S(px,pz);mn=Math.min(mn,h);mx=Math.max(mx,h)}
          const f=y-mn,s=mx-y;if(f>fl)fl=f;if(f>1e-4){flN++;if(ex.length<4)ex.push([x,z,y,k,f])}if(s>sk)sk=s;bk[k]=Math.max(bk[k]||0,+s.toFixed(3))});res.feet={maxFloat:+fl.toFixed(4),floating:flN,maxSink:+sk.toFixed(3),sinkByKind:bk,ex}}
        /* holes: rays straight down over every mountain cell (6 x 6 per cell) must stop on the ground or on something standing on it */
        {const rc=new THREE.Raycaster(),ms=[];world.traverse(m=>{if(m.isMesh&&m.visible&&!m.isInstancedMesh)ms.push(m)});let holes=0,tot=0;const ex=[];const Nn=window.__mtN;
          (window.__mtCells||[]).forEach(([i,j])=>{for(let a=0;a<6;a++)for(let b=0;b<6;b++){const x=i-Nn/2+(a+.5)/6,z=j-Nn/2+(b+.5)/6,o=world.localToWorld(new THREE.Vector3(x,20,z));rc.set(o,new THREE.Vector3(0,-1,0));const h=rc.intersectObjects(ms,false)[0];tot++;
            const yl=h?world.worldToLocal(h.point.clone()).y:-99,g=S?S(x,z):0;if(yl<g-.02){holes++;if(ex.length<4)ex.push([x,z,yl,g])}}});res.holes={rays:tot,holes,ex}}
        /* coplanar scan: the new triangles against every triangle near them (old and new) */
        const NEW=[];(window.__mtScan||[]).forEach(e=>{const P=e.p;for(let t=0;t<P.length/9;t++)NEW.push({q:[0,1,2].map(k=>new THREE.Vector3(P[t*9+k*3],P[t*9+k*3+1],P[t*9+k*3+2])),k:e.k,nw:1})});
        const OLD=[];if(NEW.length){const bb=new THREE.Box3();NEW.forEach(o=>o.q.forEach(v=>bb.expandByPoint(v)));bb.expandByScalar(.03);const inv=new THREE.Matrix4().copy(world.matrixWorld).invert();
          const CG=new Map(),ck=(x,y,z)=>Math.round(x*100)+','+Math.round(y*100)+','+Math.round(z*100),cen=q=>[(q[0].x+q[1].x+q[2].x)/3,(q[0].y+q[1].y+q[2].y)/3,(q[0].z+q[1].z+q[2].z)/3];
          NEW.forEach(o=>{const c=cen(o.q),k=ck(...c);let l=CG.get(k);if(!l){l=[];CG.set(k,l)}l.push(o)});
          const isNew=q=>{const c=cen(q),bx=Math.round(c[0]*100),by=Math.round(c[1]*100),bz=Math.round(c[2]*100);for(let a=-1;a<=1;a++)for(let b=-1;b<=1;b++)for(let d=-1;d<=1;d++){const l=CG.get((bx+a)+','+(by+b)+','+(bz+d));if(!l)continue;
            for(const o of l)if(q.every(v=>o.q.some(w=>w.distanceToSquared(v)<1e-6)))return true}return false};
          world.traverse(m=>{if(!m.isMesh||!m.geometry||!m.visible)return;const g=m.geometry,P=g.attributes.position;if(!P)return;const cnt=m.isInstancedMesh?m.count:1;
            for(let ii=0;ii<cnt;ii++){const M=new THREE.Matrix4().multiplyMatrices(inv,m.matrixWorld);if(m.isInstancedMesh){const im=new THREE.Matrix4();m.getMatrixAt(ii,im);M.multiply(im)}
              const gb=(g.boundingBox||(g.computeBoundingBox(),g.boundingBox)).clone().applyMatrix4(M);if(!gb.intersectsBox(bb))continue;const ix=g.index,n=ix?ix.count/3:P.count/3;
              for(let t=0;t<n;t++){const q=[0,1,2].map(k=>new THREE.Vector3().fromBufferAttribute(P,ix?ix.getX(t*3+k):t*3+k).applyMatrix4(M));const tb=new THREE.Box3().setFromPoints(q);if(!tb.intersectsBox(bb))continue;if(isNew(q))continue;OLD.push({q,k:m.material&&m.material.color?'#'+m.material.color.getHexString():'?'})}}})}
        const ALL=NEW.concat(OLD),COS=Math.cos(.5*Math.PI/180),EPS=2e-3;
        const nrm=q=>new THREE.Vector3().subVectors(q[1],q[0]).cross(new THREE.Vector3().subVectors(q[2],q[0]));
        const clip=(poly,a,b)=>{const o=[];for(let i=0;i<poly.length;i++){const P=poly[i],Q=poly[(i+1)%poly.length],s=x=>(b[0]-a[0])*(x[1]-a[1])-(b[1]-a[1])*(x[0]-a[0]),sp=s(P),sq=s(Q);if(sp>=0)o.push(P);if(sp*sq<0){const t=sp/(sp-sq);o.push([P[0]+(Q[0]-P[0])*t,P[1]+(Q[1]-P[1])*t])}}return o};
        const area=p=>{let A=0;for(let i=0;i<p.length;i++){const a=p[i],c=p[(i+1)%p.length];A+=a[0]*c[1]-c[0]*a[1]}return A/2};
        ALL.forEach(o=>{const n=nrm(o.q);o.A=n.length()/2;o.n=n.normalize();o.b=new THREE.Box3().setFromPoints(o.q).expandByScalar(EPS)});
        /* a grid over x,z for the candidates */const GS=.25,grid=new Map(),gk=(a,b)=>a+','+b;ALL.forEach((o,idx)=>{for(let a=Math.floor(o.b.min.x/GS);a<=Math.floor(o.b.max.x/GS);a++)for(let b=Math.floor(o.b.min.z/GS);b<=Math.floor(o.b.max.z/GS);b++){const k=gk(a,b);let l=grid.get(k);if(!l){l=[];grid.set(k,l)}l.push(idx)}});
        let cnt={same:0,opp:0},hits=[],hk={};
        for(let ia=0;ia<NEW.length;ia++){const A=ALL[ia];if(A.A<1e-9)continue;const seen=new Set();for(let a=Math.floor(A.b.min.x/GS);a<=Math.floor(A.b.max.x/GS);a++)for(let b=Math.floor(A.b.min.z/GS);b<=Math.floor(A.b.max.z/GS);b++)(grid.get(gk(a,b))||[]).forEach(j=>{if(seen.has(j))return;seen.add(j);
          if(j<=ia)return;const B=ALL[j];if(B.A<1e-9||!A.b.intersectsBox(B.b))return;const d=A.n.dot(B.n);if(Math.abs(d)<COS)return;if(B.q.some(v=>Math.abs(A.n.dot(new THREE.Vector3().subVectors(v,A.q[0])))>EPS))return;
          const u=new THREE.Vector3().subVectors(A.q[1],A.q[0]).normalize(),w=new THREE.Vector3().crossVectors(A.n,u),pr=v=>{const r=new THREE.Vector3().subVectors(v,A.q[0]);return [r.dot(u),r.dot(w)]};
          let pa=A.q.map(pr),pb=B.q.map(pr);if(area(pa)<0)pa.reverse();if(area(pb)<0)pb.reverse();let poly=pb;for(let i=0;i<3&&poly.length;i++)poly=clip(poly,pa[i],pa[(i+1)%3]);const ov=poly.length>2?Math.abs(area(poly)):0;
          if(ov>1e-7){cnt[d>0?'same':'opp']++;const kk=(d>0?'S ':'O ')+A.k+'~'+B.k;hk[kk]=(hk[kk]||0)+1;if(d>0&&hits.length<6)hits.push({a:A.k,b:B.k,nw:!!B.nw,ov:+ov.toExponential(2),A:A.q.map(v=>v.toArray().map(x=>+x.toFixed(3)))})}})}
        res.scan={newTris:NEW.length,nearTris:OLD.length,...cnt,byKind:hk,hits};return res});
      const rec={n,s,v,errors:p.errs.length-errs0,errs:p.errs.slice(errs0,errs0+3),base:base.dc,...r,cost:{calls:r.dc.calls-base.dc.calls,tris:r.dc.tris-base.dc.tris}};
      console.log(JSON.stringify({n,s,v,err:rec.errors,cost:rec.cost,dc:r.dc,feet:r.feet&&{f:r.feet.maxFloat,n:r.feet.floating,sink:r.feet.sinkByKind},holes:r.holes.holes,scan:{n:r.scan.newTris,same:r.scan.same,opp:r.scan.opp},layEq:null}));out.push(rec)}}
  console.log('page errors total',p.errs.length,p.errs.slice(0,3));await p.close()}
/* layout equal to variant 0 in every town/season */
out.forEach(r=>{const r0=out.find(q=>q.n===r.n&&q.s===r.s&&q.v==='0');r.layEq=r0?JSON.stringify(r0.lay)===JSON.stringify(r.lay):null});
console.log('layout equal:',out.map(r=>`${r.n}/${r.s}/v${r.v}:${r.layEq}`).join(' '));
fs.writeFileSync(OUT,JSON.stringify(out,null,1));await b.close()})();
