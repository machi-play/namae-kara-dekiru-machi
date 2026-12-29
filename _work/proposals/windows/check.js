// node check.js [town] : for each style, (1) faces of different colours that lie in one plane and overlap (z-fighting), counted over the whole town, and those that are new against 現在;
// (2) the same pose drawn twice (motion reduced, so nothing animates) must give the same picture, close up and from far away; (3) page errors
const {open,D}=require('./lib.js');const fs=require('fs');fs.mkdirSync(D+'check',{recursive:true});
(async()=>{const t=+(process.argv[2]||0);const {b,p,errs}=await open(`?t=${t}`,{width:1000,height:700});await p.emulateMedia({reducedMotion:'reduce'});
  await p.evaluate(()=>{document.getElementById('wnp').style.display='none';document.querySelectorAll('.sign,.rot').forEach(e=>e.style.display='none')});
  const fig=await p.locator('#fig').boundingBox();let base=null;const out=[];
  for(const v of [0,1,2,3,4]){
    const zf=await p.evaluate(v=>{WIN.v=v;__WNH.cd='hiru';__WNH.rebuild();const {THREE}=R3,w=R3.world;w.updateMatrixWorld(true);
      /* every axis-aligned triangle of the town, keyed by its plane (axis, side, offset to .1 mm) */
      const P=new Map(),a=new THREE.Vector3(),bb=new THREE.Vector3(),c=new THREE.Vector3(),n=new THREE.Vector3(),inv=w.matrixWorld.clone().invert();
      w.traverse(o=>{if(!o.isMesh||o.isInstancedMesh||(o.material&&o.material.transparent)||Array.isArray(o.material))return;const g=o.geometry,ps=g.attributes.position,ix=g.index,M=new THREE.Matrix4().multiplyMatrices(inv,o.matrixWorld),key=o.material.color.getHexString()+'|'+(o.material.emissiveIntensity||0);
        const tc=(ix?ix.count:ps.count)/3;for(let t=0;t<tc;t++){const i0=ix?ix.getX(3*t):3*t,i1=ix?ix.getX(3*t+1):3*t+1,i2=ix?ix.getX(3*t+2):3*t+2;
          a.fromBufferAttribute(ps,i0).applyMatrix4(M);bb.fromBufferAttribute(ps,i1).applyMatrix4(M);c.fromBufferAttribute(ps,i2).applyMatrix4(M);n.subVectors(bb,a).cross(c.clone().sub(a));const ar=n.length()/2;if(ar<1e-8)continue;n.normalize();
          const ax=Math.abs(n.x)>.9999?'x':Math.abs(n.y)>.9999?'y':Math.abs(n.z)>.9999?'z':null;if(!ax)continue;const o2=['x','y','z'].filter(q=>q!==ax),k=ax+(n[ax]>0?'+':'-')+Math.round(a[ax]*1e4);
          let L=P.get(k);if(!L)P.set(k,L=[]);L.push({key,u0:Math.min(a[o2[0]],bb[o2[0]],c[o2[0]]),u1:Math.max(a[o2[0]],bb[o2[0]],c[o2[0]]),v0:Math.min(a[o2[1]],bb[o2[1]],c[o2[1]]),v1:Math.max(a[o2[1]],bb[o2[1]],c[o2[1]]),at:[+a.x.toFixed(3),+a.y.toFixed(3),+a.z.toFixed(3)]})}});
      /* in one plane, two triangles of different colours whose extents overlap by more than a sliver */
      const pairs=new Set();P.forEach((L,k)=>{if(L.length<2)return;const ks=new Set(L.map(q=>q.key));if(ks.size<2)return;L.sort((p,q)=>p.u0-q.u0);
        for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length&&L[j].u0<L[i].u1-1e-4;j++){const A=L[i],B=L[j];if(A.key===B.key)continue;const du=Math.min(A.u1,B.u1)-Math.max(A.u0,B.u0),dv=Math.min(A.v1,B.v1)-Math.max(A.v0,B.v0);
          if(du>1e-3&&dv>1e-3)pairs.add(k+'|'+[A.key,B.key].sort().join('~')+'|'+A.at.map(x=>x.toFixed(2)).join(','))}});
      return [...pairs]},v);
    if(v===0)base=new Set(zf);const nw=zf.filter(x=>!base.has(x));if(v===1){const s1=new Set(zf);console.log('only in 現在:',JSON.stringify([...base].filter(x=>!s1.has(x)).slice(0,8)))}
    /* the same pose twice */
    const same=[];for(const cam of ['det','home']){await p.evaluate(c=>__WNH.focus(c),cam);await p.waitForTimeout(700);const s1=await p.screenshot({clip:fig});await p.waitForTimeout(400);const s2=await p.screenshot({clip:fig});
      fs.writeFileSync(`${D}check/t${t}_v${v}_${cam}_a.png`,s1);fs.writeFileSync(`${D}check/t${t}_v${v}_${cam}_b.png`,s2);const diff=s1.equals(s2)?0:'see diff.py';same.push([cam,diff])}
    /* shimmer from far away: the 全体 view turned by .03 degrees four times; diff.py compares neighbouring frames (thin parts that sparkle add to it) */
    for(let k=0;k<5;k++){await p.evaluate(k=>{const {camera,controls,THREE}=R3;const H=__WNH.home;camera.position.copy(H.p).sub(H.t).applyAxisAngle(new THREE.Vector3(0,1,0),k*.03*Math.PI/180).add(H.t);controls.target.copy(H.t);controls.update()},k);
      await p.waitForTimeout(350);fs.writeFileSync(`${D}check/t${t}_v${v}_orbit${k}.png`,await p.screenshot({clip:fig}))}
    out.push({v,zfAll:zf.length,zfNew:nw.length,newSample:nw.slice(0,6),sameFrameDiffPx:same});console.log(JSON.stringify(out[out.length-1]))}
  console.log('pageerrors:',JSON.stringify(errs));await b.close()})();
