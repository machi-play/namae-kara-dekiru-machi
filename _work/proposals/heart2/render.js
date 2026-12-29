// node render.js [hv list | w] : with w, the winter set: the current plaza in winter hv0w_close/over.png, 案1's winter looks hv1w{k}_close.png, hv1w{k}_over.png (k 1-3), hv1w3_night_close/over.png,
// and for each close-up the kerb's outline on screen ({name}.json, for white.py); otherwise hv{n}_close.png (spring close-up), hv{n}_winter.png, hv{n}_autumn.png (close-ups), hv{n}_over.png (the plaza cut from the normal overview)
const {chromium}=require('playwright');const D='/home/user/proposals/heart2/';
(async()=>{const W1=process.argv[2]==='w',hvs=W1?[0]:(process.argv[2]||'0,1,2,3,4,5').split(',').map(Number);
  const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:1040}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
  await p.goto(`file://${D}index.html?hv=${hvs[0]}&m=4`);
  await p.waitForFunction(()=>window.R3&&R3.lmG&&R3.lmG.heart&&document.getElementById('mk').hidden,null,{timeout:90000});await p.waitForTimeout(2500);
  await p.evaluate(()=>{document.getElementById('hvp').style.display='none';window.__home={p:R3.camera.position.clone(),t:R3.controls.target.clone()}});
  const fig=await p.locator('#fig').boundingBox();
  const shot=async(hv,m,view,out,w=0,ni=false)=>{await p.evaluate(([hv,m,w,ni])=>{window.__HV=hv;window.__HW=w;__HT.NI=ni;__HT.rebuild(m)},[hv,m,w,ni]);await p.waitForTimeout(900);
    if(view==='close'){await p.evaluate(()=>__HT.focus(4.2));await p.waitForTimeout(700);await p.screenshot({path:D+out,clip:fig});
      /* the kerb's outer edge (the app's heart at 1.54, top .10) projected into the shot */
      const poly=await p.evaluate(()=>{const {THREE}=R3,g=R3.lmG.heart,r=R3.renderer.domElement.getBoundingClientRect();return window.__HZ.L.P0.filter((_,i)=>i%4===0).map(([x,y])=>{const v=g.localToWorld(new THREE.Vector3(x*1.54,.1,.04-y*1.54)).project(R3.camera);return [r.left+(v.x+1)/2*r.width,r.top+(1-v.y)/2*r.height]})});
      require('fs').writeFileSync(D+out.replace('.png','.json'),JSON.stringify(poly.map(([x,y])=>[x-fig.x,y-fig.y])));return}
    const c=await p.evaluate(()=>{const h=window.__home;R3.camera.position.copy(h.p);R3.controls.target.copy(h.t);R3.controls.update();const {THREE}=R3,g=R3.lmG.heart,v=g.localToWorld(new THREE.Vector3(0,.1,.1)).project(R3.camera),r=R3.renderer.domElement.getBoundingClientRect();return [r.left+(v.x+1)/2*r.width,r.top+(1-v.y)/2*r.height]});
    await p.waitForTimeout(700);const W=300,H=183;await p.screenshot({path:D+out,clip:{x:c[0]-W/2,y:c[1]-H/2,width:W,height:H}})};
  if(W1){await shot(0,1,'close','hv0w_close.png');await shot(0,1,'over','hv0w_over.png');for(let w=1;w<4;w++){await shot(1,1,'close',`hv1w${w}_close.png`,w);await shot(1,1,'over',`hv1w${w}_over.png`,w)}
    await shot(1,1,'close','hv1w3_night_close.png',3,true);await shot(1,1,'over','hv1w3_night_over.png',3,true);console.log('done winter')}
  else for(const hv of hvs){await shot(hv,4,'close',`hv${hv}_close.png`);await shot(hv,1,'close',`hv${hv}_winter.png`);await shot(hv,10,'close',`hv${hv}_autumn.png`);await shot(hv,4,'over',`hv${hv}_over.png`);console.log('done',hv)}
  console.log('pageerrors:',JSON.stringify(errs));await b.close()})();
