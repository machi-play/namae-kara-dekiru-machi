// node sweep.js html towns.json out.json : per town (station forced): layout signature, crossings next to portals / buffer stops, barrier parts inside a portal,
// wire ends (air / wall / tunnel / anchor), tunnel mouths blocked, and the in-page coplanar / pierce / float check of the line's parts beyond the station plot
const L=require('./lib.js'),fs=require('fs');const CHK=fs.readFileSync(__dirname+'/chk_inpage.js','utf8');
const [HTML,TOWNS,OUT]=process.argv.slice(2);const towns=JSON.parse(fs.readFileSync(TOWNS,'utf8'));
(async()=>{const b=await L.launch();let p=null;const res=[];let k=0;
 for(const [n,bd] of towns){if(k++%8===0){if(p)await p.close();p=await L.open(b,HTML,{width:400,height:300});await p.addScriptTag({content:CHK});await p.evaluate(()=>{window.__simHold=1})}
  const e0=p.errs.length;
  try{const r=await p.evaluate(([n,bd])=>{const THREE=window.__THREE;window.__lms=[];const info=window.__mk(n,bd,{lm:'station'});const W=window.__world;const T=window.__town,LY=T.lay;
    let h=5381;LY.all.forEach(c=>{const s=[c.i,c.j,c.t,c.e,c.dir||'',c.o?.k||'',c.o?.ref?.lm||'',c.o?.a??'',c.o?.b??'',c.o?.h??'',c.clear?1:0,c.wet?1:0].join(',');for(let i=0;i<s.length;i++)h=((h*33)^s.charCodeAt(i))>>>0});
    let ref=null;LY.all.forEach(c=>{if(c.o?.k==='lm'&&c.o.ref.lm==='station')ref=c.o.ref});const RL=ref&&ref.rail;
    const out={n,bd,sig:h,name:info.name,runs:RL?['neg','pos'].map(k=>({end:RL[k].end,cells:RL[k].cells.map(c=>c.t[0]).join(''),cut:RL[k].cut||0})):null};
    if(!RL)return out;
    const ends=['neg','pos'].map(k=>RL[k]);out.xingPortal=ends.filter(R=>R.end==='tunnel'&&R.cells.length&&R.cells[R.cells.length-1].t==='road').length;
    out.xingBuffer=ends.filter(R=>R.end==='buffer'&&R.cells.length&&R.cells[R.cells.length-1].t==='road').length;
    out.xings=ends.reduce((s,R)=>s+R.cells.filter(c=>c.t==='road').length,0);
    const st=window.__lms.find(l=>l[0]==='station');const g=W.children.find(o=>o.isGroup&&Math.abs(o.position.x-st[1])<1e-6&&Math.abs(o.position.z-st[3])<1e-6&&Math.abs(o.rotation.y-st[4])<1e-6);
    if(!g)return Object.assign(out,{err:"no group "+JSON.stringify(st)+" "+W.children.filter(o=>o.isGroup&&o.userData.S).map(o=>o.position.toArray().join()+"|"+o.rotation.y).join(";")});W.updateMatrixWorld(true);const inv=new THREE.Matrix4().copy(g.matrixWorld).invert();
    const isTrain=m=>{const M=Array.isArray(m.material)?m.material[0]:m.material;return !!(M&&M.clippingPlanes&&M.clippingPlanes.length)};
    const tr=[];g.traverse(o=>{if(o.isMesh&&isTrain(o))tr.push(o)});tr.forEach(o=>o.visible=false);
    const vis=o=>{for(let q=o;q;q=q.parent)if(!q.visible)return false;return true};
    const loc=m=>{const bb=new THREE.Box3().setFromObject(m);return bb.applyMatrix4(inv)};
    /* portals: the face at xe = sg*(1+cells) (local), headwall to o = .154 */
    const sgOf={neg:-1,pos:1},xeOf=k=>sgOf[k]*(1+RL[k].cells.length);
    const xgParts=[];g.traverse(o=>{if((o.isGroup&&o.userData.e!==undefined)||(o.isMesh&&o.userData.m!==undefined&&!o.parent.userData.e))xgParts.push(o)});
    out.buried=0;['neg','pos'].forEach(k=>{if(RL[k].end!=='tunnel')return;const xe=xeOf(k),sg=sgOf[k];xgParts.forEach(o=>{const p=new THREE.Vector3();o.getWorldPosition(p);p.applyMatrix4(inv);const oo=(xe-p.x)*sg;if(oo>-.012&&oo<.16&&Math.abs(p.z+.5)<.5&&p.y<0.6)out.buried++})});
    /* raycasting against everything visible but the train */
    const rc=new THREE.Raycaster();rc.camera=window.__cam;const toW=v=>v.clone().applyMatrix4(g.matrixWorld);
    const cast=(o,d,far,skip)=>{rc.set(toW(o),toW(o.clone().add(d)).sub(toW(o)).normalize());rc.far=far;const hs=rc.intersectObject(W,true).filter(h=>vis(h.object)&&!(skip&&skip(h.object))&&!(h.object.material&&h.object.material.transparent));return hs[0]||null};
    const kind=h=>{if(!h)return 'air';const M=Array.isArray(h.object.material)?h.object.material[0]:h.object.material;if(M.isMeshBasicMaterial&&M.vertexColors)return 'tunnel';const c='#'+(M.color?M.color.getHexString():'');if(['#6b4a3a','#7d858f','#5c636c'].includes(c))return 'anchor';return 'wall:'+c};
    /* wire ends: the contact wire meshes (#3b3f46, 4 mm square) */
    const wires=[];g.traverse(o=>{if(!o.isMesh||!o.geometry||!o.geometry.parameters)return;const P=o.geometry.parameters,M=o.material;if(M&&M.color&&M.color.getHexString()==='3b3f46'&&Math.abs(P.height-.004)<1e-6&&Math.abs(P.depth-.004)<1e-6&&P.width>.05)wires.push(loc(o))});
    const isWire=m=>{const M=m.material;return M&&M.color&&M.color.getHexString()==='3b3f46'};
    out.wireEnds=[];['neg','pos'].forEach(k=>{const R=RL[k],sg=sgOf[k];if(R.open&&R.end==='edge')return;const xs=wires.map(bb=>sg>0?bb.max.x:-bb.min.x);if(!xs.length)return;const xend=sg*Math.max(...xs);const yw=(wires[0].min.y+wires[0].max.y)/2,zw=(wires[0].min.z+wires[0].max.z)/2;
      const h=cast(new THREE.Vector3(xend-sg*.05,yw,zw),new THREE.Vector3(sg,0,0),.08,isWire);out.wireEnds.push({k,end:R.end,kind:kind(h)})});
    /* tunnel mouths: rays from in front of the portal into it */
    out.tunnels=[];['neg','pos'].forEach(k=>{const R=RL[k],sg=sgOf[k];if(R.end!=='tunnel'||!R.tinfo)return;const xe=xeOf(k);let blk=0,n=0;const hit=[];
      [.12,.2,.3].forEach(yy=>[-.08,0,.08].forEach(dz=>{n++;const h=cast(new THREE.Vector3(xe-sg*.45,yy,-.5+dz),new THREE.Vector3(sg,0,0),1.2,isWire);const kd=kind(h);if(kd!=='tunnel'){blk++;hit.push(kd+'@y'+yy+'d'+(h?h.distance.toFixed(3):'-'))}}));out.tunnels.push({k,bore:R.tinfo.oB<0,blocked:blk,of:n,hit:[...new Set(hit)]})});
    /* in-page checker on the line's parts outside the station plot (not the train) */
    const marked=[];g.traverse(o=>{if(o.isMesh&&!isTrain(o)&&vis(o)){const bb=loc(o);const cx=(bb.min.x+bb.max.x)/2;if(Math.abs(cx)>.97){o.userData.np=1;marked.push(o)}}});
    const ck=window.__npCheck();marked.forEach(o=>{delete o.userData.np});tr.forEach(o=>o.visible=true);
    out.chk={newTris:ck.newTris,same:ck.coplanar.same,sameK:ck.coplanar.byKind,pierce:ck.pierce.n,pierceK:ck.pierce.byKind,nn:ck.pierce.nn,nnK:ck.pierce.nnK,nnHits:ck.pierce.nnHits,float:ck.float.floating,floatEx:ck.float.ex,copHits:ck.coplanar.hits.slice(0,3)};
    return out},[n,bd]);r.errors=p.errs.length-e0;res.push(r);
   console.log(JSON.stringify({n,bd,runs:r.runs,xp:r.xingPortal,xb:r.xingBuffer,bur:r.buried,we:(r.wireEnds||[]).map(w=>w.kind).join(','),tun:(r.tunnels||[]).map(t=>t.blocked+'/'+t.of).join(','),same:r.chk&&r.chk.same,pie:r.chk&&r.chk.pierce,nn:r.chk&&r.chk.nn,fl:r.chk&&r.chk.float,err:r.errors}))}
  catch(e){console.log(n,bd,'FAIL',e.message.slice(0,300));res.push({n,bd,fail:e.message.slice(0,300)});await p.close();p=null;k=0}}
 fs.writeFileSync(OUT,JSON.stringify(res));await b.close()})();
