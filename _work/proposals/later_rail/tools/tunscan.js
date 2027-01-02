// node tunscan.js html towns.json : road tunnel portals with a retaining wall on a side neighbour of the portal's road cell (wall end next to the portal)
const L=require('./lib.js'),fs=require('fs');const [HTML,TOWNS]=process.argv.slice(2);const towns=JSON.parse(fs.readFileSync(TOWNS,'utf8'));
(async()=>{const b=await L.launch();let p=null,k=0;const out=[];
 for(const t of towns){const [n,bd,o]=Array.isArray(t)?[t[0],t[1],{}]:[t.n,t.b,t.o||{}];if(k++%10===0){if(p)await p.close();p=await L.open(b,HTML,{width:200,height:150});await p.evaluate(()=>{window.__simHold=1})}
  const r=await p.evaluate(([n,bd,o])=>{window.__mk(n,bd,o);const T=window.__town,C=T.lay.C,tunAt=window.__R3.tunAt,topY=window.__topY;const res=[];
   T.lay.all.forEach(c=>{if(c.t!=='road')return;[[1,0],[-1,0],[0,1],[0,-1]].forEach(([a,b])=>{if(!tunAt(c,a,b))return;const H=C[c.i+a]?.[c.j+b];if(!H||topY(H)<=topY(c)+.3)return;
     [[b,a],[-b,-a]].forEach(([u,v])=>{const S=C[c.i+u]?.[c.j+v];if(!S||S.t==='road'||S.t==='bridge'||S.t==='sea'||S.t==='river'||S.wet)return;if(topY(S)-topY(c)<.05)return;res.push({c:[c.i,c.j],d:[a,b],s:[u,v],dhS:+(topY(S)-topY(c)).toFixed(2),dhH:+(topY(H)-topY(c)).toFixed(2)})})})});return {n,bd,lm:T.A.lm&&T.A.lm.k,res}},[n,bd,o]);
  if(r.res.length)console.log(JSON.stringify(r));out.push(r)}
 await b.close()})();
