// node cells.js : the cells round the zoo path's notch in town 11 (冬真), v0 winter: type, height, dir, STAIRS-ish info
const {chromium}=require('playwright');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:600,height:400}});
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
 await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
 await p.goto('file:///home/user/proposals/winterpath/v3/dbgpage.html#v0');await p.waitForFunction(()=>window.__lgReady,null,{timeout:600000});
 const n0=await p.evaluate(()=>window.__lgBuilt||0);await p.evaluate(()=>window.__lgSet({town:11,v:0,scene:'冬',cam:'path'}));await p.waitForFunction(n=>(window.__lgBuilt||0)>n&&!window.__R3.busy,n0,{timeout:600000});
 const r=await p.evaluate(()=>{const T=window.__T(),L=T.lay,N=L.N,out=[];for(let i=0;i<N;i++)for(let j=0;j<N;j++){const c=L.C[i][j],x=i-N/2+.5,z=j-N/2+.5;if(Math.abs(x)<2.6&&z>-5.6&&z<-2)out.push([i,j,x,z,c.t,c.e,c.dir||'',c.o?.k||'',c.g0||''].join(' '))}return {N,out}});
 console.log(r.N);console.log(r.out.join('\n'));await b.close()})();
