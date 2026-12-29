// node film.js app.html outDir tag n1 m1 n2 m2 [reduce] : build a two-name town through the app's own UI, freeze the reveal clock and shoot frames
// across the bridge fit (and checks: what is hidden before, cars and people on the bridge, the final scene against a no-reveal build)
const {chromium}=require('playwright');const fs=require('fs');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const [SRC,OUT,TAG,N1,M1,N2,M2,RED]=process.argv.slice(2);const H=SRC.replace(/\.html$/,'_h.html');
let h=fs.readFileSync(SRC,'utf8');const rep=(a,b)=>{if(h.split(a).length!==2)throw new Error('anchor '+a);h=h.replace(a,()=>b)};
rep("R3.rvTick=()=>{if(!RV)return;","R3.rvTick=()=>{if(!RV||window.__rvFreeze)return;");
rep("  R3.rvStop=()=>{","  window.__rvAt=t=>{if(RV){RV.t=t;move(RV.M,t)}};window.__rvDur=()=>DUR;window.__rvOn=()=>!!RV;window.__rvM=()=>RV&&RV.M;\n  R3.rvStop=()=>{");
rep("const controls=new OrbitControls(camera,cvs);","const controls=new OrbitControls(camera,cvs);window.__THREE=THREE;window.__scene=scene;window.__cam=camera;");
rep("B=new Map();anim=[];fade=[];","B=new Map();anim=[];fade=[];window.__world=world;");
rep("renderSaved();setMode('one');","renderSaved();setMode('one');window.__R3h=R3;window.__town=()=>town;");
fs.writeFileSync(H,h);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const errs=[];
 const p=await b.newPage({viewport:{width:900,height:640},deviceScaleFactor:+(process.env.DSF||1),reducedMotion:RED?'reduce':'no-preference'});p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
 await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
 await p.goto('file://'+H,{timeout:0,waitUntil:'domcontentloaded'});await p.waitForFunction(()=>window.__R3h&&window.__R3h.ready,null,{timeout:0});
 await p.evaluate(([n1,m1,n2,m2])=>{const $=i=>document.getElementById(i);for(let k=0;k<2;k++)$('op')?.click();window.__rvFreeze=true;$('m2').click();
   $('n1').value=n1;$('b1').value=`2000-${String(m1).padStart(2,'0')}-01`;$('n2').value=n2;$('b2').value=`2000-${String(m2).padStart(2,'0')}-01`;$('go').click()},[N1,+M1,N2,+M2]);
 await p.waitForFunction(()=>document.getElementById('mk').classList.contains('can'),null,{timeout:0,polling:500});
 await p.evaluate(()=>document.getElementById('mk').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,cancelable:true})));
 const info=await p.evaluate(()=>{const T=window.__town();return {name:T.name,two:T.two,time:T.time,season:T.season,lmA:T.A.lm.k,lmB:T.B&&T.B.lm.k,bridge:T.bridge}});console.log(TAG,JSON.stringify(info));
 await p.evaluate(()=>window.__R3h.spin&&window.__R3h.spin(false));await p.waitForTimeout(3000);const fig=await p.$('#fig');await p.evaluate(()=>document.getElementById('fig').scrollIntoView({block:'center'}));await p.waitForTimeout(1500);
 const shot=async f=>{await p.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))));await p.waitForTimeout(300);let bb=await fig.boundingBox();if(process.env.CROP){const c=await p.evaluate(()=>{const M=window.__rvM(),THREE=window.__THREE,cam=window.__cam,cv=document.querySelector('#stage canvas').getBoundingClientRect();if(window.__crop)return window.__crop;const T=window.__town(),C=T.lay.C,N=T.lay.N;let n=0,sx=0,sz=0;C.forEach(r=>r.forEach(c=>{if(c&&c.t==='bridge'){n++;sx+=c.i-N/2+.5;sz+=c.j-N/2+.5}}));const v=new THREE.Vector3(sx/n,.35,sz/n);v.applyMatrix4(window.__world.matrixWorld).project(cam);return window.__crop={x:cv.left+(v.x+1)/2*cv.width,y:cv.top+(1-v.y)/2*cv.height}});const W=+process.env.CROP,Hh=W*2/3;bb={x:c.x-W/2,y:c.y-Hh*.62,width:W,height:Hh}}await p.screenshot({path:f,clip:bb,timeout:0})};
 if(RED){await p.waitForTimeout(3000);await shot(OUT+'/'+TAG+'_reduce.png');console.log(TAG,'reduce rvOn',await p.evaluate(()=>window.__rvOn()),'errors',errs.length,errs.slice(0,3));await b.close();return}
 await p.waitForFunction(()=>window.__rvOn(),null,{timeout:0,polling:300});
 const D=await p.evaluate(()=>window.__rvDur());const BFD=await p.evaluate(()=>{const M=window.__rvM();return M.br.length});console.log(TAG,'DUR',D,'bridge groups',BFD);
 const ts=JSON.parse(process.env.TS||'[-1,0,0.3,0.7,1.1,1.45,1.6,2.0,2.2]');
 for(const dt of ts){await p.evaluate(t=>window.__rvAt(t),D+dt);
   const st=await p.evaluate(()=>{const cam0=window.__cam,M=window.__rvM(),W=window.__world,THREE=window.__THREE,T=window.__town(),C=T.lay.C,N=T.lay.N,cell=(x,z)=>C[Math.floor(x+N/2)]?.[Math.floor(z+N/2)];
     const onBr=[];W.traverse(o=>{if(!(o.userData.rvCar||o.userData.person))return;let vis=true;for(let q=o;q;q=q.parent)if(q.visible===false)vis=false;if(!vis||o.scale.x<.01)return;const P=o.getWorldPosition(new THREE.Vector3()),c=cell(P.x,P.z);if(c&&c.t==='bridge')onBr.push(o.userData.rvCar?'car':'person')});
     return {cam:[cam0.position.x,cam0.position.y,cam0.position.z].map(v=>+v.toFixed(2)),groups:M.br.filter(g=>g.pv.visible).length+'/'+M.br.length,shut:!!window.__R3h.brShut,onBr}});
   console.log(TAG,'t+'+dt,JSON.stringify(st));await shot(OUT+'/'+TAG+'_'+String(Math.round((dt+1)*100)).padStart(3,'0')+'.png')}
 // let the clock run to the end and check the scene came back
 await p.evaluate(()=>{window.__rvFreeze=false});await p.waitForFunction(()=>!window.__rvOn(),null,{timeout:0,polling:300});
 const fin=await p.evaluate(()=>{const W=window.__world;let n=0,hidden=0,piv=0;W.traverse(o=>{n++;if(o.name==='rvBridge'||o.name==='rvPivot')piv++});W.children.forEach(o=>{if(!o.visible)hidden++});return {n,hidden,piv,shut:!!window.__R3h.brShut}});
 console.log(TAG,'final',JSON.stringify(fin));await p.waitForTimeout(4000);await shot(OUT+'/'+TAG+'_final.png');
 console.log(TAG,'errors',errs.length,errs.slice(0,3).join(' | '));await b.close()})();
