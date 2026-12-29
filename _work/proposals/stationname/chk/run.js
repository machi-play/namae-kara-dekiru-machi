// node chk/run.js 'v,town,time;...'  -> coplanar / pierce / float for the new parts
const L=require('./lib.js'),fs=require('fs');const SC=fs.readFileSync(__dirname+'/scan_inpage.js','utf8');
(async()=>{const b=await L.launch();const p=await L.open(b,'v1',{width:900,height:620},'?n=旅');await p.addScriptTag({content:SC});
 for(const s of process.argv[2].split(';')){const [v,town,time]=s.split(',');const e0=p.errs.length;await L.set(p,{v:+v,town,time});await L.sim(p,1500);
  const r=await p.evaluate(()=>window.__npCheck());
  console.log(s,JSON.stringify({new:r.newTris,same:r.coplanar.same,opp:r.coplanar.opp,pierce:r.pierce.n,pierceNN:r.pierce.nn,float:r.float.floating+'/'+r.float.assemblies,err:p.errs.length-e0}));
  if(r.coplanar.same||r.pierce.n||r.pierce.nn||r.float.floating)console.log('  detail',JSON.stringify({cop:r.coplanar.byKind,pie:r.pierce.byKind,ph:(r.pierce.hits||[]).slice(0,4),nn:(r.pierce.nnHits||[]).slice(0,4),fl:r.float.ex,hits:(r.coplanar.hits||[]).slice(0,6)}).slice(0,1500))}
 console.log('errors',p.errs);await b.close()})();
