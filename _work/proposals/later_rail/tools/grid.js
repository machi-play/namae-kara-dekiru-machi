// node grid.js html towns.json : print each town's grid (type letter + level), rail cells '=' and the tunnel hill cell '#'
const L=require('./lib.js'),fs=require('fs');const [HTML,TOWNS]=process.argv.slice(2);const towns=JSON.parse(fs.readFileSync(TOWNS,'utf8'));
(async()=>{const b=await L.launch();const p=await L.open(b,HTML,{width:300,height:200});
 for(const [n,bd] of towns){const r=await p.evaluate(([n,bd])=>{const t=window.__layOnly(n,bd,'station');const L=t.lay,C=L.C,N=L.N;let ref=null;L.all.forEach(c=>{if(c.o?.k==='lm'&&c.o.ref.lm==='station')ref=c.o.ref});
   const rows=[];for(let j=0;j<N;j++){let s='';for(let i=0;i<N;i++){const c=C[i][j];let ch=c.t[0];if(c.o?.k==='lm')ch='S';else if(c.rail)ch='=';else if(c.o)ch=c.o.k[0].toUpperCase();s+=ch+(c.e)+' '}rows.push(s)}
   return {name:t.A&&t.A.lm&&t.A.lm.k,ter:t.ter,rows,rail:ref&&ref.rail?{r:ref.rail.r,neg:ref.rail.neg.cells.map(c=>[c.i,c.j,c.t,c.e]),ne:ref.rail.neg.end,pos:ref.rail.pos.cells.map(c=>[c.i,c.j,c.t,c.e]),pe:ref.rail.pos.end}:null,st:ref&&[ref.i0,ref.j0]}},[n,bd]);
  console.log(n,bd,r.ter,'station',JSON.stringify(r.st),JSON.stringify(r.rail));r.rows.forEach((s,j)=>console.log(String(j).padStart(2),s))}
 await b.close()})();
