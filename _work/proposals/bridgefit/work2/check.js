// node check.js app.html n1 m1 n2 m2 : the same two-name town built twice through the app's UI, once with reduced motion (no reveal: the bridge is
// simply there) and once with the full reveal and bridge fit run to the end; the world's fingerprints (every object's place in the tree, type, visibility,
// geometry and material, instance matrices) must be equal, cars and their lamps left out. Also: while the reveal runs, no car on a bridge cell
const {chromium}=require('playwright');const fs=require('fs');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const [SRC,N1,M1,N2,M2]=process.argv.slice(2);const H=SRC.replace(/\.html$/,'_c.html');
let h=fs.readFileSync(SRC,'utf8');const rep=(a,b)=>{if(h.split(a).length!==2)throw new Error('anchor '+a);h=h.replace(a,()=>b)};
rep("  R3.rvStop=()=>{","  window.__rvOn=()=>!!RV||!!PRE;\n  R3.rvStop=()=>{");
rep("B=new Map();anim=[];fade=[];","B=new Map();anim=[];fade=[];window.__world=world;");
rep("renderSaved();setMode('one');","renderSaved();setMode('one');window.__R3h=R3;window.__town=()=>town;");
fs.writeFileSync(H,h);
const FP=()=>{const W=window.__world,out=[];const skip=o=>{for(let q=o;q;q=q.parent)if(q.userData.rvCar||q.userData.bird)return true;return false};
  const sum=a=>{let s=0;for(let i=0;i<a.length;i+=7)s+=a[i]*(1+(i%13));return +s.toFixed(3)};
  const walk=(o,path)=>{if(skip(o))return;const g=o.geometry,m=[].concat(o.material||[]);
    out.push([path,o.type,o.visible?1:0,g&&g.attributes.position?g.attributes.position.count:0,g&&g.attributes.position?sum(g.attributes.position.array):0,m.map(x=>x.type+(x.color?x.color.getHexString():'')).join(','),o.isInstancedMesh?sum(o.instanceMatrix.array):0,o.isInstancedMesh?o.count:0,o.userData.rvT?o.userData.rvT.length:0].join('|'));
    o.children.forEach((c,i)=>walk(c,path+'/'+i))};walk(W,'W');return out};
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const errs=[];
 const p=await b.newPage({viewport:{width:900,height:640},reducedMotion:'reduce'});p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
 await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
 await p.goto('file://'+H,{timeout:0,waitUntil:'domcontentloaded'});await p.waitForFunction(()=>window.__R3h&&window.__R3h.ready,null,{timeout:0});
 const build=async()=>{await p.evaluate(([n1,m1,n2,m2])=>{const $=i=>document.getElementById(i);for(let k=0;k<2;k++)$('op')?.click();$('m2').click();window.__badge=0;
     $('n1').value=n1;$('b1').value=`2000-${String(m1).padStart(2,'0')}-01`;$('n2').value=n2;$('b2').value=`2000-${String(m2).padStart(2,'0')}-01`;$('go').click()},[N1,+M1,N2,+M2]);
   await p.waitForFunction(()=>document.getElementById('mk').classList.contains('can'),null,{timeout:0,polling:500});
   await p.evaluate(()=>document.getElementById('mk').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,cancelable:true})));
   // the bridge stays clear of cars all through the reveal; the badge comes only once it is over
   let onBr=0,brShut=0,polls=0;for(;;){const r=await p.evaluate(()=>{const W=window.__world,T=window.__town(),C=T.lay.C,N=T.lay.N,THREE=W.position.constructor;let n=0;
       W.children.forEach(o=>{if(!o.userData.rvCar||!o.visible||o.scale.x<.01)return;const c=C[Math.floor(o.position.x+N/2)]?.[Math.floor(o.position.z+N/2)];if(c&&c.t==='bridge')n++});
       return {on:window.__rvOn(),n,shut:!!window.__R3h.brShut,badge:!document.getElementById('done').hidden}});
     polls++;if(r.shut){brShut++;onBr+=r.n}if(!r.on&&polls>1)break;await p.waitForTimeout(400)}
   await p.waitForTimeout(1500);return {polls,brShut,onBr}};
 const a=await build();const f0=await p.evaluate(FP);
 await p.emulateMedia({reducedMotion:'no-preference'});const c=await build();const f1=await p.evaluate(FP);
 let diff=0,live=0;const L=Math.max(f0.length,f1.length);const ex=[],lv=new Set();for(let i=0;i<L;i++)if(f0[i]!==f1[i]){const a=(f0[i]||'').split('|'),c=(f1[i]||'').split('|');
   /* a traffic signal's lamps change colour with the clock: a difference only in the material's colour of a small lamp mesh (same path, type, geometry) is counted apart */
   if(a.length===c.length&&a.every((x,k)=>k===5||x===c[k])&&a[5].replace(/[0-9a-f]{6}$/,'')===c[5].replace(/[0-9a-f]{6}$/,'')){live++;lv.add(a[0].split('/').slice(0,3).join('/'));continue}diff++;if(ex.length<5)ex.push([f0[i],f1[i]])}
 console.log(JSON.stringify({src:SRC.split('/').pop(),reduce:a,full:c,objects:[f0.length,f1.length],diff,live,liveAt:[...lv],ex,errors:errs.length,err:errs.slice(0,3)}));await b.close()})();
