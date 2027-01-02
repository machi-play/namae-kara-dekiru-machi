const L=require('./lib.js');(async()=>{const b=await L.launch();const p=await L.open(b,process.argv[2],{width:300,height:200});
const r=await p.evaluate(()=>{window.__lms=[];window.__mk('旅','2000-07-01',{lm:'station'});const st=window.__lms.find(l=>l[0]==='station');const W=window.__world;
 const gs=[];W.traverse(o=>{if(o.isGroup&&o.userData.S)gs.push([o.parent===W,o.position.toArray(),o.rotation.y])});return {st,gs,lms:window.__lms}});console.log(JSON.stringify(r));await b.close()})();
