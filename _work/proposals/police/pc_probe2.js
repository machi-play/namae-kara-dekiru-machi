const {chromium}=require('playwright');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:1100,height:760}});
await p.addInitScript(()=>{window.__pcStop=true});
await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
for(const v of [1,3]){await p.goto('about:blank');await p.goto(`file:///home/user/proposals/police/index.html?t=${encodeURIComponent('夜')}&cam=back#v${v}`);
await p.waitForFunction(()=>window.__R3&&document.getElementById('mk').hidden&&window.__pcCarObj&&!window.__R3.busy,null,{timeout:120000});
for(const w of [0,400,1000,2500,4000]){await p.waitForTimeout(w?w-0:0);console.log(v,w,await p.evaluate(()=>{const {camera,controls,THREE}=window.__R3.dbg();const c=window.__pcCarObj.getWorldPosition(new THREE.Vector3());return [camera.position,controls.target,c].map(q=>[q.x,q.y,q.z].map(x=>x.toFixed(2)).join(',')).join(' | ')+' lock '+window.__pcLock}))}}
await b.close()})();
