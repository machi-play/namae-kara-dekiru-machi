// node orc_flicker.js OUTDIR : per variant x season x time, the orchard close view: two frames 250 ms apart (R3.still on, so only the app's own live animations run),
// saved as OUTDIR/f_v_s_t_{a,b}.png with the orchard's screen box in OUTDIR/boxes.json; orc_flicker.py then counts the differing pixels inside that box
const {chromium}=require('playwright');const fs=require('fs');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const OUT=process.argv[2],VS=(process.env.VS||'0,5,7,8,9').split(','),SS=(process.env.SS||'春,夏,秋,冬').split(','),TS=(process.env.TS||'昼,夜').split(',');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:1100,height:760}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));const boxes={};
await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
for(const v of VS)for(const s of SS)for(const t of TS){
 await p.goto(`file:///home/user/proposals/orchard-apple/index.html?v=${v}&s=${encodeURIComponent(s)}&t=${encodeURIComponent(t)}`);
 await p.waitForFunction(()=>window.__R3&&document.getElementById('mk').hidden&&window.__orcCells,null,{timeout:90000});await p.waitForTimeout(2500);
 const bx=await p.evaluate(()=>{document.getElementById('ovp').open=false;window.__R3.focusOrc();window.__R3.still=true;window.__R3.spin(false);
   const {world,THREE,camera}=window.__R3.dbg();world.updateMatrixWorld(true);camera.updateMatrixWorld();const fig=document.getElementById('fig').getBoundingClientRect(),cv=document.querySelector('#fig canvas').getBoundingClientRect();
   let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;window.__orcCells.forEach(c=>{for(const dx of [-.5,.5])for(const dz of [-.5,.5])for(const dy of [0,.35]){const v=world.localToWorld(new THREE.Vector3(c[0]+dx,c[2]+dy,c[1]+dz)).project(camera);
     const X=cv.left-fig.left+(v.x+1)/2*cv.width,Y=cv.top-fig.top+(1-v.y)/2*cv.height;x0=Math.min(x0,X);x1=Math.max(x1,X);y0=Math.min(y0,Y);y1=Math.max(y1,Y)}});
   return [Math.max(0,x0),Math.max(0,y0),Math.min(fig.width,x1),Math.min(fig.height,y1)].map(Math.round)});
 await p.waitForTimeout(1500);const k=`${v}_${s}_${t}`;boxes[k]=bx;
 await p.locator('#fig').screenshot({path:`${OUT}/f_${k}_a.png`});await p.waitForTimeout(250);await p.locator('#fig').screenshot({path:`${OUT}/f_${k}_b.png`});console.log(k,bx.join(','))}
fs.writeFileSync(OUT+'/boxes.json',JSON.stringify(boxes));console.log('errs',errs.length,errs.slice(0,5).join('\n'));await b.close()})();
