// node near.js x0 x1 z0 z1 : triangles of every mesh in the town-frame box (town 11, v0 winter), grouped by mesh colour, with their extents
const {chromium}=require('playwright');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const [X0,X1,Z0,Z1,V]=process.argv.slice(2).map(Number);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:600,height:400}});
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
 await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
 await p.goto('file:///home/user/proposals/winterpath/v3/dbgpage.html#v0');await p.waitForFunction(()=>window.__lgReady,null,{timeout:600000});
 const n0=await p.evaluate(()=>window.__lgBuilt||0);await p.evaluate(v=>window.__lgSet({town:11,v,scene:'春',cam:'path'}),V||0);await p.waitForFunction(n=>(window.__lgBuilt||0)>n&&!window.__R3.busy,n0,{timeout:600000});
 const r=await p.evaluate(([X0,X1,Z0,Z1])=>{const {world,THREE}=window.__R3.dbg();world.updateMatrixWorld(true);const iw=world.matrixWorld.clone().invert(),G={},v=new THREE.Vector3();
   world.traverse(o=>{if(!o.isMesh||o.isInstancedMesh)return;const M=new THREE.Matrix4().multiplyMatrices(iw,o.matrixWorld),P=o.geometry.attributes.position,I=o.geometry.index,n=I?I.count:P.count;
     const col=[].concat(o.material)[0]?.color?.getHexString()||'?';
     for(let i=0;i<n;i+=3){const t=[0,1,2].map(k=>v.fromBufferAttribute(P,I?I.getX(i+k):i+k).applyMatrix4(M).toArray());const xs=t.map(q=>q[0]),zs=t.map(q=>q[2]),ys=t.map(q=>q[1]);
       if(Math.max(...xs)<X0||Math.min(...xs)>X1||Math.max(...zs)<Z0||Math.min(...zs)>Z1)continue;const g=G[col]||(G[col]={x0:1e9,x1:-1e9,y0:1e9,y1:-1e9,z0:1e9,z1:-1e9,n:0});
       g.x0=Math.min(g.x0,...xs.map(x=>Math.max(x,X0)));g.x1=Math.max(g.x1,...xs.map(x=>Math.min(x,X1)));g.z0=Math.min(g.z0,...zs.map(x=>Math.max(x,Z0)));g.z1=Math.max(g.z1,...zs.map(x=>Math.min(x,Z1)));g.y0=Math.min(g.y0,...ys);g.y1=Math.max(g.y1,...ys);g.n++}});
   return Object.entries(G).map(([c,g])=>[c,g.n,...['x0','x1','y0','y1','z0','z1'].map(k=>+g[k].toFixed(3))])},[X0,X1,Z0,Z1]);
 r.sort((a,b)=>a[4]-b[4]);console.log(r.map(x=>x.join(' ')).join('\n'));await b.close()})();
