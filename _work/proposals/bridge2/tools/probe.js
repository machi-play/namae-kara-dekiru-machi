// node probe.js inst.html name birth season e s du dy dout px,py [px,py...] : what the pre-merge geometries are along the ray through each pixel of a jit.js close-up
const {chromium}=require('playwright');const SP='/tmp/claude-0/s/053378638906/scratchpad/';const T3=SP+'t3/node_modules/three/';
const [HTML,n,bd,season,E,S,DU,DY,DOUT,...PX]=process.argv.slice(2);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:700,height:500}});
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
 await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
 await p.goto('file://'+HTML);await p.waitForFunction(()=>window.__mk&&window.__THREE,null,{timeout:90000});
 await p.evaluate(([n,bd,o])=>{window.__PG=[];window.__mk(n,bd,o)},[n,bd,{season}]);await p.waitForTimeout(800);
 const out=await p.evaluate(([E,S,DU,DY,DOUT,PX])=>{const L=window.__town.lay,N=L.N,br=L.all.filter(c=>c.t==='bridge'),al=br[0].dir==='i',r=br[0]._br,THREE=window.__THREE,Wd=window.__world,c=window.__cam;
   const W=(u,y,o)=>Wd.localToWorld(new THREE.Vector3().set(al?r.s0+u:(br[0].i-N/2+.5)+o,y,al?(br[0].j-N/2+.5)+o:r.s0+u));
   c.aspect=1.4;c.fov=40;c.near=.02;c.updateProjectionMatrix();const U=E?r.L:0,ue=E?-1:1;c.position.copy(W(U+ue*DU,.27+DY,S*(.5+DOUT)));c.lookAt(W(U,.27,S*.5));c.updateMatrixWorld(true);
   const ms=(window.__PG||[]).map(([g,col,st,cell])=>{const m=new THREE.Mesh(g,new THREE.MeshBasicMaterial({side:THREE.DoubleSide}));m.userData={col,st,cell};return m});
   const inv=Wd.matrixWorld.clone().invert();const res=[];
   for(const s of PX){const [px,py]=s.split(',').map(Number);const rc=new THREE.Raycaster();rc.setFromCamera(new THREE.Vector2(px/350-1,1-py/250),c);rc.ray.applyMatrix4(inv);
    const h=[];for(const m of ms){const hs=rc.intersectObject(m,false);if(hs.length){const k=hs[0];const ln=(m.userData.st.match(/:(\d+):\d+\)?\n/g)||[]).map(x=>+x.split(':')[1]).filter(x=>x>1000&&x<9000).slice(0,3);h.push([+k.distance.toFixed(4),m.userData.col,m.userData.cell,ln.join('/'),k.face.normal.toArray().map(v=>+v.toFixed(2)).join(','),k.point.toArray().map(v=>+v.toFixed(3)).join(',')])}}
    h.sort((a,b)=>a[0]-b[0]);res.push([s,h.slice(0,5)])}return {L:r.L,s0:r.s0,al,res}},[+E,+S,+DU,+DY,+DOUT,PX]);
 console.log(JSON.stringify(out,null,0).replace(/\],\[/g,'],\n['));await b.close()})();
