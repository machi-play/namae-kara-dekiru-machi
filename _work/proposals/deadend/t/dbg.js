const L=require('./lib.js');
(async()=>{const {b,p,errs}=await L.open('/home/user/proposals/deadend/deadend.html#v1',{width:900,height:700});await p.waitForFunction(()=>window.__deReady,null,{timeout:300000});
 const r=await p.evaluate(()=>{const C=__DEC(),out=[];C.world.traverse(o=>{if(o.isMesh&&o.material&&o.material.color&&o.material.color.getHexString()==='e0402f'){let v=[];for(let q=o;q;q=q.parent)v.push([q.type,q.name,q.visible,Object.keys(q.userData).join('/'),q.children.length]);o.geometry.computeBoundingBox();out.push([o.name,v,o.material.opacity,o.material.transparent,o.frustumCulled,JSON.stringify(o.geometry.boundingBox.min),JSON.stringify(o.geometry.boundingBox.max),o.parent===C.world])}});
  return {out:out.slice(0,10),n:out.length,del:(window.__DEL||[]).map(d=>[d.fx,d.fz,d.ty,d.a,d.b,d.w===C.world]),dv:window.__deView}});
 console.log(JSON.stringify(r,null,1));console.log(errs);await b.close()})();
