// node chk/probe_x.js file hash '{"town":..}' : dumps crossing/wire/rail geometry in the station plot's frame
const L=require('../lib.js');(async()=>{const [file,hash,set]=process.argv.slice(2);const b=await L.launch();const p=await L.open(b,file,hash,{width:600,height:400});
await L.set(p,JSON.parse(set));
const r=await p.evaluate(()=>{const {world,THREE}=window.__R3.dbg();const X=window.__npXing||[];const out={x:[]};let g=null;
 X.forEach(x=>{const gg=x.arms[0]&&x.arms[0].parent;if(gg)g=gg;out.x.push({lx:x.lx,P:x.P&&x.P.toArray().map(v=>+v.toFixed(4))})});
 if(!g)return out;g.updateMatrixWorld(true);const inv=new THREE.Matrix4().copy(g.matrixWorld).invert();out.g={pos:g.position.toArray(),rotY:g.rotation.y};
 const want={'3b3f46':'wire','c3c7cd':'rail','4c5058':'xslab','e9e3c8':'xline','7d858f':'steel','dcdcd8':'pave','9c968c':'bed','8a847a':'ballast','fbfaf5':'white'};
 const res={};world.traverse(m=>{if(!m.isMesh||m.isInstancedMesh)return;const mats=Array.isArray(m.material)?m.material:[m.material];const geo=m.geometry,P=geo.attributes.position,ix=geo.index;
  const groups=geo.groups.length?geo.groups:[{start:0,count:ix?ix.count:P.count,materialIndex:0}];const M=new THREE.Matrix4().multiplyMatrices(inv,m.matrixWorld);
  groups.forEach(gr=>{const mt=mats[gr.materialIndex];if(!mt||!mt.color)return;const h=mt.color.getHexString();const k=want[h];if(!k)return;
   // split into connected boxes: group by triangles sharing vertices positions -> use 24-vertex boxes approx: collect every vertex, cluster by triangles in runs of 12 (boxes)
   const v=new THREE.Vector3();const tri=[];for(let i=gr.start;i<gr.start+gr.count;i++){v.fromBufferAttribute(P,ix?ix.getX(i):i).applyMatrix4(M);tri.push([v.x,v.y,v.z])}
   (res[k]=res[k]||[]).push(tri)})});
 // cluster vertices into connected AABBs (union of tris whose bboxes touch within 1e-5)
 const boxes={};for(const k in res){const T=[];res[k].forEach(a=>{for(let i=0;i<a.length;i+=3){const t=a.slice(i,i+3);const mn=[0,1,2].map(j=>Math.min(...t.map(q=>q[j]))),mx=[0,1,2].map(j=>Math.max(...t.map(q=>q[j])));T.push([mn,mx])}});
  // greedy merge
  let B=[];T.forEach(([mn,mx])=>{B.push([mn.slice(),mx.slice()])});let ch=true;while(ch){ch=false;const N=[];for(const b of B){let hit=null;for(const n of N){if([0,1,2].every(j=>b[0][j]<=n[1][j]+1e-5&&b[1][j]>=n[0][j]-1e-5)){hit=n;break}}if(hit){for(let j=0;j<3;j++){hit[0][j]=Math.min(hit[0][j],b[0][j]);hit[1][j]=Math.max(hit[1][j],b[1][j])}ch=true}else N.push(b)}B=N}
  boxes[k]=B.map(b=>b.map(a=>a.map(v=>+v.toFixed(4))))}
 out.boxes=boxes;return out});
console.log(JSON.stringify(r));console.log('errs',p.errs);await b.close()})();
