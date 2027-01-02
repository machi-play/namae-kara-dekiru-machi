const L=require('./lib.js');
(async()=>{const {b,p,errs}=await L.open(__dirname+'/lay_inst.html',{width:300,height:200});await p.waitForFunction(()=>window.__lay,null,{timeout:90000});
 const r=await p.evaluate(()=>{const K='春夏秋冬山川海空花月星雪風光美優香奈太郎一二大小明陽翔結愛真心希彩桜葵蓮湊悠陸樹健誠勇翼和平正直浜港波帆汐潮';let s=11;const R=()=>{s=(s*1103515245+12345)&0x7fffffff;return s/0x7fffffff};const out=[];let n0=0,de=0;
  const isW=c=>c.t==='sea'||c.t==='river'||c.t==='bridge',isRoad=q=>q&&(q.t==='road'||q.t==='bridge');
  for(let t=0;t<1500;t++){const n=K[Math.floor(R()*K.length)]+K[Math.floor(R()*K.length)],bd=`${1970+Math.floor(R()*50)}-${String(1+Math.floor(R()*12)).padStart(2,'0')}-${String(1+Math.floor(R()*28)).padStart(2,'0')}`;
   let Ly;try{Ly=window.__lay(n,bd)}catch(e){continue}n0++;const C=Ly.C;
   Ly.all.forEach(c=>{if(c.t!=='road')return;const dirs=c.dir==='i'?[[1,0],[-1,0]]:c.dir==='j'?[[0,1],[0,-1]]:[[1,0],[-1,0],[0,1],[0,-1]];
    dirs.forEach(([a,b])=>{const m=C[c.i+a]?.[c.j+b];if(!m||isRoad(m))return;if(c.dir==='x'&&!isW(m)&&m.e<=c.e)return;de++;if(c.dir==='x'||c.rail)out.push([n,bd,c.i,c.j,c.dir,!!c.rail,m.t,m.e-c.e])})})}
  return {n0,de,out:out.slice(0,30),nx:out.length}});
 console.log(JSON.stringify(r));console.log(errs.slice(0,3));await b.close()})();
