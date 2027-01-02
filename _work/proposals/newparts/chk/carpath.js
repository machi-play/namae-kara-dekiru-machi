// node chk/carpath.js file '{"C":1,"town":..}' : cars within a crossing cell: heading vs the road, lateral position, height vs the deck surface
const L=require('../lib.js');(async()=>{const [file,st]=process.argv.slice(2);const s=JSON.parse(st);const b=await L.launch();const p=await L.open(b,file,'C'+s.C,{width:400,height:300});await L.set(p,s);
const r=await p.evaluate(([TB])=>{window.__simHold=true;const {anim}=window.__R3.dbg();const X=window.__npXing,CARS=window.__npCars,R={n:0,maxAng:0,angAt:null,latMin:9,latMax:-9,maxPitch:0,ex:[]};
 for(let t=TB-5000;t<=TB+60000;t+=16){anim.forEach(f=>{try{f(t)}catch(e){}});if(t<TB)continue;
  for(const x of X)for(const c of CARS){const q=c.p;if(!q||!q.vis)continue;const dx=q.x-x.P.x,dz=q.z-x.P.z,al=dx*x.hx+dz*x.hz,n=-dx*x.hz+dz*x.hx;if(Math.abs(al)>.5||Math.abs(n)>.5)continue;
   R.n++;const dot=Math.abs(q.hx*x.hx+q.hz*x.hz),ang=Math.asin(Math.min(1,dot))*180/Math.PI;if(ang>R.maxAng){R.maxAng=ang;R.angAt=[+al.toFixed(3),+n.toFixed(3),t-TB]}
   const lat=Math.abs(al);R.latMin=Math.min(R.latMin,lat);R.latMax=Math.max(R.latMax,lat);R.maxPitch=Math.max(R.maxPitch,Math.abs(c.car.rotation.x)*180/Math.PI);
   if(ang>3&&R.ex.length<8)R.ex.push([+al.toFixed(3),+n.toFixed(3),+ang.toFixed(1),t-TB])}}
 return R},[L.TB]);console.log(JSON.stringify(r));console.log('errs',p.errs);await b.close()})();
