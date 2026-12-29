// node chk/legib.js W H 'v,town;...'  -> projected glyph height (CSS px) of each name text, per camera, and whether something hides it
const L=require('./lib.js');
(async()=>{const [W,H,list]=process.argv.slice(2);const b=await L.launch();const p=await L.open(b,'v1',{width:+W,height:+H},'?n=旅');const out=[];
 for(const s of list.split(';')){const [v,town]=s.split(',');await L.set(p,{v:+v,town,time:'昼'});await L.sim(p,1500);
  for(const cam of ['all','near','platform','facade']){await p.evaluate(c=>window.__snSet({cam:c}),cam);await p.waitForTimeout(300);
   const r=await p.evaluate(()=>{const {world,THREE,camera,renderer}=window.__R3.dbg();world.updateMatrixWorld(true);camera.updateMatrixWorld();const el=renderer.domElement,ch=el.clientHeight,cw=el.clientWidth;
    const ms=[];world.traverse(m=>{if(m.isMesh&&m.visible&&!(m.material&&m.material.transparent&&m.material.opacity<.5))ms.push(m)});const rc=new THREE.Raycaster();
    return window.__snTxt.map(t=>{const sc=world.getWorldScale(new THREE.Vector3()).x,P=world.localToWorld(t.p.clone()),camL=world.worldToLocal(camera.position.clone()),toC=camL.clone().sub(t.p),sd=toC.dot(t.n)>=0?1:-1;
      const two=t.id!=='facade',front=sd>0||two,pt=world.localToWorld(t.p.clone().add(t.n.clone().multiplyScalar(sd*.012)));
      const a=world.localToWorld(t.p.clone().add(new THREE.Vector3(0,t.h/2,0))).project(camera),b=world.localToWorld(t.p.clone().add(new THREE.Vector3(0,-t.h/2,0))).project(camera);
      const on=Math.abs(a.x)<1&&Math.abs(a.y)<1&&a.z<1;const dir=pt.clone().sub(camera.position),D=dir.length();rc.set(camera.position,dir.normalize());rc.far=D;const hit=rc.intersectObjects(ms,false)[0];
      const ang=Math.acos(Math.min(1,Math.abs(toC.clone().normalize().dot(t.n))))*180/Math.PI;
      return {id:t.id,px:+(Math.abs(a.y-b.y)/2*ch).toFixed(1),view:on?(front?(hit?'hidden':'seen'):'back'):'off',ang:Math.round(ang),cw,ch}})});
   r.forEach(x=>out.push({v,town,cam,...x}));console.log(v,town,cam,JSON.stringify(r.map(x=>[x.id,x.px,x.view,x.ang])))}}
 require('fs').writeFileSync(L.SP+`sn_legib_${W}x${H}.json`,JSON.stringify(out));console.log('errs',p.errs);await b.close()})();
