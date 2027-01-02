/* camera jerks: drive the camera frame by frame along continuous paths near the tallest buildings (orbit 360°, zoom in, pan) at the variant's
   closest zoom, and compare the eye the app draws (R) with the eye the controls chose (C) every frame.
     pop   = how much the correction (R-C) changes in one frame (0 when there is no correction or it stays the same) — what the user sees as a jerk
     inside= the drawn eye is inside a building box or under any surface (roof, tree, hill, mountain)
   paths: a sweep round targets every 3 units (78°, 4°/frame), and by the 3 tallest buildings orbits (80° and 68°, 2°/frame), zooms in from 2.5x, pans
   usage: node jerk.js <phone 0|1> <hash e.g. v3-p2> <town 0|1|2> [quick] */
const L=require('./lib.js');const phone=process.argv[2]==='1',H=process.argv[3]||'v0',TOWN=+(process.argv[4]||0),quick=!!process.argv[5];
(async()=>{const b=await L.launch();const p=await L.open(b,{phone,v:H.replace(/^v/,'')});
  if(TOWN){await p.evaluate(t=>__caSet({town:t}),TOWN);await L.sleep(1000);await p.waitForFunction(()=>!__R3.busy&&document.getElementById('mk').hidden,null,{timeout:120000});await L.sleep(3000);await p.waitForFunction(()=>!__CAM().rv(),null,{timeout:300000,polling:500})}
  const r=await p.evaluate(async quick=>{const C=__CAM(),{THREE,controls,COL}=C,d0=controls.minDistance,raf=()=>new Promise(r=>requestAnimationFrame(r));
    const inBox=q=>COL.some(b=>q.x>b[0]&&q.y>b[1]&&q.z>b[2]&&q.x<b[3]&&q.y<b[4]&&q.z<b[5]);
    /* the tallest buildings: a target beside each (toward the middle) */
    const tall=[...COL].sort((a,b)=>b[4]-a[4]).slice(0,quick?2:3).map(b=>{const cx=(b[0]+b[3])/2,cz=(b[2]+b[5])/2,l=Math.hypot(cx,cz)||1;return [cx-cx/l*.8,cz-cz/l*.8]});
    const st={frames:0,pops:0,maxPop:0,maxPopAt:null,inside:0,insideAt:null,sumPop:0,maxRatio:0,list:[]};
    const pose=(tx,tz,az,ph,d)=>{controls.target.set(tx,.35,tz);C.camera.position.set(tx+Math.sin(ph)*Math.sin(az)*d,.35+Math.cos(ph)*d,tz+Math.sin(ph)*Math.cos(az)*d);controls.update()};
    const run=async(name,n,f)=>{let pc=null,pk=null;for(let i=0;i<n;i++){f(i);await raf();await raf();const R=window.__caEye.clone(),K=window.__caKeep.clone(),c=R.clone().sub(K);
        st.frames++;const insd=inBox(R)||C.under(new THREE.Vector3(R.x,R.y+.1,R.z));if(insd){st.inside++;if(!st.insideAt)st.insideAt=[name,i,R.toArray().map(v=>+v.toFixed(2))]}
        if(pc){const pop=c.distanceTo(pc),mv=K.distanceTo(pk);st.sumPop+=pop;if(pop>.05)st.pops++;if(pop>st.maxPop){st.maxPop=pop;st.maxPopAt=[name,i,+mv.toFixed(3)]}if(mv>1e-4)st.maxRatio=Math.max(st.maxRatio,pop/mv)}pc=c;pk=K}};
    const grid=[];for(let x=-C.N/2+1.5;x<C.N/2;x+=3)for(let z=-C.N/2+1.5;z<C.N/2;z+=3)grid.push([x,z]);
    for(const [tx,tz] of grid)await run('sweep',90,i=>pose(tx,tz,i*Math.PI/45,78*Math.PI/180,d0));
    st.tops=[...COL].map(b=>b[4]).sort((a,b)=>b-a).slice(0,5).map(v=>+v.toFixed(2));
    for(const [tx,tz] of tall){
      for(const pd of [80,68])await run('orbit'+pd,180,i=>pose(tx,tz,i*Math.PI/90,pd*Math.PI/180,d0));
      for(const a of [0,2])await run('zoom',90,i=>pose(tx,tz,a*Math.PI/2+.3,75*Math.PI/180,d0*Math.pow(2.5,1-i/89)));
      for(const a of [1,3])await run('pan',100,i=>pose(tx-2+i*.04,tz,a*Math.PI/2+.5,75*Math.PI/180,d0))}
    st.d=d0;st.meanPop=st.sumPop/st.frames;delete st.sumPop;delete st.list;return st},quick);
  console.log((phone?'phone':'desk'),'town',TOWN,H,JSON.stringify(r,(k,v)=>typeof v==='number'?+v.toFixed(3):v),'errors',p.errs.length,p.errs.slice(0,2).join('|'));
  await p.ctx.close();await b.close()})();
