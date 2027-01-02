// node lay2.js app.html out.json : as lay.js, plus the lot uses and the cells a 名所's block (emptyblock's flood) takes beyond the lookout's site; makeTown + layout for many generated names (one and two people, varied months); keeps the 丘の上 towns
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const [SRC,OUT]=process.argv.slice(2);const INST=path.resolve(OUT).replace(/\.json$/,'_lay.html');
let h=fs.readFileSync(SRC,'utf8');const A="renderSaved();setMode('one');";if(h.split(A).length!==2)throw 'anchor';
h=h.replace(A,A+`window.__L=(m,n,b,n2,b2)=>{const t=makeTown(m,n,b,n2,b2);if(t.ter!=='丘の上')return null;const t0=performance.now();const L=layout(t);const ms=performance.now()-t0;
 const refs=new Map();L.all.forEach(c=>{if(c.o?.k==='lm'){const r=c.o.ref;if(!refs.has(r))refs.set(r,[]);refs.get(r).push(c)}});
 const R=[...refs].map(([r,cs])=>({k:r.lm,n:cs.length,S:r.S||2,lv:[...new Set(cs.map(c=>c.e))],road:cs.filter(c=>c.t==='road'||c.t==='bridge'||isW(c)||c.rail).length}));
 const cellsets=[...refs.values()].flat(),dup=cellsets.length-new Set(cellsets).size;
 const named=[t.A.lm.k].concat(t.two?[t.B.lm.k]:[],t.lm2?[t.lm2.k]:[]);
 const D4=[[1,0],[-1,0],[0,1],[0,-1]],uses={};L.all.forEach(c=>{if(c.use&&(c.use.k!=='gnd'||c.use.a))uses[c.use.k]=(uses[c.use.k]||0)+1});let lkB=null;{const st=L.all.filter(c=>c.o?.k==='lm'&&c.o.ref.lm==='lookout');if(st.length){const Z=new Set(st),q=[...st];for(let x=0;x<q.length;x++)D4.forEach(([a,b])=>{const o=L.C[q[x].i+a]?.[q[x].j+b];if(o&&!Z.has(o)&&(o.o?.k==='lm'||o.t!=='road'&&o.t!=='bridge'&&!isW(o)&&!o.rail&&!o.railCut&&o.e<=2)){Z.add(o);q.push(o)}});const X=[...Z].filter(c=>!st.includes(c));lkB={n:X.length,uses:X.filter(c=>c.use&&['gnd','park','hok','veg'].includes(c.use.k)&&(c.use.k!=='gnd'||c.use.a)).map(c=>c.use.k),lv:Math.min(...st.map(c=>c.e))}}}
 return {uses,lkB,m,n,b,n2,b2,two:!!t.two,name:t.name,named,lms:L.lms,R,dup,top:Math.max(...L.all.map(c=>isW(c)?0:c.e)),ms};};`);
fs.writeFileSync(INST,h);
const K='悠陽翔結愛真心希彩桜葵蓮湊樹健誠勇翼和平正直美奈子太郎花海川山星月雪光明優大小';const HC=['陸','野','原','坂','堤','塚','地','平','阪','壇','陵','阿','隅','隆','際','限','隣','域','境','均','場','堺','段','丘','岡','台','眺','望','景'];
let s=11;const Rn=()=>{s=(s*1103515245+12345)&0x7fffffff;return s/0x7fffffff};const pk=a=>a[Math.floor(Rn()*a.length)];
const dt=()=>`${1960+Math.floor(Rn()*60)}-${String(1+Math.floor(Rn()*12)).padStart(2,'0')}-${String(1+Math.floor(Rn()*28)).padStart(2,'0')}`;
const jobs=[];for(let i=0;i<420;i++){const two=i%3===0;const n=Rn()<.6?(Rn()<.5?pk(HC)+pk(K):pk(K)+pk(HC)):pk(K)+pk(K);jobs.push(two?['two',n,dt(),Rn()<.5?pk(K)+pk(HC):pk(K)+pk(K),dt()]:['one',n,dt()])}
['oka','riku','hill','view','okada','rikuto'].forEach(n=>jobs.push(['one',n,dt()]));
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:400,height:300}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));await p.goto('file://'+INST);await p.waitForFunction(()=>window.__L,null,{timeout:120000});
const out=[];for(const j of jobs){try{const r=await p.evaluate(j=>window.__L(...j),j);if(r)out.push(r)}catch(e){out.push({j,err:e.message})}}
fs.writeFileSync(OUT,JSON.stringify(out));console.log('ok',OUT,out.length,errs.slice(0,3));await b.close();fs.unlinkSync(INST)})();
