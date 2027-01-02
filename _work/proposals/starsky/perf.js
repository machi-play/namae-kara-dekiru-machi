// node perf.js -> per variant: time to rebuild the town (ms, median of 3), number of star points, sky textures (size)
const {chromium}=require('playwright');
const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/',D='/home/user/proposals/starsky/';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:1000,height:760}});
  await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{r.fulfill({path:T3+r.request().url().split('three@0.160.0/')[1],contentType:'application/javascript'})});
  await p.goto(`file://${D}index.html?v=0&n=${encodeURIComponent('朔')}&m=8`);await p.waitForFunction(()=>window.__R3&&document.getElementById('mk').hidden&&window.__R3.dbg().world,null,{timeout:90000});
  for(const v of [0,1,5,2,3,4]){const r=await p.evaluate(v=>{window.__SV=v;const ts=[];for(let i=0;i<3;i++){const t=performance.now();window.__rebuild();ts.push(performance.now()-t)}ts.sort((a,b)=>a-b);
      const d=window.__R3.dbg().skyDome;let n=0;d.userData.pts.children.forEach(m=>n+=m.geometry.attributes.position.count);const im=d.material.map.image;return {v,buildMs:Math.round(ts[1]),points:n,mwTex:im.width+'x'+im.height}},v);console.log(JSON.stringify(r))}
  await b.close()})();
