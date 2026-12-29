const {chromium}=require('playwright');
const SP='/tmp/claude-0/s/053378638906/scratchpad/';const T3=SP+'t3/node_modules/three/';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:600,height:400}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
await p.goto('file:///home/user/proposals/dropanim/index.html?v=0&t=3');
for(let i=0;i<80;i++){await p.waitForTimeout(500);if(await p.evaluate(()=>window.__RVC&&window.__RVC.doneAt))break}
const st=()=>p.evaluate(()=>{let n=0;__scene.traverse(()=>n++);const m=__ren.info.memory;return {objs:n,kids:__world.children.length,geo:m.geometries,prog:__ren.info.programs.length,sm:__ren.shadowMap.autoUpdate}});
console.log('start',JSON.stringify(await st()));
for(let r=0;r<2;r++)for(let v=0;v<6;v++){await p.evaluate(v=>{__RVC.v=v;__RVC.speed=4},v);await p.evaluate(()=>new Promise(res=>__R3.reveal(res)));await p.waitForTimeout(200);console.log(r,v,JSON.stringify(await st()))}
console.log('ERR',errs);await b.close()})();
