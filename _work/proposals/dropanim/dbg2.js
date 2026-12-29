const {chromium}=require('playwright');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:900,height:640}});
await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
await p.goto('file:///home/user/proposals/dropanim/index.html#v1-s100-t2-pB');
for(let i=0;i<80;i++){await p.waitForTimeout(500);if(await p.evaluate(()=>window.__RVC&&window.__RVC.doneAt))break}
console.log(JSON.stringify(await p.evaluate(()=>{const W=__scene.children.find(o=>o.children&&o.children.some(c=>c.isInstancedMesh))||__scene;const out=[];__scene.traverse(o=>{if(o.isInstancedMesh)out.push([o.count,JSON.stringify(o.userData),o.material.color&&o.material.color.getHexString(),o.geometry.attributes.position.count,o.parent&&o.parent.type])});return out})));
await b.close()})();
