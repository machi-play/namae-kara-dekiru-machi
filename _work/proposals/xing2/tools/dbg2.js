const L=require('./lib.js');(async()=>{const b=await L.launch();const p=await L.open(b,process.argv[2],{width:300,height:200});await p.evaluate(()=>{window.__simHold=1});
const r=await p.evaluate(()=>{window.__lms=[];window.__mk('旅人','2000-06-01',{lm:'station'});const W=window.__world;const arms=[];W.traverse(o=>{if(o.isGroup&&o.userData.e!==undefined)arms.push(o)});
 const o=[arms.map(a=>a.rotation.z.toFixed(2))];const anim=window.__getAnim();for(let t=200000;t<201000;t+=16){anim.forEach(f=>{try{f(t)}catch(e){}});if(t%160===0)o.push([t,arms.map(a=>a.rotation.z.toFixed(2)).join(),window.__R3?'':'' ])}
 return o});console.log(JSON.stringify(r));await b.close()})();
