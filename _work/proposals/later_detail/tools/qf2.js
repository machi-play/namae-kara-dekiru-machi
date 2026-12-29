// final QA harness. usage: node qf.js jobs.json OUTDIR   (env REDUCE=1 to freeze motion)
const {chromium}=require('playwright');const fs=require('fs');
const SP='/tmp/claude-0/s/053378638906/scratchpad/';const T3=SP+'t3/node_modules/three/';const QF=SP+'qa_final/',OUTH=SP+'flk66/';
let h=fs.readFileSync((process.env.APP||'').startsWith('/')?process.env.APP:QF+(process.env.APP||'app.html'),'utf8');
const rep=(a,b)=>{if(!h.includes(a)){console.error('MISSING',a.slice(0,60));return}h=h.replace(a,b)};
rep("const controls=new OrbitControls(camera,cvs);","const controls=new OrbitControls(camera,cvs);window.__THREE=THREE;window.__cam=camera;window.__ctl=controls;window.__scene=scene;window.__SRC=new WeakMap();window.__SRCR=new WeakMap();window.__stk=()=>{const st=(new Error().stack||'').split('\\n').slice(3,9).map(l=>{const m=l.match(/qf\\w*\\.html:(\\d+):/);return m?m[1]:''}).filter(Boolean);return [...new Set(st)].slice(0,3).join('<')};{const oa=THREE.Object3D.prototype.add;THREE.Object3D.prototype.add=function(...a){if(window.__trace){const st=(new Error().stack||'').split('\\n').slice(2,7).map(l=>{const m=l.match(/qf\\w*\\.html:(\\d+):/);return m?m[1]:''}).filter(Boolean);const s=[...new Set(st)].slice(0,3).join('<');for(const c of a)if(c&&c.isObject3D&&!window.__SRC.has(c))window.__SRC.set(c,s)}return oa.apply(this,a)}}");
rep("R3.reveal=done=>{R3.rvStop();","R3.reveal=done=>{R3.rvStop();window.__preRV&&window.__preRV();");
rep("B.set(k,b)}b.g.push(clean(g))};","B.set(k,b)}{const cg=clean(g);b.g.push(cg);if(window.__trace){(b.src=b.src||[]).push([(cg.index?cg.index.count:cg.attributes.position.count)/3,window.__stk()])}}};");
rep("const m=new THREE.Mesh(g,b.m);m.castShadow=b.cast","const m=new THREE.Mesh(g,b.m);if(b.src)window.__SRCR.set(m,b.src);m.castShadow=b.cast");
rep("powerPreference:'high-performance'})}","powerPreference:'high-performance'});window.__rd=renderer}");
rep('world=new THREE.Group();scene.add(world);','world=new THREE.Group();scene.add(world);window.__world=world;window.__getCOL=()=>COL;window.__DR=[];');
rep("      HOUSE:{const door=doorOf(c),ry=Math.atan2(door[0],door[1]),r=rng(o.ws);","      window.__DR.push({i:c.i,j:c.j,x:x0,y:ty,z:z0,d:doorOf(c),apt:!!o.apt,shop:!!o.shop,w:(o.a||.4)*2,dd:(o.b||.4)*2});HOUSE:{const door=doorOf(c),ry=Math.atan2(door[0],door[1]),r=rng(o.ws);");
rep("const im=new THREE.InstancedMesh(pt.g,e.tint&&pt.tint?tinted(pt.m,e.tint):pt.m,e.list.length);","const im=new THREE.InstancedMesh(pt.g,e.tint&&pt.tint?tinted(pt.m,e.tint):pt.m,e.list.length);im.userData.__k=e.k+'|'+e.tint;");
rep('town.lay=layout(town);const T=town;','town.lay=layout(town);const T=town;window.__town=town;');
rep("if(COL.length&&inBox(","if(!window.__free&&COL.length&&inBox(");
rep("dy=ty-controls.target.y;","dy=window.__free?0:ty-controls.target.y;");
rep("function landmark(k,x,y,z,fo={r:0,d:0},S=2){const face=fo.r;","function landmark(k,x,y,z,fo={r:0,d:0},S=2){const face=fo.r;(window.__lms=window.__lms||[]).push([k,x,y,z,face,S]);");
rep("renderSaved();setMode('one');\n","renderSaved();setMode('one');\nwindow.__R3=R3;window.__re2=(md,n1,m1,n2,m2,t)=>{window.__lms=[];window.__trace=true;const D=m=>'2000-'+String(m).padStart(2,'0')+'-01';town=makeTown(md,n1,D(m1),n2||'',n2?D(m2):'');if(window.__LMK){const e=[...LM,...LMX].find(l=>l.k===window.__LMK);if(e){town.A={...town.A,lm:e};town.lm2=null}}if(t){town.time=t;if(t==='夜'){town.fx.add('nocloud');town.fx.delete('rainbow')}}town.lay=layout(town);window.__town=town;apply(town);R3.build(town);window.__trace=false;return [town.name,town.season,town.time,town.ter,[...town.fx].join('/'),[...town.cv].join('/'),town.flk||'',(town.lay.lms||[]).join('/')].join(' ')};\n");
const HTML=(process.env.QFH||OUTH+'qf'+(process.env.TAG||'')+'.html');fs.writeFileSync(HTML,h);
const J=JSON.parse(fs.readFileSync(process.argv[2],'utf8')),OUT=process.argv[3];fs.mkdirSync(OUT,{recursive:true});
const LIB=fs.readFileSync(OUTH+'qflib.js','utf8');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:+(process.env.W||1000),height:+(process.env.H||700)},reducedMotion:process.env.REDUCE?'reduce':'no-preference'});
const errs=[],cons=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error'||m.type()==='warning')cons.push(m.type()+': '+m.text())});
await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
await p.goto('file://'+HTML+(process.env.HASH||''));await p.waitForTimeout(2500);await p.click('#m1',{noWaitAfter:true,timeout:180000});await p.fill('#n1','花');await p.selectOption('#b1m','4');await p.click('#go',{noWaitAfter:true});
await p.evaluate(()=>{document.activeElement.blur();scrollTo(0,0)});await p.waitForTimeout(6000);
await p.evaluate(()=>{const s=document.createElement('style');s.textContent='#mk,#done{display:none!important}';document.head.appendChild(s)});
await p.evaluate(LIB);
const canvas=p.locator('#stage canvas');
const raf=()=>p.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>requestAnimationFrame(r)))));
for(const job of J){
 const info=await p.evaluate(j=>{window.__LMK=j.lm||null;return window.__re2(j.mode||'one',j.n1,j.m1,j.n2,j.m2,j.time)},job);await p.waitForTimeout(job.wait||1800);
 console.log('JOB',job.tag,info);
 for(const st of (job.steps||[])){
  try{
  if(st.cop){const r=await p.evaluate(o=>window.__cop(o),st.cop);r.tag=job.tag;r.info=info;fs.writeFileSync(`${OUT}/${job.tag}_cop.json`,JSON.stringify(r));console.log('COP',job.tag,r.nT,'tris',r.draws,'draws',r.nHits,'hits',r.ms+'ms',JSON.stringify(r.skipped))}
  if(st.perf){await p.evaluate(()=>window.__fit&&0);const r=await p.evaluate(()=>window.__perf());console.log('PERF',job.tag,JSON.stringify(r))}
  if(st.ev){const r=await p.evaluate(st.ev);console.log('EV',job.tag,typeof r==='string'?r:JSON.stringify(r));if(st.save)fs.writeFileSync(`${OUT}/${job.tag}_${st.save}.json`,JSON.stringify(r))}
  if(st.shot){const v=st.shot;
   if(!v.keep)await p.evaluate(v=>{const ctl=window.__ctl,cam=window.__cam;ctl.minDistance=0;ctl.maxDistance=1e9;ctl.autoRotate=false;ctl.minPolarAngle=0;ctl.maxPolarAngle=Math.PI;ctl.enableDamping=false;window.__free=true;
     if(v.reset){window.__free=false;window.__R3.resetView();return}
     let t=v.t;if(v.js){const r=(new Function('return '+v.js))();if(!r)return;t=r.t;v=Object.assign({},v,r)}if(v.lm){const L=(window.__lms||[]).find(l=>l[0]===v.lm);if(L)t=[L[1],L[2]+(v.ty??.4),L[3]]}
     ctl.target.set(...t);if(v.p)cam.position.set(...v.p);else{const a=v.A||0,D=v.D||2,H=v.H??.6;cam.position.set(t[0]+Math.sin(a)*D,t[1]+D*H,t[2]+Math.cos(a)*D)}
     if(v.fov){cam.fov=v.fov;cam.updateProjectionMatrix()}ctl.update()},v);
   if(st.mark||st.markT){const sp=await p.evaluate(m=>{const v=m?new window.__THREE.Vector3(...m):window.__ctl.target.clone();v.project(window.__cam);const c=document.querySelector('#stage canvas').getBoundingClientRect();return [(v.x+1)/2*c.width,(1-v.y)/2*c.height]},st.mark);console.log('MARK',job.tag,st.name,JSON.stringify(sp.map(v=>+v.toFixed(1))))}
   await p.waitForTimeout(st.w||900);await raf();const f0=`${OUT}/${job.tag}_${st.name}.png`;await canvas.screenshot({path:f0});
   if(st.twice){await p.waitForTimeout(250);await canvas.screenshot({path:`${OUT}/${job.tag}_${st.name}_t250.png`})}
   if(st.rot){for(let k=1;k<=st.rot;k++){await p.evaluate(dg=>{const c=window.__cam,ctl=window.__ctl;c.position.sub(ctl.target).applyAxisAngle(new window.__THREE.Vector3(0,1,0),dg*Math.PI/180).add(ctl.target);ctl.update()},st.deg||0.05);await raf();await canvas.screenshot({path:`${OUT}/${job.tag}_${st.name}_r${k}.png`})}}
  }}catch(e){console.log('STEPERR',job.tag,e.message.slice(0,300))}}
}
console.log('PAGEERR',errs.length,errs.slice(0,8).join('\n'));console.log('CONSOLE',cons.length,[...new Set(cons)].slice(0,10).join('\n'));await b.close()})();
