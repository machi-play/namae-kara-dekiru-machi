const L=require('./lib2.js');
(async()=>{const b=await L.launch();const p=await L.open(b,'F2G1');
 const T=await p.evaluate(()=>window.__fw2.T);const t=await L.at(p,0,T.r+T.p+1.0);
 console.log(await p.evaluate(()=>{const s=window.__fw2.sh[0],U=s.FU,o=[0,0,0];const {world,camera}=window.__R3.dbg();const B=[];world.traverse(x=>{if(x.isPoints&&x.material.isShaderMaterial)B.push(x)});
  const g=B[0].geometry,P=g.attributes.position.array,Z=g.attributes.size.array,C=g.attributes.color.array;let vis=0,mx=[1e9,-1e9];for(let i=0;i<Z.length;i++)if(Z[i]>0){vis++;mx=[Math.min(mx[0],P[i*3+1]),Math.max(mx[1],P[i*3+1])]}
  return JSON.stringify({s:{ph:s.ph,R:s.R,c:s.c,l:s.l,st:s.st},T:window.__fw2.T,n:U.n,nv:U.nv,vis,mx,at:U.at(0,1.0,o),ws:world.scale.x,wp:world.position,cam:camera.position,uS:B[0].material.uniforms.uS.value,sz0:Z[0],c0:[C[0],C[1],C[2]]})}));
 await b.close()})();
