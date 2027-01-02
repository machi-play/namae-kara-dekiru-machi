#!/usr/bin/env node
/* Finds parts of a built town that hover: not joined, through touching parts, to the ground.
   usage: NODE_PATH=$(npm root -g) node detect_floating.js --html APP.html --towns TOWNS.json --out OUT.json [--shard K/N] [--near .02] [--tol .0016] [--three DIR]
   TOWNS.json: [{"id":"park-spring","q":"友","m":5,"q2":null,"o":{"season":"冬","time":"夜","ter":…,"fx":[…],"nofx":[…],"cv":[…],"lm":"park","lm2":…,"flk":…}}, …]
     (q the name, m the birth month, o overrides as in the catalog's items.js)
   OUT.json: {"towns":[{"id",…,"stats":{…},"findings":[…],"near":[…]}]}
     finding: a group of touching parts with no path to the ground. gap = distance to the nearest other part (null: none within 0.25), gv the vector to it,
       sk = where in APP.html its parts are made ("line:col<caller<…"), cols its colours, ud the userData of its objects, dyn = moved by an animation, fx = see-through effect,
       lm / cell = the landmark or the lot it is on.
     near: two box-like parts that face each other across a small air gap (aggregated by where they are made).
   The app is instrumented in a temporary copy (exact-once anchors); nothing is written next to APP.html. */
const fs=require('fs'),path=require('path'),os=require('os'),{chromium}=require('playwright');
const A={};for(let i=2;i<process.argv.length;i+=2)A[process.argv[i].replace(/^--/,'')]=process.argv[i+1];
if(!A.html||!A.towns||!A.out){console.error('usage: detect_floating.js --html APP.html --towns TOWNS.json --out OUT.json [--shard K/N] [--near .02] [--tol .0016] [--three DIR]');process.exit(2)}
const T3=A.three||'/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
let t=fs.readFileSync(A.html,'utf8');
const rep=(a,b,opt)=>{const n=t.split(a).length-1;if(n!==1){if(opt)return;console.error('anchor x'+n+': '+a.slice(0,80));process.exit(1)}t=t.replace(a,()=>b)};
/* where each part is made: the call chain as line:col */
rep("THREE=await import('three');","THREE=await import('three');Error.stackTraceLimit=9;window.__SK={m:new Map(),l:[]};window.__sk=()=>{const s=new Error().stack.split('\\n').slice(2,9).map(x=>{const m=/:(\\d+):(\\d+)\\)?$/.exec(x);return m?m[1]+':'+m[2]:'?'}).join('<');let i=__SK.m.get(s);if(i==null){i=__SK.l.length;__SK.l.push(s);__SK.m.set(s,i)}return i};window.__M=class extends THREE.Mesh{constructor(...a){super(...a);this.type='Mesh';this.userData.__sk=__sk()}};");
t=t.split('new THREE.Mesh(').join('new __M(');
rep("b.g.push(clean(g));if(RVT)","b.g.push(clean(g));(b.sk||(b.sk=[]))[b.g.length-1]=__sk();if(RVT)");
rep("m.castShadow=b.cast;m.receiveShadow=b.recv;p.add(m)});B=new Map()};","{const t=new Uint32Array(g.attributes.position.count/3);let w=0;b.g.forEach((q,i)=>{const n=q.attributes.position.count/3;t.fill(b.sk[i],w,w+n);w+=n});m.userData.skT=t}m.castShadow=b.cast;m.receiveShadow=b.recv;p.add(m)});B=new Map()};");
rep("function landmark(k,x,y,z,fo={r:0,d:0},S=2){const face=fo.r;","function landmark(k,x,y,z,fo={r:0,d:0},S=2){const face=fo.r;R3.lms.push([k,x,y,z,face,S]);");
rep("R3.buildGen=function*(T){WT.yc=0;","R3.buildGen=function*(T){R3.lms=[];WT.yc=0;");
/* build a town at once (no letting-down) and hand out what the detector reads */
rep("R3.resetView=()=>{firstFit=true};","R3.resetView=()=>{firstFit=true};R3.det=T=>{R3.rvStop();const g=R3.buildGen(T);R3.busy=g;try{for(const _ of g);}finally{R3.busy=null}const now=performance.now();anim.forEach(f=>{try{f(now)}catch(e){}});window.__dw={world,THREE,T,lms:R3.lms,anim,camera,controls,scene,renderer,draw:()=>draw(performance.now())}};");
rep("renderSaved();setMode('one');\n","renderSaved();setMode('one');\nwindow.__detMk=it=>{const o=it.o||{},bd=it.bd||('2000-'+String(it.m||5).padStart(2,'0')+'-01');town=it.q2?makeTown('two',it.q,bd,it.q2,it.bd2||'2000-07-01'):makeTown('one',it.q,bd);if(o.ter)town.ter=o.ter;if(o.season)town.season=o.season;if(o.time)town.time=o.time;(o.fx||[]).forEach(f=>town.fx.add(f));(o.nofx||[]).forEach(f=>town.fx.delete(f));(o.cv||[]).forEach(f=>town.cv.add(f));if(o.lm){const e=[...LM,...LMX].find(l=>l.k===o.lm);town.A={...town.A,lm:e}}if('lm2' in o)town.lm2=o.lm2?[...LM,...LMX].find(l=>l.k===o.lm2):null;if('flk' in o)town.flk=o.flk;town.lay=layout(town);apply(town);R3.det(town);return {season:town.season,time:town.time,N:town.lay.N}};\n");
/* the opening and its demo town are not wanted here */
rep("}else play()};introPlay(IH);","}else play()};",1);rep("\nintroDemo();\n","\n",1);rep("{const W0=$('opw'),vp=$('op'),","if(0){const W0=$('opw'),vp=$('op'),",1);
const tmp=path.join(os.tmpdir(),'detect_floating_'+process.pid+'.html');fs.writeFileSync(tmp,t);
let towns=JSON.parse(fs.readFileSync(A.towns,'utf8'));if(A.shard){const [k,n]=A.shard.split('/').map(Number);towns=towns.filter((_,i)=>i%n===k)}
const opts={near:A.near==null?.02:+A.near,tol:A.tol?+A.tol:undefined};
(async()=>{const out={html:A.html,towns:[]},save=()=>fs.writeFileSync(A.out,JSON.stringify(out));let b=null,p=null;
  const open=async()=>{if(b)try{await b.close()}catch(e){}b=await chromium.launch();p=await b.newPage({viewport:{width:500,height:400}});p.on('pageerror',e=>console.log('PAGEERR',e.message.slice(0,200)));
    if(fs.existsSync(T3))await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>r.fulfill({path:T3+r.request().url().split('three@0.160.0/')[1],contentType:'application/javascript'}));
    await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));await p.goto('file://'+tmp);
    await p.waitForFunction("typeof __detMk==='function'&&typeof R3!=='undefined'&&!!R3.det",null,{timeout:400000});await p.addScriptTag({path:path.join(__dirname,'detect_page.js')})};
  try{await open();let k=0;for(const it of towns){const t0=Date.now();let r;
    for(let tryN=0;tryN<2;tryN++){try{r=await p.evaluate(([it,opts])=>{const info=window.__detMk(it);const r=window.__detect(opts);r.info=info;return r},[it,opts]);break}catch(e){r={err:String(e.message||e).slice(0,300)};console.log('ERR',it.id,r.err);try{await open()}catch(e2){}}}
    /* near misses by where the two parts are made */
    if(r.near){const M=new Map();r.near.forEach(n=>{const f=s=>(s||'').split('<').slice(0,3).join('<'),key=[f(n.a.sk),f(n.b.sk),n.ax,n.g.toFixed(3)].join('|');const e=M.get(key);if(e)e.n++;else M.set(key,Object.assign({n:1},n))});r.near=[...M.values()]}
    out.towns.push(Object.assign({},it,r));save();console.log(`${++k}/${towns.length} ${it.id} ${((Date.now()-t0)/1000).toFixed(1)}s`,r.stats?`tris ${r.stats.tris} isl ${r.stats.islands} ms ${r.stats.ms} findings ${r.findings.length} near ${r.near.length}`:'')}}
  finally{save();if(b)await b.close();fs.unlinkSync(tmp)}})();
