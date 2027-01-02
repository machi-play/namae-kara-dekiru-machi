  /* test: a fingerprint of the built town (children order, visibility, matrices, instance matrices), to check the reveal ends exactly there */
  const snap=()=>{const ims=new Map();world.traverse(o=>{if(o.isInstancedMesh)ims.set(o,o.instanceMatrix.array.slice())});return {kids:world.children.map(o=>o.uuid).join(','),ims}};
  const same=(b,M)=>{const a=world.children.map(o=>o.uuid).join(',');for(const [o,v] of M.srcs)if(o.visible!==v){RVC.diff='visible';return false}for(const o of M.hid)if(!o.visible){RVC.diff='hid';return false}if(a!==b.kids){const A=a.split(','),B=b.kids.split(',');let i=0;while(A[i]===B[i])i++;const o=world.children.find(o=>o.uuid===A[i]);RVC.diff='children@'+i+' n'+A.length+'/'+B.length+' now:'+A[i]+' was:'+B[i]+' '+(o?o.type+':'+o.name:'');return false}
    for(const [im] of M.isave){const x=b.ims.get(im),y=im.instanceMatrix.array;if(!x||x.length!==y.length){RVC.diff='inst-len';return false}for(let i=0;i<x.length;i++)if(x[i]!==y[i]){RVC.diff='inst';return false}}
    for(const o of M.wholes)if(o.parent!==world){RVC.diff='parent';return false}return true};
  const shadowBack=()=>{renderer.shadowMap.autoUpdate=true;renderer.shadowMap.needsUpdate=true};
  /* everything the reveal needs, set up: the split (lift), the variant, the plants, the order, and every object put to its starting pose */
  let PRE=null;
  const setup=()=>{const V=curV(),c0=performance.now(),before=RVC.chk?snap():null;
    if((RVC.sh||V.shadow)==='freeze')renderer.shadowMap.autoUpdate=false;
    const M=lift();M.V=V;M.PO=POSE[RVC.v]||POSE[0];M.v=new THREE.Vector3();M.pm=RVC.pm||'A';
    /* which objects are plants: tree and bush models, flowers and flower fields, hedges, leaf and bark meshes; only those standing on the ground
       (the ground never moves in the reveal, so a plant left in place never hangs in the air; a plant on a roof drops with its building) */
    const onG=P=>P.y<=gAt(Math.floor(P.x+N/2),Math.floor(P.z+N/2))+.15;let np=0;
    M.units.forEach(u=>{u.plant=u.pv.children.length>0&&u.pv.children.every(isPlantObj)&&onG(u.P);if(u.plant)np++});
    M.iu.forEach(u=>{const im=u.grp?u.grp[0].im:u.im;/* a model's origin is its base (a crown's own box starts up the trunk) */const w=u.grp?null:u.wm.elements;u.plant=!!(im.userData.fl||im.userData.plant)&&(u.grp?true:onG({x:w[12],y:w[13],z:w[14]}));if(u.plant&&w)u.PB=new THREE.Vector3(w[12],w[13],w[14]);if(u.plant)np++});RVC.plants=np;
    if(V.order==='wave'){/* from the landmark (the largest object) outward, by 2×2-cell blocks */const O=new THREE.Vector3(),b=new THREE.Box3();let best=-1;
      M.units.forEach(u=>{b.setFromObject(u.pv);const s=(b.max.x-b.min.x)*(b.max.z-b.min.z)*(b.max.y-b.min.y);if(s>best){best=s;O.set((b.min.x+b.max.x)/2,0,(b.min.z+b.max.z)/2)}});
      const all=M.units.concat(M.iu);let mr=1;all.forEach(u=>{const cx=Math.floor((u.P.x+N/2)/2)*2+1-N/2,cz=Math.floor((u.P.z+N/2)/2)*2+1-N/2;u.d=Math.hypot(cx-O.x,cz-O.z);if(u.d>mr)mr=u.d});all.forEach(u=>{u.k=u.d/mr})}
    RVC.lo=1e9;moveM(M,0);RVC.liftMs=performance.now()-c0;RVC.units=M.units.length;RVC.inst=M.iu.length;
    return {M,V,before,world,dur:Math.max(durOf(V),plantDur(V,M.pm)),cfg:RVC.v+RVC.pm+(RVC.sh||'')}};
  /* stop at once (a new town is being built): the old one is put back first; its 「できました」 is not shown */
  R3.rvStop=()=>{RVC.birdHi=true;RVC.doneAt=null;if(PRE){const p=PRE;PRE=null;land(p.M);shadowBack()}if(!RV)return;const r=RV;RV=null;land(r.M);shadowBack();RVC.running=false};
  /* 固まり対策: the split is heavy (hundreds of ms on a busy phone in a town with many buildings). With the fix it is done while 「つくっています」 still covers
     the town, a couple of frames after the built town has been drawn once (so a frozen shadow map holds the built town); the curtain then lifts on a ready town */
  R3.rvPrep=()=>{if(!RVC.fix||PRE||RV||!world||reduce.matches)return;const c0=performance.now();PRE=setup();RVC.prepMs=performance.now()-c0};
  /* done() runs once the town is fully there (at once with reduced motion) */
  R3.reveal=done=>{let S=null;if(PRE&&PRE.world===world&&PRE.cfg===RVC.v+RVC.pm+(RVC.sh||'')){S=PRE;PRE=null;RVC.usedPrep=true}else{R3.rvStop();RVC.usedPrep=false}
    if(!world||reduce.matches){RVC.doneAt=performance.now();RVC.same=true;done&&done();return}
    const c0=performance.now();if(!S)S=setup();RVC.revealMs=performance.now()-c0;
    RV={M:S.M,t:0,t0:performance.now(),done,sd:1/60,first:true,V:S.V,before:S.before,dur:S.dur};RVC.running=true;RVC.doneAt=null;RVC.startAt=performance.now()};
  /* birds are flying from the start and never drop; while objects are in the air they fly a little higher (above the highest drop), and glide back down after the landing */
  window.__rvBirdUp=()=>{if(reduce.matches)return 0;if(RV||PRE)return .9;if(!RVC.doneAt)return RVC.birdHi?.9:0;const e=(performance.now()-RVC.doneAt)/1400;return e>=1?0:.9*(1-e*e*(3-2*e))};
  const finish=()=>{const r=RV;RV=null;land(r.M);shadowBack();RVC.running=false;RVC.doneAt=performance.now();if(r.before)RVC.same=same(r.before,r.M);r.done&&r.done()};
  window.__rvSet=t=>{if(!RV)return false;move(t);return true};
  window.__rvFinish=()=>{if(RV)finish()};
  window.__rvDur=()=>Math.max(durOf(curV()),plantDur(curV(),RVC.pm||'A'));
  /* each frame. 0: as now, at most .1 s a frame. 1–5: the frame of the build itself does not count; after that each step is the recent frame time (eased), at most 1/20 s */
  R3.rvTick=()=>{if(!RV||RVC.manual)return;const now=performance.now(),V=RV.V,raw=(now-RV.t0)/1000;RV.t0=now;
    if(V.tick==='orig')RV.t+=Math.min(.1,raw)*RVC.speed;
    else if(RV.first)RV.first=false;else{RV.sd+=(Math.min(raw,1/20)-RV.sd)*.35;RV.t+=RV.sd*RVC.speed}
    if(RVC.tlog)RVC.tlog.push([now,RV.t]);
    if(RV.t<RV.dur){move(RV.t);return}finish()};
