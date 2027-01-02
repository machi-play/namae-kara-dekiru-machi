const {chromium}=require('playwright');const fs=require('fs');const SP='/tmp/claude-0/s/053378638906/scratchpad/';const T3=SP+'t3/node_modules/three/';
const [HTML,JOBS]=process.argv.slice(2);const jobs=JSON.parse(fs.readFileSync(JOBS,'utf8'));
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:400,height:300}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
 await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
 await p.goto('file://'+HTML);await p.waitForFunction(()=>window.__mk&&window.__THREE,null,{timeout:90000});let tot=0,withA=0;
 for(const j of jobs){const r=await p.evaluate(([n,bd,o])=>{window.__mk(n,bd,o);const L=window.__town.lay,br=L.all.filter(c=>c.t==='bridge'),r=br[0]&&br[0]._br;
   const why=[];if(r){const al=r.al,d=al?[1,0]:[0,1];const a=br.reduce((m,c)=>((al?c.i:c.j)<(al?m.i:m.j)?c:m));
    [[L.C[a.i-d[0]]?.[a.j-d[1]]],[L.C[a.i+d[0]*r.L]?.[a.j+d[1]*r.L]]].forEach(([q])=>why.push(q?[q.t,q.dir,q.o&&q.o.k,!!q.rail,q.e].join('/'):'none'))}
   return r?{L:r.L,A0:r.A0,A1:r.A1,why}:null},[j.n,j.b,j.o||{}]);tot++;if(r&&(r.A0||r.A1))withA++;console.log(j.n,j.b,JSON.stringify(r))}
 console.log('towns',tot,'with a ramp',withA,'errors',errs.length);await b.close()})();
