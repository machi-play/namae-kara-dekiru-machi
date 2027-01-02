// node hash.js jobs.json page.html out.json   (env TIME=夜 overrides each job's time; WAIT ms after build)
// per town: geometry+colour hash of the whole world, mesh count, night window counters, console errors
const {chromium}=require('playwright');const fs=require('fs');
const SP='/tmp/claude-0/s/053378638906/scratchpad/';const T3=SP+'t3/node_modules/three/';
const jobs=JSON.parse(fs.readFileSync(process.argv[2],'utf8')),HTML=process.argv[3],OUT=process.argv[4];
const res=fs.existsSync(OUT)?JSON.parse(fs.readFileSync(OUT,'utf8')):{};
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
let p,errs=[];const fresh=async()=>{if(p)await p.close().catch(()=>{});p=await b.newPage({viewport:{width:600,height:450}});p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
 await p.goto('file://'+HTML);await p.waitForFunction(()=>window.__THREE&&window.__mk,null,{timeout:90000})};
let k=0;for(const j of jobs){if(res[j.tag])continue;if(k++%6===0)await fresh();errs=[];
 try{const o=Object.assign({},j.o||{});if(process.env.TIME)o.time=process.env.TIME;
  const info=await p.evaluate(([n,bd,o])=>window.__mk(n,bd,o),[j.n,j.b,o]);await p.waitForTimeout(+(process.env.WAIT||300));
  const r=await p.evaluate(()=>{const T=window.__THREE,v=new T.Vector3(),M=new T.Matrix4();let h1=0,h2=0,nm=0,off=0,lamp=0,win=0;const W=window.__world;W.updateMatrixWorld(true);
   const mix=(x)=>{h1=(Math.imul(h1^x,2654435761)+0x9e37)>>>0;h2=(h2+Math.imul(x,40503)+h1)>>>0};
   W.traverse(o=>{if(!o.isMesh)return;nm++;const ms=Array.isArray(o.material)?o.material:[o.material];ms.forEach(m=>{if(m&&m.color){const hx=m.color.getHex();mix(hx);if(hx===0x2f3640)off++;if(hx===0xffe2b0)(m.name==='lamp'?lamp++:win++)}});
    const pos=o.geometry&&o.geometry.attributes.position;if(!pos)return;const n=o.isInstancedMesh?o.count:1;for(let q=0;q<n;q++){M.copy(o.matrixWorld);if(o.isInstancedMesh){const I=new T.Matrix4();o.getMatrixAt(q,I);M.multiply(I)}
     const st=Math.max(1,Math.floor(pos.count/64));for(let i=0;i<pos.count;i+=st){v.fromBufferAttribute(pos,i).applyMatrix4(M);mix(Math.round(v.x*2000)|0);mix(Math.round(v.y*2000)|0);mix(Math.round(v.z*2000)|0)}}});
   return {hash:h1.toString(16)+h2.toString(16),nm,off,lamp,win}});
  res[j.tag]={...r,lm:info.lm,lm2:info.lm2,time:info.time,errs:errs.slice(0,3),nerr:errs.length};console.log(j.tag,JSON.stringify(res[j.tag]).slice(0,200));fs.writeFileSync(OUT,JSON.stringify(res))}
 catch(e){console.log(j.tag,'FAIL',e.message.slice(0,200));res[j.tag]={fail:e.message.slice(0,200)};fs.writeFileSync(OUT,JSON.stringify(res));await fresh()}}
await b.close()})();
