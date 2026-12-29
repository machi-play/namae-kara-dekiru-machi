// node bb.js inst.html name birth season x y z r : bounding boxes of pre-merge geometries within r of a point (world-group coords)
const {chromium}=require('playwright');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const [HTML,n,bd,season,X,Y,Z,Rr]=process.argv.slice(2);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:400,height:300}});
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
 await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
 await p.goto('file://'+HTML);await p.waitForFunction(()=>window.__mk&&window.__THREE,null,{timeout:90000});
 await p.evaluate(([n,bd,o])=>{window.__PG=[];window.__mk(n,bd,o)},[n,bd,{season}]);await p.waitForTimeout(500);
 const out=await p.evaluate(([X,Y,Z,R])=>{const T=window.__THREE,pt=new T.Vector3(X,Y,Z),o=[];for(const [g,col,st,cell] of window.__PG){g.computeBoundingBox();const bb=g.boundingBox;if(bb.distanceToPoint(pt)>R)continue;const ln=(st.match(/:(\d+):\d+\)?\n/g)||[]).map(x=>+x.split(':')[1]).filter(x=>x>1000&&x<9000).slice(0,3);
   o.push([col,cell,ln.join('/'),[bb.min.x,bb.max.x].map(v=>v.toFixed(3)).join('..'),[bb.min.y,bb.max.y].map(v=>v.toFixed(3)).join('..'),[bb.min.z,bb.max.z].map(v=>v.toFixed(3)).join('..')].join(' '))}return o},[+X,+Y,+Z,+Rr]);
 console.log(out.join('\n'));await b.close()})();
