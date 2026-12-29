/* jerks under real input: wheel zoom to the closest view toward a few spots, then drag-orbit round, drag down to the lowest angle and pan with the right button
   (phone: pinch, one-finger orbit, two-finger pan), recording the drawn eye every frame.
     acc  = |R(i) - 2R(i-1) + R(i-2)|, the change of the eye's per-frame step (a jerk shows as a spike)
     spikes = frames whose step is over .03 and over 3x both neighbouring steps (a jump)
     turn = the same for the view direction (degrees)
   usage: node jerk2.js <phone 0|1> <v> <town> */
const L=require('./lib.js');const phone=process.argv[2]==='1',V=process.argv[3]||'0',TOWN=+(process.argv[4]||0);
(async()=>{const b=await L.launch();const p=await L.open(b,{phone,v:V});
  if(TOWN){await p.evaluate(t=>__caSet({town:t}),TOWN);await L.sleep(1000);await p.waitForFunction(()=>!__R3.busy&&document.getElementById('mk').hidden,null,{timeout:120000});await L.sleep(3000);await p.waitForFunction(()=>!__CAM().rv(),null,{timeout:300000,polling:500})}
  await p.evaluate(()=>{window.__rec=[];const C=__CAM(),f=()=>{if(window.__rec)window.__rec.push([...window.__caEye.toArray(),...C.camera.getWorldDirection(new C.THREE.Vector3()).toArray()]);requestAnimationFrame(f)};requestAnimationFrame(f)});
  const R=await L.rect(p),cx=R.x+R.w/2,cy=R.y+R.h/2;
  for(const [fx,fy] of [[.3,.4],[.7,.6],[.5,.5]]){const x=R.x+R.w*fx,y=R.y+R.h*fy;
    for(let k=0;k<6;k++){await L.G.pinch(p,x,y,2.2);await L.sleep(200)}await L.settle(p,6000);
    for(let k=0;k<3;k++){await L.G.drag(p,cx-R.w*.3,cy,cx+R.w*.3,cy,{steps:30});await L.sleep(150)}
    await L.G.drag(p,cx,cy-R.h*.25,cx,cy+R.h*.25,{steps:20});await L.sleep(300);
    for(let k=0;k<2;k++){await L.G.drag(p,cx+R.w*.3,cy,cx-R.w*.3,cy,{steps:30});await L.sleep(150)}
    await L.G.pan(p,cx-R.w*.25,cy,cx+R.w*.25,cy-R.h*.1);await L.settle(p,5000);
    await p.evaluate(()=>{window.__rec.push(null);__CAM().home()});await L.settle(p,8000)}
  const r=await p.evaluate(()=>{const a=window.__rec;window.__rec=null;/* the jumps back to the full view between the rounds are not counted */const ok=i=>a[i]&&a[i-1];const C=__CAM(),inBox=q=>C.COL.some(b=>q[0]>b[0]&&q[1]>b[1]&&q[2]>b[2]&&q[0]<b[3]&&q[1]<b[4]&&q[2]<b[5]);
    const s=[],acc=[],tn=[],ta=[];let ins=0;for(let i=1;i<a.length;i++){if(!ok(i)){s.push(0);tn.push(0);continue}const q=a[i],o=a[i-1];s.push(Math.hypot(q[0]-o[0],q[1]-o[1],q[2]-o[2]));tn.push(Math.acos(Math.min(1,q[3]*o[3]+q[4]*o[4]+q[5]*o[5]))*180/Math.PI);
      if(inBox(q)||C.under(new C.THREE.Vector3(q[0],q[1]+.1,q[2])))ins++}
    for(let i=1;i<s.length;i++){if(!ok(i+1)||!ok(i))continue;const q=a[i+1],o=a[i],m=a[i-1];acc.push([Math.hypot(q[0]-2*o[0]+m[0],q[1]-2*o[1]+m[1],q[2]-2*o[2]+m[2]),s[i-1],s[i],i]);ta.push(Math.abs(tn[i]-tn[i-1]))}
    const mv=s.filter(v=>v>1e-4).sort((x,y)=>x-y),med=mv[mv.length>>1]||1e-9;acc.sort((x,y)=>y[0]-x[0]);
    return {frames:a.length,moving:mv.length,medStep:med,maxStep:mv[mv.length-1],maxAcc:acc[0][0],maxAccAt:acc[0].slice(1),top5acc:acc.slice(0,5).map(x=>+x[0].toFixed(3)),spikes:s.filter((v,i)=>i>0&&i<s.length-1&&v>.03&&v>3*Math.max(s[i-1],s[i+1])).length,maxTurnAcc:Math.max(...ta),inside:ins}});
  console.log(phone?'phone':'desk','v'+V,'town',TOWN,'REAL',JSON.stringify(r,(k,v)=>typeof v==='number'?+v.toFixed(4):v),'errors',p.errs.length,p.errs.slice(0,2).join('|'));
  await p.ctx.close();await b.close()})();
