// node counts.js : draw calls (the 全体 view, one frame, shadows included) and the town's triangles for every style in the three test towns -> counts.json
const {open,D}=require('./lib.js');const fs=require('fs');
(async()=>{const {b,p,errs}=await open('',{width:1000,height:700});await p.emulateMedia({reducedMotion:'reduce'});/* nothing moves, so what is drawn does not change between builds */const towns=[];
  for(let t=0;t<3;t++){const r=await p.evaluate(async t=>{__WNH.tn=t;__WNH.cd='hiru';await __WNH.town();const rows=[];
      for(const v of [0,1,2,3,4]){WIN.v=v;__WNH.rebuild();await new Promise(r=>setTimeout(r,200));const c=[];for(let i=0;i<3;i++)c.push(__WNH.stats());const s=c[0];rows.push({v,calls:Math.min(...c.map(x=>x.calls)),tris:s.tris,meshes:s.meshes})}
      const s=__WNH.stats();return {name:__WNH.TOWNS[t][0],houses:s.houses,kinds:s.kinds,rows}},t);towns.push(r);console.log(JSON.stringify(r))}
  fs.writeFileSync(D+'counts.json',JSON.stringify({towns},null,1));console.log('pageerrors:',JSON.stringify(errs));await b.close()})();
