// item 60 on this page: winter = no yakatabune, no lanterns (the barge stays); summer = barge + spectator boats
const L=require('./lib2.js');
(async()=>{const b=await L.launch();const p=await L.open(b,'F6G3');const out=[];
for(const [town,season] of [['炎川','冬'],['炎海','冬'],['炎川','夏'],['炎海','夏']]){await L.set(p,{town,season,cam:'all'});
 const r=await p.evaluate(()=>{const {world}=window.__R3.dbg();let lan=0,lanL=0,yb=0,barge=0;world.traverse(o=>{if(o.isSprite&&o.material.color.getHexString()==='ffa955')lan++;if(o.isPointLight&&o.color.getHexString()==='ffa850')lanL++;
   if(o.isMesh&&o.material&&o.material.color&&o.material.color.getHexString()==='7e4426')yb++;if(o.isMesh&&o.material&&o.material.vertexColors&&o.geometry.attributes.color&&o.parent&&o.parent.rotation&&o.geometry.attributes.position.count<6000&&o.geometry.attributes.position.count>300)barge++});
   const d=document.querySelector('#pdesc,.desc,#desc');return {lan,lanL,ybRoofMeshes:yb,name:document.title,txt:(document.body.innerText.match(/(冬花火|夏祭りの花火|花火)/g)||[]).slice(0,4)}});
 const T=await p.evaluate(()=>window.__fw2.T);await L.at(p,0,T.r+T.p+1.0);await p.waitForTimeout(300);await L.shot(p,L.SP+`fw2/season_${town==='炎川'?'r':'s'}_${season==='冬'?'w':'s'}.png`);
 out.push([town,season,r]);console.log(town,season,JSON.stringify(r),p.errs.slice(0,2))}
await b.close()})();
