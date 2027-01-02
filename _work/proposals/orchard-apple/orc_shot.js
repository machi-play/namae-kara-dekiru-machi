// node orc_shot.js OUTDIR "v,s,t,view;..."  view=far|close|top
const {chromium}=require('playwright');
const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const OUT=process.argv[2],JOBS=process.argv[3].split(';').map(s=>s.split(',')),NAME=process.argv[4]||'';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:1100,height:760}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
for(const [v,s,t,view,fn] of JOBS){
 await p.goto(`file:///home/user/proposals/orchard-apple/index.html?v=${v}&s=${encodeURIComponent(s)}&t=${encodeURIComponent(t)}`+(NAME?`&n=${encodeURIComponent(NAME)}`:''));
 await p.waitForFunction(()=>window.__R3&&document.getElementById('mk')&&document.getElementById('mk').hidden&&window.__orcCells,null,{timeout:90000}).catch(e=>errs.push('wait '+e.message));
 await p.waitForTimeout(2500);
 await p.evaluate(()=>{document.activeElement&&document.activeElement.blur();scrollTo(0,0)});
 if(view==='close')await p.evaluate(()=>window.__R3.focusOrc());
 if(view==='close2')await p.evaluate(()=>window.__R3.focusOrc({d:1.8,el:.32,h:.12,az:-.4}));
 if(view==='cu')await p.evaluate(()=>{document.getElementById('ovp').open=false;window.__R3.focusOrc({d:2.6,el:.42,h:.12,az:-.35})});
 if(view==='top')await p.evaluate(()=>window.__R3.focusOrc({d:3.5,el:1.2}));
 if(view==='closep')await p.evaluate(()=>{document.getElementById('ovp').open=false;window.__R3.focusOrc()});
 if(view==='tree'||view==='tree2')await p.evaluate(vw=>{/* one tree up close: the trunk of a tree in the second orchard cell */document.getElementById('ovp').open=false;
   const {world,THREE,controls}=window.__R3.dbg(),C=window.__orcCells,cell=C[Math.min(2,C.length-1)],R=window.__orcRec.filter(o=>o.cell===cell&&typeof o.base==='number'&&['#7a5236','#6b5446'].includes(o.c));
   R.forEach(o=>o.g.computeBoundingBox());const tr=R.sort((a,b)=>(a.g.boundingBox.min.x+a.g.boundingBox.min.z)-(b.g.boundingBox.min.x+b.g.boundingBox.min.z))[0];if(!tr)return;
   world.updateMatrixWorld(true);const bb=tr.g.boundingBox,tp=world.localToWorld(new THREE.Vector3((bb.min.x+bb.max.x)/2,bb.min.y+.15,(bb.min.z+bb.max.z)/2)),sc=world.getWorldScale(new THREE.Vector3()).x;
   const d=(vw==='tree'?1.15:.75)*sc,az=Math.atan2(tp.x,tp.z)+(vw==='tree'?-.9:-.9),el=vw==='tree'?.5:.12;controls.minDistance=Math.min(controls.minDistance,d*.9);
   window.__R3.setPose({t:tp,p:new THREE.Vector3(tp.x+Math.sin(az)*Math.cos(el)*d,tp.y+Math.sin(el)*d,tp.z+Math.cos(az)*Math.cos(el)*d)})},view);
 if(view==='farp')await p.evaluate(()=>{document.getElementById('ovp').open=false});
 await p.waitForTimeout(1800);
 await p.locator('#fig').screenshot({path:`${OUT}/${fn||('v'+v+'_'+s+'_'+t+'_'+view)}.png`});
 const n=await p.evaluate(()=>window.__orcCells.length);console.log(v,s,t,view,'cells',n);}
console.log(errs.slice(0,5).join('\n'));await b.close()})();
