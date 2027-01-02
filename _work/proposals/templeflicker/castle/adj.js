const {chromium}=require('playwright');const fs=require('fs');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const J=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 for(const j of J){const p=await b.newPage({viewport:{width:400,height:300}});
  await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>r.fulfill({path:T3+r.request().url().split('three@0.160.0/')[1],contentType:'application/javascript'}));
  await p.goto('file://'+process.argv[3]);await p.waitForFunction(()=>window.__mk,null,{timeout:120000});
  await p.evaluate(j=>window.__mk(j.n,j.b,j.o),j);await p.waitForFunction(()=>(window.__lms||[]).length&&window.__BX,null,{timeout:600000});await p.waitForTimeout(3000);
  const r=await p.evaluate(()=>{const L=window.__lms.find(l=>l[0]==='castle');if(!L)return 'no castle';const {C,N}=window.__BX,[,x,,z]=L,i=Math.floor(x+N/2),k=Math.floor(z+N/2),o=[];
    for(let di=-1;di<=1;di++)for(let dk=-1;dk<=1;dk++){if(!di&&!dk)continue;const c=C[i+di]?.[k+dk];o.push((di+','+dk)+':'+(c?c.t:'-'))}return 'castle@'+i+','+k+' '+o.join(' ')});
  console.log(j.tag,r);await p.close()}
 await b.close()})();
