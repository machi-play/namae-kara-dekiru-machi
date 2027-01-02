// node counts.js : draw calls (島全体 view, one frame, shadows included, motion reduced) and the wheel's meshes / triangles for every variant, by day / night / winter -> counts.json
const {open,D}=require('./lib.js');const fs=require('fs');
(async()=>{const {b,p,errs}=await open('',{width:1000,height:700},true);const rows=[];
  for(const [cd,cdn] of [['hiru','昼'],['yoru','夜'],['fuyu','冬']])for(const v of (process.env.VS?process.env.VS.split(",").map(Number):[0,1,2,3,4,5,6,7])){
    const r=await p.evaluate(async([cd,v])=>{__WGH.cd=cd;WG.v=v;__WGH.rebuild();await new Promise(r=>setTimeout(r,300));__WGH.focus('home');const c=[];for(let i=0;i<3;i++)c.push(__WGH.stats());const s=c[0];
      return {v,calls:Math.min(...c.map(x=>x.calls)),rtris:s.rtris,wMeshes:s.wMeshes,wTris:s.wTris,tris:s.tris}},[cd,v]);r.cd=cd;r.cdn=cdn;rows.push(r);console.log(JSON.stringify(r))}
  fs.writeFileSync(D+'counts.json',JSON.stringify({town:'輪',rows},null,1));console.log('pageerrors:',JSON.stringify(errs));await b.close()})();
