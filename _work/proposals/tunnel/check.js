// check.js: per town x variant: page errors, draw calls / triangles (全体 view, plain render), coplanar scan of the new tunnel geometry against nearby meshes,
// two frames 250 ms apart with motion frozen, and a traffic sweep (90 s of simulated time) for vehicle parts inside solid ground / portal while visible.
const {chromium}=require('playwright');const fs=require('fs');const SP='/tmp/claude-0/s/053378638906/scratchpad/';
const TOWNS=(process.env.TOWNS||'滝台,花畑町,峠路').split(','),VS=(process.env.VS||'0,1,2,3,4').split(',').map(Number),CONDS=(process.env.CONDS||'春,昼').split(';');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const out=[];
for(const n of TOWNS)for(const cd of CONDS){const [s,t]=cd.split(',');const p=await b.newPage({viewport:{width:1000,height:700}});let first=true;
  const T3=SP+'t3/node_modules/three/';await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
  const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push('console:'+m.text())});
  await p.addInitScript(hk=>{window.__SCAN=1;window.__HK=hk},process.env.HK||'');
  await p.addInitScript(()=>{let a=20261209;Math.random=()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}});await p.goto(`file:///home/user/proposals/tunnel/index.html#v${VS[0]}&s=${s}&t=${t}&n=${encodeURIComponent(n)}`);await p.waitForFunction(()=>window.__R3&&window.__tunP&&window.__tunReal&&document.getElementById("stage").parentNode.id==="fig",null,{timeout:60000});await p.waitForFunction(()=>!window.__R3.rvBusy(),null,{timeout:120000});await p.waitForTimeout(2500);
  for(const v of VS){const errs0=errs.length;if(true){const b0=await p.evaluate(()=>window.__tunB);await p.evaluate(v=>{window.__T=null;window.__tunScan=[];document.querySelector(`[data-v="${v}"]`).click()},v);await p.waitForFunction(b0=>window.__tunB>b0,b0,{timeout:60000});await p.waitForTimeout(2500)}first=false;
  await p.evaluate(()=>{document.getElementById('tvp').open=false;const st=document.createElement('style');st.textContent='#done{display:none!important}';document.head.appendChild(st);window.__R3.tunView('all')});await p.waitForTimeout(600);
  const r=await p.evaluate(()=>{const {world,THREE,camera,renderer,scene}=__R3.dbg();
    /* draw calls and triangles: every visible mesh in the world (one draw each, before culling), and its triangles */const dc={calls:0,tris:0,sprites:0};world.traverse(o=>{let v=true;for(let q=o;q;q=q.parent)if(!q.visible)v=false;if(!v)return;if(o.isSprite){dc.sprites++;return}if(!o.isMesh||!o.geometry)return;const g=o.geometry,n=(g.index?g.index.count:g.attributes.position.count)/3;dc.calls+=Array.isArray(o.material)?Math.max(1,g.groups.length):1;dc.tris+=n*(o.isInstancedMesh?o.count:1)});
    /* coplanar scan */
    const NEW=[];(window.__tunScan||[]).forEach(e=>{const P=e.p,ix=e.ix,n=ix?ix.length/3:P.length/9;for(let t=0;t<n;t++){const q=[0,1,2].map(k=>{const i=ix?ix[t*3+k]:t*3+k;return new THREE.Vector3(P[i*3],P[i*3+1],P[i*3+2])});NEW.push({q,k:e.k})}});
    const bb=new THREE.Box3();NEW.forEach(o=>o.q.forEach(v=>bb.expandByPoint(v)));bb.expandByScalar(.03);
    const inv=new THREE.Matrix4().copy(world.matrixWorld).invert(),OLD=[];world.updateMatrixWorld(true);
    world.traverse(m=>{if(!m.isMesh||m.isInstancedMesh||!m.geometry||!m.visible)return;const g=m.geometry,P=g.attributes.position;if(!P)return;const M=new THREE.Matrix4().multiplyMatrices(inv,m.matrixWorld),ix=g.index,n=ix?ix.count/3:P.count/3;
      const gb=(g.boundingBox||(g.computeBoundingBox(),g.boundingBox)).clone().applyMatrix4(M);if(!gb.intersectsBox(bb))return;
      for(let t=0;t<n;t++){const q=[0,1,2].map(k=>new THREE.Vector3().fromBufferAttribute(P,ix?ix.getX(t*3+k):t*3+k).applyMatrix4(M));if(q.every(v=>!bb.containsPoint(v))){const tb=new THREE.Box3().setFromPoints(q);if(!tb.intersectsBox(bb))continue}OLD.push({q,k:m.material&&m.material.color?'#'+m.material.color.getHexString():'?'})}});
    const key=q=>q.map(v=>v.toArray().map(x=>x.toFixed(4)).join(',')).sort().join('|');const key3=q=>q.map(v=>v.toArray().map(x=>x.toFixed(3)).join(',')).sort().join('|');const newKeys=new Set(NEW.map(o=>key(o.q))),newK3=new Set(NEW.map(o=>key3(o.q)));/* an old triangle equal to a new one (to 1e-3) is that same new mesh seen in the world */
    const ALL=NEW.map(o=>({...o,nw:1})).concat(OLD.filter(o=>!newKeys.has(key(o.q))&&!newK3.has(key3(o.q))));
    const nrm=q=>new THREE.Vector3().subVectors(q[1],q[0]).cross(new THREE.Vector3().subVectors(q[2],q[0]));
    const clip=(poly,a,b)=>{/* keep the part of poly left of a->b */const o=[];for(let i=0;i<poly.length;i++){const P=poly[i],Q=poly[(i+1)%poly.length],s=(x)=>(b[0]-a[0])*(x[1]-a[1])-(b[1]-a[1])*(x[0]-a[0]),sp=s(P),sq=s(Q);if(sp>=0)o.push(P);if(sp*sq<0){const t=sp/(sp-sq);o.push([P[0]+(Q[0]-P[0])*t,P[1]+(Q[1]-P[1])*t])}}return o};
    const area=p=>{let A=0;for(let i=0;i<p.length;i++){const a=p[i],c=p[(i+1)%p.length];A+=a[0]*c[1]-c[0]*a[1]}return A/2};
    const COS=Math.cos(.5*Math.PI/180),EPS=5e-4;let hits=[],cnt={same:0,opp:0},hk={};
    ALL.forEach(o=>{const n=nrm(o.q);o.A=n.length()/2;o.n=n.normalize();o.b=new THREE.Box3().setFromPoints(o.q).expandByScalar(EPS)});
    NEW.forEach((A0,ia)=>{const A=ALL[ia];if(A.A<1e-9)return;for(let j=0;j<ALL.length;j++){if(j<=ia&&j<NEW.length)continue;const B=ALL[j];if(B.A<1e-9||!A.b.intersectsBox(B.b))continue;const d=A.n.dot(B.n);if(Math.abs(d)<COS)continue;
      if(B.q.some(v=>Math.abs(A.n.dot(new THREE.Vector3().subVectors(v,A.q[0])))>EPS))continue;
      const u=new THREE.Vector3().subVectors(A.q[1],A.q[0]).normalize(),w=new THREE.Vector3().crossVectors(A.n,u),pr=v=>{const r=new THREE.Vector3().subVectors(v,A.q[0]);return [r.dot(u),r.dot(w)]};
      let pa=A.q.map(pr),pb=B.q.map(pr);if(area(pa)<0)pa.reverse();if(area(pb)<0)pb.reverse();let poly=pb;for(let i=0;i<3&&poly.length;i++)poly=clip(poly,pa[i],pa[(i+1)%3]);const ov=poly.length>2?Math.abs(area(poly)):0;
      if(ov>1e-7){cnt[d>0?'same':'opp']++;const kk=(d>0?'S ':'O ')+A.k+'~'+B.k;hk[kk]=(hk[kk]||0)+1;if(d>0&&hits.length<10&&(!window.__HK||kk.includes(window.__HK)))hits.push({a:A.k,b:B.k,nw:!!B.nw,ov:+ov.toExponential(2),d:+d.toFixed(5),n:A.n.toArray().map(x=>+x.toFixed(3)),A:A.q.map(v=>v.toArray().map(x=>+x.toFixed(3))),B:B.q.map(v=>v.toArray().map(x=>+x.toFixed(3)))})}}});
    return {dc,P:(window.__tunP||[]).length,rail:!!window.__tunRail,scan:{newTris:NEW.length,nearTris:OLD.length,...cnt,byKind:hk,hits}}});
  /* frozen motion: two frames 250 ms apart */
  await p.evaluate(()=>{window.__T=123456;/* the app's snowfall drifts sideways every frame even on a frozen clock (index line ~4225, pre-existing): hide only those Points for the comparison */const {world}=__R3.dbg();window.__hidPts=[];world.traverse(o=>{if(o.isPoints&&o.visible){o.visible=false;window.__hidPts.push(o)}})});await p.waitForTimeout(400);const f1=await p.locator('#fig canvas').first().screenshot();await p.waitForTimeout(250);const f2=await p.locator('#fig canvas').first().screenshot();
  const same=Buffer.compare(f1,f2)===0;await p.evaluate(()=>{(window.__hidPts||[]).forEach(o=>o.visible=true)});
  /* traffic sweep: 90 s of simulated time, stepping every animation 40 ms at a time without drawing */
  const sw=await p.evaluate(()=>{const {world,THREE}=__R3.dbg(),anim=__R3.animRef?__R3.animRef():[],CARS=__R3.tunCars||[],P=window.__tunP||[];if(!CARS.length)return {cars:0};
    const lb=CARS.map(cs=>{const c=cs.car,p0=c.position.clone(),r0=c.rotation.clone();c.position.set(0,0,0);c.rotation.set(0,0,0);c.updateMatrixWorld(true);const B=new THREE.Box3(),inv=new THREE.Matrix4().copy(c.matrixWorld).invert();c.traverse(m=>{if(m.isMesh&&!m.isSprite){m.geometry.computeBoundingBox();B.union(m.geometry.boundingBox.clone().applyMatrix4(new THREE.Matrix4().multiplyMatrices(inv,m.matrixWorld)))}});c.position.copy(p0);c.rotation.copy(r0);return B});
    const viol=[],stat={steps:0,inBore:0,hidden:0,enter:0};let t=200000;const seenIn=new Set();
    /* exact test: every visible car's oriented box against every triangle of the tunnel geometry (portal, lining, lamps, carved soil, floor), strict and with .02 clearance */
    const TR=[];(window.__tunScan||[]).forEach(e=>{if(e.k.includes('@rail'))return;const P=e.p,ix=e.ix,n=ix?ix.length/3:P.length/9;for(let q=0;q<n;q++){const v=[0,1,2].map(k=>{const i=ix?ix[q*3+k]:q*3+k;return new THREE.Vector3(P[i*3],P[i*3+1],P[i*3+2])});TR.push({v,k:e.k,b:new THREE.Box3().setFromPoints(v)})}});
    const triBox=(v,h)=>{/* SAT: triangle (box-centred coordinates) against a box of half sizes h */const ax=[new THREE.Vector3(1,0,0),new THREE.Vector3(0,1,0),new THREE.Vector3(0,0,1)],e=[0,1,2].map(i=>new THREE.Vector3().subVectors(v[(i+1)%3],v[i]));
      const sep=L=>{if(L.lengthSq()<1e-14)return false;const p=v.map(x=>x.dot(L)),r=h.x*Math.abs(L.x)+h.y*Math.abs(L.y)+h.z*Math.abs(L.z);return Math.min(...p)>r||Math.max(...p)<-r};
      for(const a of ax)for(const ed of e)if(sep(new THREE.Vector3().crossVectors(a,ed)))return false;for(const a of ax)if(sep(a))return false;return !sep(new THREE.Vector3().crossVectors(e[0],e[1]))};
    const obb={strict:0,clear:0,ex:[]},inv=new THREE.Matrix4();
    for(let k=0;k<2250;k++){t+=40;anim.forEach(f=>{try{f(t)}catch(e){}});stat.steps++;
      CARS.forEach((cs,ci)=>{const c=cs.car;if(!c.visible){stat.hidden++;return}c.updateMatrix();const B=lb[ci];
        {inv.copy(c.matrix).invert();const wb=B.clone().expandByScalar(.03).applyMatrix4(c.matrix);for(const T of TR){if(!T.b.intersectsBox(wb))continue;const lv=T.v.map(x=>x.clone().applyMatrix4(inv));
          for(const [m,key] of [[0,'strict'],[.02,'clear']]){/* the clearance box grows sideways, forward and up, not down into the road it stands on */const bb=B.clone();bb.min.x-=m;bb.min.z-=m;bb.max.x+=m;bb.max.z+=m;bb.max.y+=m;const ctr=bb.getCenter(new THREE.Vector3()),h=bb.getSize(new THREE.Vector3()).multiplyScalar(.5);
            if(triBox(lv.map(x=>x.clone().sub(ctr)),h)){obb[key]++;if(obb.ex.length<6)obb.ex.push({key,car:ci,k:T.k,seg:cs.seg.kind||'',v:T.v.map(x=>x.toArray().map(y=>+y.toFixed(3)))});if(m===0)break}}}}
        for(let q=0;q<8;q++){const v=new THREE.Vector3(q&1?B.max.x:B.min.x,q&2?B.max.y:B.min.y,q&4?B.max.z:B.min.z).applyMatrix4(c.matrix);
          for(const pt of P){const dd=(v.x-pt.x)*pt.a+(v.z-pt.z)*pt.b,lat=(v.x-pt.x)*pt.b-(v.z-pt.z)*pt.a,y=v.y-pt.ty;if(Math.abs(lat)>.55||dd<-pt.D-.02||dd>1.05)continue;
            const r=pt.r-.006,hs=pt.hs,L=pt.thru?1:-pt.oB,arch=Math.abs(lat)<r?hs+Math.sqrt(r*r-lat*lat):-1;const inTube=Math.abs(lat)<r&&y<arch&&dd<=L;
            if(dd>0||dd>-pt.D){if(inTube){if(dd>0){stat.inBore++;seenIn.add(ci)}}else if(y<.6){viol.push({car:ci,dd:+dd.toFixed(3),lat:+lat.toFixed(3),y:+y.toFixed(3),seg:cs.seg.kind||''})}}}}})}
    return {cars:CARS.length,stat,carsEntered:seenIn.size,viol:viol.length,ex:viol.slice(0,5),obb,tris:TR.length}});
  const rec={n,v,cond:cd,errors:errs.length-errs0,errs:errs.slice(errs0,errs0+3),...r,frozenSame:same,sweep:sw};console.log(JSON.stringify(rec));out.push(rec)}
  await p.close()}
fs.writeFileSync(process.env.OUT||'/home/user/proposals/tunnel/check_out.json',JSON.stringify(out,null,1));await b.close()})();
