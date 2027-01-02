// node qa.js html jobs.json out.json : build each town, run the anims over 0..TT s and measure the sea boats
const {chromium}=require('playwright');const fs=require('fs');const SP='/tmp/claude-0/s/053378638906/scratchpad/';const T3=SP+'t3/node_modules/three/';
const [HTML,JOBS,OUT]=process.argv.slice(2);const jobs=JSON.parse(fs.readFileSync(JOBS,'utf8'));const res=[];
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});let p=null,errs=[],k=0;
 const fresh=async()=>{if(p)await p.close().catch(()=>{});p=await b.newPage({viewport:{width:400,height:300}});p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
  await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
  await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
  await p.goto('file://'+HTML);await p.waitForFunction(()=>window.__THREE&&window.__mk&&window.__R3g,null,{timeout:120000})};
 for(const j of jobs){if(k++%4===0)await fresh();errs=[];
  try{const info=await p.evaluate(([n,bd,o])=>window.__mk(n,bd,o),[j.n,j.b,j.o||{}]);await p.waitForFunction(()=>!window.__R3g.busy,null,{timeout:600000,polling:200});
   const r=await p.evaluate(TT=>{const T=window.__town,L=T.lay,N=L.N,B=window.__boats,A=window.__getAnim(),land=L.all.filter(c=>c.t!=='sea').map(c=>[c.i-N/2+.5,c.j-N/2+.5]);
     const dl=(x,z)=>{let d=9;for(const [cx,cz] of land)d=Math.min(d,Math.hypot(Math.max(Math.abs(x-cx)-.5,0),Math.max(Math.abs(z-cz)-.5,0)));return d};
     const st=B.map(()=>({mv:0,minL:9,minRim:9,maxRoll:0,maxPitch:0,maxSide:0,lee:0,n:0,wrong:0}));let minPair=9,prev=null;const W=T.wind;
     for(let t=0;t<=TT;t+=250){A.forEach(f=>{try{f(t)}catch(e){}});const P=B.map(g=>({x:g.position.x,z:g.position.z,y:g.rotation.y,rx:g.rotation.x,rz:g.rotation.z,bo:g.children.find(c=>c.isGroup&&c.position.y>.1)?.rotation.y||0}));
      P.forEach((q,i)=>{const s=st[i],fx=Math.cos(q.y),fz=-Math.sin(q.y);for(const e of [-.25,0,.25]){const x=q.x+fx*e,z=q.z+fz*e;s.minL=Math.min(s.minL,dl(x,z));s.minRim=Math.min(s.minRim,N/2-Math.max(Math.abs(x),Math.abs(z)))}
        s.maxRoll=Math.max(s.maxRoll,Math.abs(q.rx));s.maxPitch=Math.max(s.maxPitch,Math.abs(q.rz));
        if(prev){const dx=q.x-prev[i].x,dz=q.z-prev[i].z,d=Math.hypot(dx,dz);if(d>1e-4){s.mv++;const side=Math.abs(Math.atan2(fx*dz-fz*dx,fx*dx+fz*dz));s.maxSide=Math.max(s.maxSide,side);
          const lw=Math.sign(-W[0]*fz*-1+0)||0;const s2=Math.sign(W[1]*fx-W[0]*fz);if(Math.abs(q.bo)>.3){s.n++;if(Math.sign(q.bo)!==s2)s.wrong++}}}});
      for(let a=0;a<P.length;a++)for(let c=a+1;c<P.length;c++){const d=Math.hypot(P[a].x-P[c].x,P[a].z-P[c].z);if(d<minPair){minPair=d;window.__mp=[t,a,c,P[a].x,P[a].z,P[c].x,P[c].z]}}prev=P}
     return {mp:window.__mp,pos0:B.map(g=>[+g.position.x.toFixed(2),+g.position.z.toFixed(2)]),nb:B.length,minPair:+minPair.toFixed(3),wind:W.map(v=>+v.toFixed(2)),whr:L.whr||null,boats:st.map(s=>({sail:s.mv>0,minL:+s.minL.toFixed(2),minRim:+s.minRim.toFixed(2),roll:+(s.maxRoll*57.3).toFixed(1),pitch:+(s.maxPitch*57.3).toFixed(1),side:+(s.maxSide*57.3).toFixed(1),boomWrong:s.n?+(s.wrong/s.n).toFixed(2):null}))}},j.TT||240000);
   res.push({tag:j.tag,name:info.name,time:info.time,cv:info.cv,N:info.N,...r,errs:errs.slice(0,3)});console.log(JSON.stringify(res[res.length-1]))}
  catch(e){console.log(j.tag,'FAIL',e.message.slice(0,300));res.push({tag:j.tag,fail:e.message.slice(0,200)});await fresh()}}
 fs.writeFileSync(OUT,JSON.stringify(res));await Promise.race([b.close(),new Promise(r=>setTimeout(r,5000))]);process.exit(0)})();
