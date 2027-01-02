// node deall.js inst.html jobs.json out.json [lo,hi lines of the dead-end block] : every dead end, parts touching its barrier/sign/kerb parts
const L=require('./lib.js');const fs=require('fs');const [HTML,JOBS,OUT,LR]=process.argv.slice(2);const jobs=JSON.parse(fs.readFileSync(JOBS,'utf8'));const [LO,HI]=(LR||'2657,2661').split(',').map(Number);
(async()=>{let o=null;const res=[];let k=0;
 const fresh=async()=>{if(o)await o.b.close();o=await L.open(HTML,{width:300,height:200});await o.p.waitForFunction(()=>window.__mk&&window.__THREE,null,{timeout:90000})};
 for(const j of jobs){if(k++%8===0)await fresh();o.errs.length=0;
  try{const r=await o.p.evaluate(([n,bd,op,LO,HI])=>{window.__DE=[];const info=window.__mk(n,bd,op);
   const lines=st=>[...st.matchAll(/\.html:(\d+):(\d+)/g)].map(x=>+x[1]);
   const parts=window.__PG.map(([g,c,st],i)=>{g.computeBoundingBox();const bb=g.boundingBox;const ls=lines(st);const de=ls.slice(0,4).find(l=>l>=LO&&l<=HI);return {i,bb:[bb.min.x,bb.min.y,bb.min.z,bb.max.x,bb.max.y,bb.max.z],ls:ls.slice(0,5),de,type:g.type,g}});
   const out=[];
   window.__DE.forEach(d=>{const own=parts.filter(q=>q.de&&Math.abs((q.bb[0]+q.bb[3])/2-d.fx)<.55&&Math.abs((q.bb[2]+q.bb[5])/2-d.fz)<.55&&q.bb[1]>=d.ty-.001&&q.bb[1]<d.ty+.4);
    const hits=[];own.forEach(a=>parts.forEach(b=>{if(b.de)return;const ov=[0,1,2].map(x=>Math.min(a.bb[x+3],b.bb[x+3])-Math.max(a.bb[x],b.bb[x]));if(ov.some(v=>v<=0.0005))return;
      // ground under the road: ignore boxes whose top is at/below ty (things standing on it)
      if(b.bb[4]<=d.ty+.0005)return;hits.push({a:a.de,b:b.ls.slice(0,3).join('>'),ov:ov.map(v=>+v.toFixed(4)),abb:a.bb.map(v=>+v.toFixed(3)),bbb:b.bb.map(v=>+v.toFixed(3))})}));
    out.push({...d,nown:own.length,hits})});
   return {info,out}},[j.n,j.b,j.o||{},LO,HI]);
   res.push({tag:j.tag,n:j.n,b:j.b,o:j.o,...r,errs:o.errs.slice()});console.log(j.tag,r.out.length,'dead ends; hits',r.out.map(d=>d.hits.length).join(','),o.errs.length?'ERR '+o.errs[0]:'')}
  catch(e){console.log(j.tag,'FAIL',e.message.slice(0,200));res.push({tag:j.tag,fail:e.message});await fresh()}}
 fs.writeFileSync(OUT,JSON.stringify(res));await o.b.close()})();
