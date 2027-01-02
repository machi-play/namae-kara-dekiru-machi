// node t5.js file hash town time cam : run the sim until a car waits at a closed crossing, then shoot
const L=require('./lib.js');(async()=>{const [file,hash,town,time,cam]=process.argv.slice(2);const b=await L.launch();const p=await L.open(b,file,hash);await L.set(p,{town,time});
const r=await p.evaluate(([TB])=>{window.__simHold=true;const {anim}=window.__R3.dbg();const X=window.__npXing,CARS=window.__npCars;
  for(let t=TB-20000;t<=TB+200000;t+=16){anim.forEach(f=>{try{f(t)}catch(e){}});if(t<TB)continue;
    for(const x of X){if(!x.down)continue;for(const c of CARS){if(!c.p||!c.p.vis)continue;const dx=x.P.x-c.p.x,dz=x.P.z-c.p.z,D=dx*c.p.hx+dz*c.p.hz,lat=Math.abs(dx*c.p.hz-dz*c.p.hx),par=Math.abs(c.p.hx*x.hx+c.p.hz*x.hz);
      if(par<.4&&lat<.55&&D>.45&&D<.6&&window.__npTrainState&&window.__npTrain.tr.visible)return {t:t-TB,D}}}}return null},[L.TB]);
console.log(JSON.stringify(r));if(r){await p.evaluate(c=>window.__npSetCam(c),cam);await p.waitForTimeout(900);await L.shot(p,L.SP+'s_wait_'+hash+'_'+town+time+'_'+cam+'.png');console.log('shot')}
console.log('errs',p.errs);await b.close()})();
