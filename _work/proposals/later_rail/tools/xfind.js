const L=require('./lib.js');const [HTML]=process.argv.slice(2);
(async()=>{const b=await L.launch();const p=await L.open(b,HTML,{width:200,height:150});
 const r=await p.evaluate(()=>{const K='駅旅鉄道橋川山坂海港春夏秋冬花光美優陽翔愛真心希彩桜葵蓮湊悠陸樹健誠勇翼和平正直';const out=[];let s=11;const R=()=>{s=(s*1103515245+12345)&0x7fffffff;return s/0x7fffffff};
  for(let t=0;t<3000&&out.length<20;t++){const n=K[Math.floor(R()*K.length)]+K[Math.floor(R()*K.length)],bd=`20${String(Math.floor(R()*20)).padStart(2,'0')}-${String(1+Math.floor(R()*12)).padStart(2,'0')}-01`;
   try{const T=window.__layOnly(n,bd,'station');let ref;T.lay.all.forEach(c=>{if(c.o?.k==='lm'&&c.o.ref.lm==='station')ref=c.o.ref});const R=ref&&ref.rail;if(R&&[R.neg,R.pos].some(q=>(q.end==='edge'||q.end==='tunnel')&&q.cells.some(c=>c.t==='road')))out.push([n,bd])}catch(e){}}return out});
 console.log(JSON.stringify(r));await b.close()})();
