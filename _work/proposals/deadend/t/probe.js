// node probe.js inst.html name bday : dead ends + nearby part bboxes
const L=require('./lib.js');const [HTML,n,bd]=process.argv.slice(2);
(async()=>{const {b,p,errs}=await L.open(HTML);await p.waitForFunction(()=>window.__mk&&window.__THREE,null,{timeout:90000});
 const r=await p.evaluate(([n,bd])=>{window.__DE=[];const info=window.__mk(n,bd,{});const T=window.__THREE;
  const line=st=>{const m=[...st.matchAll(/inst0?\w*\.html:(\d+):(\d+)/g)].map(x=>+x[1]);return m.slice(0,6).join('>')};
  const parts=window.__PG.map(([g,c,st])=>{g.computeBoundingBox();const bb=g.boundingBox;return {bb:[bb.min.x,bb.min.y,bb.min.z,bb.max.x,bb.max.y,bb.max.z],st:line(st)}});
  return {info,de:window.__DE,parts:null,near:window.__DE.map(d=>parts.filter(q=>q.bb[3]>d.fx-.7&&q.bb[0]<d.fx+.7&&q.bb[5]>d.fz-.7&&q.bb[2]<d.fz+.7&&q.bb[4]>d.ty-.2).map(q=>({...q,bb:q.bb.map(v=>+v.toFixed(3))})))}},[n,bd]);
 console.log(JSON.stringify(r.info));r.de.forEach((d,i)=>{console.log('DE',i,JSON.stringify(d));r.near[i].forEach(q=>console.log('   ',q.st,JSON.stringify(q.bb)))});console.log('errs',errs);await b.close()})();
