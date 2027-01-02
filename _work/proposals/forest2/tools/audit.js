// node audit.js app.html 'name|birth|opts-json;...'  -> per town: forest?, woods plots, bare holes the woods close round, plant crowns reaching over street/pavement/forecourt/rail cells
const {chromium}=require('playwright');const fs=require('fs');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const [SRC,LIST]=process.argv.slice(2);const INST=SRC.replace(/\.html$/,'_aud.html');
require('/tmp/claude-0/s/053378638906/scratchpad/lg33/q/tools/instr2.js')(SRC,INST);
{let h=fs.readFileSync(INST,'utf8');const A="  R3.spin=v=>{controls.autoRotate=v};";if(h.split(A).length!==2)throw new Error('anchor');h=h.replace(A,()=>A+"window.__R3g=R3;");fs.writeFileSync(INST,h)}
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:400,height:300}});const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('crash',()=>{console.log('CRASH');process.exit(3)});console.error('loading');
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
 await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));await p.goto('file://'+INST,{timeout:0,waitUntil:'domcontentloaded'});await p.waitForFunction(()=>window.__mk,null,{timeout:0,polling:1000});
 for(const it of LIST.split(';')){const [n,bd,oj]=it.split('|');const O=oj?JSON.parse(oj):{};
  console.error('town',n);const info=await p.evaluate(([n,bd,O])=>window.__mk(n,bd,O),[n,bd,O]);await p.waitForFunction(()=>window.__R3g&&!window.__R3g.busy,null,{timeout:0,polling:1000});
  const r=await p.evaluate(()=>{const T=window.__town,L=T.lay,C=L.C,N=L.N,THREE=window.__THREE;const forest=T.fx.has('forest');
    const wd=c=>c&&c.t==='grass'&&c.o?.k==='t';const woods=L.all.filter(wd).map(c=>c.i+','+c.j);
    const bare=c=>c.t==='grass'&&!c.o&&!c.use&&!c.uw&&!c.clear&&!c.fld&&!c.grv&&!c.pond&&!c.bsn&&!c.wet&&!c.rail&&!c.railCut&&!c.lkp&&!c.fallc&&!c.fore&&!c.fst&&!c.tana&&!c.sandFore;
    const holes=L.all.filter(c=>{if(!bare(c))return false;let w4=0,n4=0;for(const [a,b] of [[1,0],[-1,0],[0,1],[0,-1]]){const n=C[c.i+a]?.[c.j+b];if(!n)continue;n4++;if(wd(n))w4++}return w4>=3||(n4<4&&w4>=n4)}).map(c=>c.i+','+c.j);
    const pv=c=>c&&(c.t==='road'||c.t==='bridge'||c.t==='plaza'||!!c.rail);
    // plant instances: xz disc from geometry
    const over=[];let nPl=0;window.__scene.traverse(o=>{if(!o.isInstancedMesh||!o.userData.plant)return;const g=o.geometry,pa=g.attributes.position;let rm=0;for(let i=0;i<pa.count;i++)rm=Math.max(rm,Math.hypot(pa.getX(i),pa.getZ(i)));
      const M=new THREE.Matrix4(),P=new THREE.Vector3(),Q=new THREE.Quaternion(),S=new THREE.Vector3(),W=new THREE.Matrix4();
      for(let k=0;k<o.count;k++){o.getMatrixAt(k,M);W.multiplyMatrices(o.matrixWorld,M);W.decompose(P,Q,S);const r=rm*S.x,ci=Math.floor(P.x+N/2),cj=Math.floor(P.z+N/2),home=C[ci]?.[cj];if(!home||!wd(home))continue;nPl++;
        for(let a=-1;a<=1;a++)for(let b=-1;b<=1;b++){const n=C[ci+a]?.[cj+b];if(!pv(n))continue;const x0=ci+a-N/2,z0=cj+b-N/2,dx=Math.max(x0-P.x,0,P.x-(x0+1)),dz=Math.max(z0-P.z,0,P.z-(z0+1)),d=Math.hypot(dx,dz);if(d<r-.005)over.push([ci,cj,a,b,+(r-d).toFixed(3),o.name||'']) }}});
    const byPlot=new Set(over.map(v=>v[0]+','+v[1]));
    return {forest,N,woods,holes,nPl,over:over.length,overPlots:byPlot.size,maxOver:over.reduce((m,v)=>Math.max(m,v[4]),0),ex:over.slice(0,4)}});
  console.log(JSON.stringify({n,bd,O,season:info.season,ter:info.ter,...r,woods:r.woods.length,woodsList:undefined,holesN:r.holes.length,holes:r.holes.join(' ')}));
  fs.appendFileSync(SRC.replace(/\.html$/,'_woods.txt'),n+'|'+bd+'|'+JSON.stringify(O)+'\t'+r.woods.join(' ')+'\n');}
 console.log('errors',errs.length,errs.slice(0,3).join(' | '));await b.close()})();
