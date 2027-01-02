(function(){
window.__AUD=function(o){const THREE=window.__THREE,W=window.__world,G=window.__sfG;if(!G)return {nost:1};W.updateMatrixWorld(true);
 const wp=new THREE.Vector3();G.getWorldPosition(wp);const info={x:wp.x,y:wp.y,z:wp.z,face:G.rotation.y},cf=Math.cos(info.face),sf=Math.sin(info.face);
 const toL=v=>[(v.x-info.x)*cf-(v.z-info.z)*sf,v.y-info.y,(v.x-info.x)*sf+(v.z-info.z)*cf];
 const inG=ob=>{for(let q=ob;q;q=q.parent)if(q===G)return true;return false};
 const vis=ob=>{for(let q=ob;q;q=q.parent)if(!q.visible)return false;return true};
 const sfOf=ob=>{for(let q=ob;q&&q!==G;q=q.parent)if(q.userData&&(q.userData.sf||q.userData.sfh))return q.userData.sf||'house';return null};
 // hash of everything outside the station group
 let hs=0,nOut=0;const HL=[];const mix=s=>{for(let i=0;i<s.length;i++)hs=(Math.imul(hs^s.charCodeAt(i),16777619)>>>0)};
 const A=new THREE.Vector3(),M=new THREE.Matrix4();const boxes=[];let gTris=0,gMesh=0,gMat=new Set();
 W.traverse(ob=>{if(!(ob.isMesh||ob.isInstancedMesh||ob.isSprite||ob.isPoints||ob.isLine))return;const g=inG(ob);
  if(!g){nOut++;const m=Array.isArray(ob.material)?ob.material[0]:ob.material;const h0=hs;hs=0;mix((ob.geometry&&ob.geometry.attributes.position?ob.geometry.attributes.position.count:0)+'|'+ob.matrixWorld.elements.map(e=>e.toFixed(4)).join(',')+'|'+(m&&m.color?m.color.getHexString():'')+(m&&m.emissive?m.emissive.getHexString()+m.emissiveIntensity.toFixed(3):'')+'|'+vis(ob)+(ob.isInstancedMesh?ob.count:''));HL.push((ob.name||ob.type)+':'+hs.toString(16)+':'+ob.matrixWorld.elements.slice(12,15).map(e=>e.toFixed(2)).join(','));mix(String(h0))}
  else if(vis(ob)&&(ob.isMesh)){gMesh++;const gg=ob.geometry;gTris+=(gg.index?gg.index.count:gg.attributes.position.count)/3*(ob.isInstancedMesh?ob.count:1);gMat.add(Array.isArray(ob.material)?ob.material[0].uuid:ob.material.uuid)}
  if(!(ob.isMesh)||ob.isInstancedMesh||!vis(ob))return;const gg=ob.geometry,pos=gg.attributes.position;if(!gg.boundingSphere)gg.computeBoundingSphere();
  const s=gg.boundingSphere.center.clone().applyMatrix4(ob.matrixWorld);if(Math.hypot(s.x-info.x,s.z-info.z)>2.5)return;
  const mn=[1e9,1e9,1e9],mx=[-1e9,-1e9,-1e9];const st=Math.max(1,Math.floor(pos.count/400));for(let i=0;i<pos.count;i+=st){A.fromBufferAttribute(pos,i).applyMatrix4(ob.matrixWorld);const p=toL(A);for(let a=0;a<3;a++){mn[a]=Math.min(mn[a],p[a]);mx[a]=Math.max(mx[a],p[a])}}
  const m=Array.isArray(ob.material)?ob.material[0]:ob.material;boxes.push({mn,mx,sf:g?sfOf(ob):null,g,nm:ob.name,person:(()=>{for(let q=ob;q;q=q.parent)if(q.userData&&q.userData.person)return true;return false})(),tr:!!(m&&m.transparent&&m.opacity<.99&&!m.map)})});
 // floating: sf mesh whose box is > 4 mm from every other box; piercing: sf box overlapping a non-sf box by > 3 mm on all axes
 const gap=(a,b)=>{let d=0;for(let k=0;k<3;k++)d=Math.max(d,a.mn[k]-b.mx[k],b.mn[k]-a.mx[k]);return d};
 const pen=(a,b)=>{let d=1e9;for(let k=0;k<3;k++)d=Math.min(d,Math.min(a.mx[k],b.mx[k])-Math.max(a.mn[k],b.mn[k]));return d};
 const SF=boxes.filter(b=>b.sf),floating=[],pierce=[];
 for(const a of SF){let best=1e9;for(const b of boxes){if(b===a)continue;best=Math.min(best,gap(a,b));if(best<=.004)break}if(best>.004)floating.push([a.sf,+best.toFixed(4),a.mn.map(v=>+v.toFixed(3))]);
  for(const b of boxes){if(b.sf)continue;if(!b.g&&!b.person&&(b.mx[0]-b.mn[0]>.5||b.mx[2]-b.mn[2]>.5))continue;const p=pen(a,b);if(p>.003)pierce.push([a.sf,b.person?'PERSON':(b.g?'st:':'town:')+(b.nm||''),+p.toFixed(3),b.mn.map(v=>+v.toFixed(3)),b.mx.map(v=>+v.toFixed(3))])}}
 return {HL:o.hl?HL:null,info,hash:hs.toString(16),nOut,gTris,gMesh,gMats:gMat.size,nSF:SF.length,floating,pierce}};
})();
window.__HL=function(){const W=window.__world,G=window.__sfG;W.updateMatrixWorld(true);const out=[];const inG=ob=>{for(let q=ob;q;q=q.parent)if(q===G)return true;return false};
 W.traverse(ob=>{if(!(ob.isMesh||ob.isInstancedMesh||ob.isSprite||ob.isPoints||ob.isLine)||inG(ob))return;const m=Array.isArray(ob.material)?ob.material[0]:ob.material;let h=0;const s=(ob.geometry&&ob.geometry.attributes.position?ob.geometry.attributes.position.count:0)+'|'+ob.matrixWorld.elements.map(e=>e.toFixed(4)).join(',')+'|'+(m&&m.color?m.color.getHexString():'')+(m&&m.emissive?m.emissive.getHexString()+m.emissiveIntensity.toFixed(3):'')+'|'+(ob.isInstancedMesh?ob.count:'');
  for(let i=0;i<s.length;i++)h=Math.imul(h^s.charCodeAt(i),16777619)>>>0;out.push(h)});return out};
