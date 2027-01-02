// node audit.js inst.html names.json out.json [variants]
const L=require('./lib.js');const fs=require('fs');const path=require('path');
(async()=>{const [file,nf,of,vs]=process.argv.slice(2);const names=JSON.parse(fs.readFileSync(nf));const V=(vs||'0,1,2,3,4,5').split(',').map(Number);
const b=await L.launch();const c=await L.ctx(b);let p=null,n=0;const out=[];
const fresh=async()=>{if(p)await p.close();p=await L.page(c,path.resolve(file),'#v0');for(const f of ['audit_inpage.js','copl_inpage.js','walk_inpage.js'])await p.addScriptTag({path:path.join(__dirname,f)});await p.evaluate(()=>{window.__simHold=true})};
for(const t of names){for(const v of V){if(!p||n++%10===0)await fresh();const e0=p.errs.length;
 try{const ti=await p.evaluate(t=>{const T=window.__SFCFG.towns;let i=T.findIndex(x=>x[0]===t.n&&x[1]===t.b);if(i<0){T.push([t.n,t.b,t.n]);i=T.length-1}return i},t);
  await L.set(p,{v,t:ti,time:t.time||'昼',season:t.season||'夏',cam:'front'});await p.waitForTimeout(300);
  const r=await p.evaluate(([v,t])=>{const a=window.__AUD({});if(a.nost)return a;const info=a.info;
   const cp=window.__COPL(info,[-.7,.7,-.1,.8,-.3,1.1]);
   const dz=v===4?[.575,.60]:[.485,.515];const goals={door:[-.1,.1,dz[0],dz[1],.06]};
   const w1=window.__WALK(info,{x0:-.6,x1:.6,z0:.4,z1:1.05,step:.01,starts:[[0,.92],[-.3,.92],[.3,.92]],goals});
   const w2=window.__WALK(info,{x0:-.6,x1:.6,z0:.4,z1:1.05,step:.01,maxStep:.016,starts:[[0,.92],[-.3,.92],[.3,.92]],goals});
   const ri=window.__renderer.info.render;
   return {...a,copl:cp.pairs,walk:w1.reach.door,walkBF:w2.reach.door,ws:[w1.start,w2.start],fit:window.__sfFit.slice(),name:window.__sfName,calls:ri.calls,rtris:ri.triangles}},[v,t]);
  const h1=await p.evaluate(()=>window.__HL());await p.waitForTimeout(700);const h2=await p.evaluate(()=>window.__HL());r.HL=null;r.static=h1.map((h,i)=>h===h2[i]?h:0);r.nAnim=h1.filter((h,i)=>h!==h2[i]).length;
  r.errs=p.errs.slice(e0);out.push({t,v,r});
  console.log(t.n,t.time||'',v,JSON.stringify({h:r.hash,nOut:r.nOut,tris:r.gTris,mesh:r.gMesh,copl:r.copl&&r.copl.filter(x=>x.ga||x.gb).length,fl:r.floating&&r.floating.length,pi:r.pierce&&r.pierce.length,walk:r.walk,bf:r.walkBF,fitBad:r.fit&&r.fit.filter(f=>!f.ok).length,errs:r.errs.length,nost:r.nost}))}
 catch(e){out.push({t,v,err:e.message});console.log('ERR',t.n,v,e.message);p=null;n=0}}
 fs.writeFileSync(of,JSON.stringify(out))}
await b.close()})();
