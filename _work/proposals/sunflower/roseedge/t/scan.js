// node scan.js html "name|date,name|date,..." : build each town; print garden lots, the way-in plots, errors, and garden/way-in parts outside their plot or sunk/floating
const {chromium}=require('playwright');const SP='/tmp/claude-0/s/053378638906/scratchpad/';const T3=SP+'t3/node_modules/three/';
const [HTML,LIST]=process.argv.slice(2);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});let p,errs=[],k=0;
const fresh=async()=>{if(p)await p.close();p=await b.newPage({viewport:{width:300,height:200}});p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
 await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));await p.route('https://fonts.gstatic.com/**',r=>r.fulfill({body:'',contentType:'font/woff2'}));
 await p.goto('file://'+HTML);await p.waitForFunction(()=>window.__mk&&window.__THREE,null,{timeout:120000})};
for(const nm of LIST.split(',')){if(k++%5===0)await fresh();errs=[];const [n,d]=nm.split('|');
 try{await p.evaluate(([n,d])=>{window.__r0=window.__mk(n,d,{})},[n,d]);await p.waitForFunction(()=>!window.__R3.busy,null,{timeout:300000});
  const r=await p.evaluate(()=>{const T=window.__town,L=T.lay,N=L.N;const bad=[],way=new Set();let parts=0;const G=L.all.filter(c=>c.gdn);
   (window.__PG||[]).forEach(([g,col,st,cell])=>{if(!/gdnDraw|pave/.test(st)||!cell)return;parts++;g.computeBoundingBox();const bb=g.boundingBox;
     // the plot the part belongs to: the one its middle lies in
     const cx0=0;const cx=(bb.min.x+bb.max.x)/2,cz=(bb.min.z+bb.max.z)/2,i=Math.floor(cx+N/2),j=Math.floor(cz+N/2),c=L.C[i]?.[j];if(!c)return;const x0=i-N/2,z0=j-N/2,ty=c.e*.3;
     if(!/gdnDraw/.test(st))way.add(i+','+j);if(/pave/.test(st)&&(bb.min.x<x0-.0015||bb.max.x>x0+1.0015||bb.min.z<z0-.0015||bb.max.z>z0+1.0015))bad.push(['out',i+','+j,col]);
     if(bb.min.y<ty-.03)bad.push(['deep',i+','+j,col,+(bb.min.y-ty).toFixed(3)])});
   const D4=[[1,0],[-1,0],[0,1],[0,-1]],gs=new Set(G.map(c=>c.i+','+c.j));
   return {season:T.season,gk:T.gk,gdn:G.map(c=>c.i+','+c.j+(D4.some(([a,b])=>L.C[c.i+a]?.[c.j+b]?.t==='road')?'R':'')),way:[...way],parts,nbad:bad.length,bad:bad.slice(0,4)}});
  console.log(nm,JSON.stringify(r),errs.length?'ERR '+errs[0].slice(0,200):'')}catch(e){console.log(nm,'FAIL',e.message.slice(0,200));await fresh()}}
await b.close()})();
