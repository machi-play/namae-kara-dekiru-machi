// node check.js [reduce] : for each variant, by day and at night
//  (1) coplanar overlaps inside one cabin: triangles of different materials (glass included) lying in one plane (any orientation, to 0.1 mm) whose extents overlap -> z-fighting; listed against 現在
//  (2) open edges of the cabin's opaque parts (edges used by only one triangle, per material): a hole would show up as new open edges
//  (3) the same pose drawn twice 250 ms apart with the wheel stopped (close / face / graze / home): with reduce, motion reduced (everything still) -> whole-frame diff; without, diff inside the cabin's box on screen
//  (4) grazing: the graze view turned 0.05 degrees x5, frames saved for diff.py
const {open,D}=require('./lib.js');const fs=require('fs');fs.mkdirSync(D+'check',{recursive:true});
const reduce=process.argv[2]==='reduce',GEO=process.argv[2]==='geo';
(async()=>{const {b,p,errs}=await open('',{width:1000,height:700},reduce);
  await p.evaluate(()=>{document.getElementById('wgp').style.display='none'});const fig=await p.locator('#fig').boundingBox();const out=[];
  for(const cd of ['hiru','yoru'])for(const v of (process.env.VS?process.env.VS.split(",").map(Number):[0,1,2,3,4,5,6,7])){
    const geo=await p.evaluate(([cd,v])=>{__WGH.cd=cd;WG.v=v;__WGH.rebuild();const {THREE}=R3,pv=R3.WH[0].gond[0];
      const T=[];pv.children.forEach(m=>{if(!m.isMesh)return;const g=m.geometry,ps=g.attributes.position,ix=g.index,key=m.material.uuid.slice(0,6)+(m.material.transparent?'(glass'+(m.material.side===THREE.BackSide?'In':'Out')+')':'')+'#'+m.material.color.getHexString();
        const n=(ix?ix.count:ps.count)/3;for(let t=0;t<n;t++){const v3=[0,1,2].map(j=>new THREE.Vector3().fromBufferAttribute(ps,ix?ix.getX(3*t+j):3*t+j));T.push({key,v3,glass:m.material.transparent})}});
      /* (1) planes */
      const P=new Map();T.forEach(t=>{const [a,b,c]=t.v3,n=new THREE.Vector3().subVectors(b,a).cross(new THREE.Vector3().subVectors(c,a));if(n.length()<1e-10)return;n.normalize();
        /* the plane, whichever way the face looks */const s=(n.x<-1e-6||(Math.abs(n.x)<1e-6&&(n.y<-1e-6||(Math.abs(n.y)<1e-6&&n.z<0))))?-1:1;const m=n.clone().multiplyScalar(s);
        const k=[m.x,m.y,m.z].map(q=>Math.round(q*500)).join(',')+'|'+Math.round(m.dot(a)*1e4);const u=new THREE.Vector3(1,0,0);if(Math.abs(m.x)>.9)u.set(0,1,0);const e1=u.clone().cross(m).normalize(),e2=m.clone().cross(e1);
        const U=t.v3.map(q=>q.dot(e1)),V=t.v3.map(q=>q.dot(e2));let L=P.get(k);if(!L)P.set(k,L=[]);L.push({key:t.key,u0:Math.min(...U),u1:Math.max(...U),v0:Math.min(...V),v1:Math.max(...V),at:a.toArray().map(q=>+q.toFixed(3))})});
      const pairs=new Set();P.forEach((L,k)=>{if(new Set(L.map(q=>q.key)).size<2)return;for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++){const A=L[i],B=L[j];if(A.key===B.key)continue;
        if(Math.min(A.u1,B.u1)-Math.max(A.u0,B.u0)>2e-4&&Math.min(A.v1,B.v1)-Math.max(A.v0,B.v0)>2e-4)pairs.add([A.key.split('#')[0].includes('glass')?'glass':'opaque',B.key.includes('glass')?'glass':'opaque'].join('/')+' '+[A.key.replace(/^\w{6}/,''),B.key.replace(/^\w{6}/,'')].sort().join('~')+' @'+A.at.join(','))}});
      /* (2) open edges per material, opaque parts */
      const E=new Map();T.forEach(t=>{if(t.glass||t.key.endsWith('#ffe2b0'))return;/* glass, also the opaque lit glass at night: a band or caps alone is an open sheet by design */for(let j=0;j<3;j++){const a=t.v3[j],b=t.v3[(j+1)%3],ka=a.toArray().map(q=>Math.round(q*1e5)).join(','),kb=b.toArray().map(q=>Math.round(q*1e5)).join(','),k=t.key+'|'+(ka<kb?ka+'/'+kb:kb+'/'+ka);E.set(k,(E.get(k)||0)+1)}});
      let open=0;E.forEach(n=>{if(n===1)open++});
      return {pairs:[...pairs].filter(x=>!/glassIn\)#cfe6f3~\(glassOut\)#cfe6f3/.test(x))/* the day glass is one surface drawn twice (inside faces, then outside faces): not a fight */,open,tris:T.length,meshes:pv.children.length}},[cd,v]);
    await p.waitForTimeout(500);if(GEO){const r={cd,v,cabinMeshes:geo.meshes,cabinTris:geo.tris,coplanar:geo.pairs.length,openEdges:geo.open,pairs:geo.pairs};out.push(r);console.log(JSON.stringify(r));continue}
    const same=[];for(const cam of ['close','face','graze','home']){await p.evaluate(c=>__WGH.focus(c),cam);await p.waitForTimeout(700);
      const box=await p.evaluate(()=>{const {THREE,camera}=R3,b3=new THREE.Box3().setFromObject(__WGH.cabin(__WGH.geo()).pv),pts=[];for(let i=0;i<8;i++){const q=new THREE.Vector3(i&1?b3.max.x:b3.min.x,i&2?b3.max.y:b3.min.y,i&4?b3.max.z:b3.min.z).project(camera);pts.push(q)}
        const c=document.querySelector('#fig canvas').getBoundingClientRect(),X=pts.map(q=>(q.x+1)/2*c.width+c.left),Y=pts.map(q=>(1-q.y)/2*c.height+c.top);return {x:Math.min(...X),y:Math.min(...Y),w:Math.max(...X)-Math.min(...X),h:Math.max(...Y)-Math.min(...Y)}});
      const s1=await p.screenshot({clip:fig});await p.waitForTimeout(250);const s2=await p.screenshot({clip:fig});const tag=`${reduce?'r':'n'}_${cd}_v${v}_${cam}`;
      fs.writeFileSync(`${D}check/${tag}_a.png`,s1);fs.writeFileSync(`${D}check/${tag}_b.png`,s2);fs.writeFileSync(`${D}check/${tag}_box.json`,JSON.stringify({x:box.x-fig.x,y:box.y-fig.y,w:box.w,h:box.h}));same.push(cam)}
    for(let k=0;k<5;k++){await p.evaluate(k=>{const {camera,controls,THREE}=R3;__WGH.focus('graze');const t=controls.target.clone();camera.position.sub(t).applyAxisAngle(new THREE.Vector3(0,1,0),k*.05*Math.PI/180).add(t);controls.update()},k);
      await p.waitForTimeout(350);fs.writeFileSync(`${D}check/${reduce?'r':'n'}_${cd}_v${v}_turn${k}.png`,await p.screenshot({clip:fig}))}
    const r={cd,v,cabinMeshes:geo.meshes,cabinTris:geo.tris,coplanar:geo.pairs.length,openEdges:geo.open,sample:geo.pairs.slice(0,4)};out.push(r);console.log(JSON.stringify(r))}
  fs.writeFileSync(D+`check_${GEO?'g':reduce?'r':'n'}.json`,JSON.stringify(out,null,1));console.log('pageerrors:',JSON.stringify(errs));await b.close()})();
