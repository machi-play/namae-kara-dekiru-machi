// node check.js [hv,..] [months,..] [winter looks for 案1,..] [night 0/1] : runs __HT.check() for each variant in each season; prints failures and the key numbers
const {chromium}=require('playwright');
(async()=>{const hvs=(process.argv[2]||'0,1,2,3,4,5').split(',').map(Number),ms=(process.argv[3]||'4,7,10,1').split(',').map(Number),ws=(process.argv[4]||'0').split(',').map(Number),ni=process.argv[5]==='1';
  const b=await chromium.launch();const p=await b.newPage({viewport:{width:1000,height:800}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
  await p.goto(`file:///home/user/proposals/heart2/index.html?hv=${hvs[0]}&m=${ms[0]}`);
  await p.waitForFunction(()=>window.R3&&R3.lmG&&R3.lmG.heart&&document.getElementById('mk').hidden,null,{timeout:90000});
  for(const hv of hvs)for(const m of ms)for(const w of ws){const r=await p.evaluate(([hv,m,w,ni])=>{window.__HV=hv;window.__HW=w;__HT.NI=ni;__HT.rebuild(m);return __HT.check()},[hv,m,w,ni]);
    const bad=r.items.filter(i=>i.kind!=='bed').map(i=>`${i.name}:sd${i.sdMin}${i.dy!==undefined?' dy'+i.dy:''}${i.under!==undefined?' under'+i.under:''}`);
    console.log(`hv${hv} m${m} w${w}${ni?' night':''} ok=${r.ok} verts=${r.verts} upFaces=${r.upFaces} blobs=${r.blobs} blobMinGap=${r.blobMinGap}`);r.fail.forEach(f=>console.log('   FAIL '+f));(r.known||[]).forEach(f=>console.log('   known (surround, app code) '+f));if(process.env.V)console.log('   '+bad.join(' | '))}
  console.log('pageerrors:',JSON.stringify(errs));await b.close()})();
