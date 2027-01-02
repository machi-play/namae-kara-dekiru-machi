/* for each variant: the closest view of the platform's name board; how tall its characters are on screen (CSS px), and a picture.
   usage: node sign.js <phone 0|1> <variants e.g. 0123> [town] */
const L=require('./lib.js');const phone=process.argv[2]==='1',VS=(process.argv[3]||'0123').split('').map(Number),TOWN=+(process.argv[4]||0);
const OUT='/home/user/proposals/camera2/shots2/';
(async()=>{const b=await L.launch();
for(const v of VS){const p=await L.open(b,{phone,v});if(TOWN){await p.evaluate(t=>__caSet({town:t}),TOWN);await p.waitForFunction(()=>!__R3.busy&&document.getElementById('mk').hidden,null,{timeout:120000});await L.sleep(3000)}
    for(const cam of ['sign']){
  await p.evaluate(c=>__caSet({cam:c}),cam);await L.sleep(2500);
  const r=await p.evaluate(()=>{const C=__CAM(),m=__caBoard();if(!m)return null;const {THREE}=C;m.updateMatrixWorld(true);const pr=v=>{const q=v.clone().applyMatrix4(m.matrixWorld).project(C.camera),r=C.cvs.getBoundingClientRect();return [(q.x+1)/2*r.width,(1-q.y)/2*r.height]};
    const gp=m.geometry.parameters,a=pr(new THREE.Vector3(0,gp.height/2,0)),b2=pr(new THREE.Vector3(0,-gp.height/2,0)),l=pr(new THREE.Vector3(-gp.width/2,0,0)),rr=pr(new THREE.Vector3(gp.width/2,0,0));
    const cv=m.material.map.image,fs=+(m.material.map.image.getContext('2d').font.match(/(\d+)px/)||[])[1];
    const ws=m.getWorldScale(new THREE.Vector3()).x;
    return {boardH:Math.hypot(a[0]-b2[0],a[1]-b2[1]),boardW:Math.hypot(l[0]-rr[0],l[1]-rr[1]),canvasH:cv.height,fs,/* the name is drawn .34 of the board's height (at most) */emPx:Math.hypot(a[0]-b2[0],a[1]-b2[1])*(gp.height>.1?.34:fs/cv.height),
      d:C.camera.position.distanceTo(C.controls.target),min:C.controls.minDistance,fitD:C.fitD,near:window.__caNear,worldScale:ws}});
  console.log(phone?'phone':'desk','v'+v,cam,JSON.stringify(r&&Object.fromEntries(Object.entries(r).map(([k,x])=>[k,typeof x==='number'?+x.toFixed(3):x]))));
  await L.shot(p,`${OUT}sign_${phone?'m':'d'}_v${v}_${cam}.png`)}
  console.log('v'+v,'errors',p.errs.length,p.errs.slice(0,3));await p.ctx.close()}
await b.close()})();
