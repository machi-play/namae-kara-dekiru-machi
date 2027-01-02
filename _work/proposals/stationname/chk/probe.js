const L=require('./lib.js');
(async()=>{const b=await L.launch();const p=await L.open(b,'v1',{width:1000,height:700},'?n=旅');
 for(const n of ['旅子','駅子','旅太','連太','進一','軌道','途中','旅路','駅長','路線','旅行','旅館','進路','連休','通学','旅花','旅山','駅花','進子','連子']){await L.set(p,{town:n});
  const r=await p.evaluate(()=>{const F=window.__snFoc.platform;return F?{face:+(F.face*180/Math.PI).toFixed(0),S:window.__snS&&[window.__snS.nm,window.__snS.rd,window.__snS.ro,!!window.__snS.neg,!!window.__snS.pos],N:window.__R3.dbg().N}:null});console.log(n,JSON.stringify(r),p.errs.length)}
 await b.close()})();
