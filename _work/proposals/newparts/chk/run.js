// node chk/run.js file.html out.json '<state json>;<state json>...'   state: panel keys (C/B/A/D, town, time, season) + optional ms (sim time) and back
const L=require('../lib.js'),fs=require('fs');const SC=fs.readFileSync(__dirname+'/scan_inpage.js','utf8');
(async()=>{const [file,out,list]=process.argv.slice(2);const b=await L.launch();const st=list.split(';').map(s=>JSON.parse(s));const first=st[0];
  const keys=Object.keys(first).filter(k=>/^[A-D]$/.test(k));const p=await L.open(b,file,keys.map(k=>k+first[k]).join(''),{width:900,height:620});await p.addScriptTag({content:SC});
  const res=[];for(const s of st){const o={...s};delete o.ms;delete o.back;delete o.trainNew;await L.set(p,o);if(s.ms!=null)await L.sim(p,s.ms,s.back||20000);
    if(s.trainNew)await p.evaluate(()=>window.__npTrain.tr.traverse(m=>{if(m.isMesh&&!m.userData.np)m.userData.np=2}));const e0=p.errs.length,t0=Date.now();const r=await p.evaluate(()=>({chk:window.__npCheck(),cost:window.__npCost(),info:window.__npInfo}));r.state=s;r.errors=p.errs.length-e0;r.sec=(Date.now()-t0)/1000;res.push(r);
    console.log(JSON.stringify({s,new:r.chk.newTris,near:r.chk.nearTris,same:r.chk.coplanar.same,opp:r.chk.coplanar.opp,pierce:r.chk.pierce.n,pierceNN:r.chk.pierce.nn,float:r.chk.float.floating+'/'+r.chk.float.assemblies,cost:r.cost,info:r.info,err:r.errors}));
    if(r.chk.coplanar.same||r.chk.pierce.n||r.chk.pierce.nn||r.chk.float.floating)console.log('  detail',JSON.stringify({cop:r.chk.coplanar.byKind,ch:r.chk.coplanar.hits.slice(0,3),pie:r.chk.pierce.byKind,ph:r.chk.pierce.hits.slice(0,8),nn:r.chk.pierce.nnHits,fl:r.chk.float.ex}))}
  console.log('page errors total',p.errs.length,p.errs.slice(0,3));fs.writeFileSync(out,JSON.stringify(res,null,1));await b.close()})();
