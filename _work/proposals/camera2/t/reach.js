/* 7: zoom in on each corner and edge middle of the island with the real gesture (desktop: mouse wheel, and trackpad pinch = ctrl+wheel; phone: two-finger pinch),
   always over the spot where it is now on screen. Reports how far in it got and where the spot ended up on screen (ndc; |x|,|y|<1 = on screen).
   6: at the closest zoom, a double click / double tap: does the view jump back out to the whole island (the middle)?
   usage: node reach.js <phone 0|1> <variants> */
const L=require('./lib.js');const phone=process.argv[2]==='1',VS=(process.argv[3]||'02').split('').map(Number);const OUT='/home/user/proposals/camera2/t/';
(async()=>{const b=await L.launch();
for(const v of VS){const p=await L.open(b,{phone,v});const s0=await L.st(p),Lh=s0.N/2-.5;
  const PTS=[['corner far-left',-Lh,-Lh],['corner far-right',Lh,-Lh],['corner near-right',Lh,Lh],['corner near-left',-Lh,Lh],['edge far',0,-Lh],['edge right',Lh,0],['edge near',0,Lh],['edge left',-Lh,0]];
  for(const how of phone?['pinch']:['wheel','ctrlpinch'])for(const [name,x,z] of (how==='ctrlpinch'?PTS.filter((_,i)=>i%3===0):PTS)){await p.evaluate(()=>__CAM().home());await L.settle(p);let q;
    for(let i=0;i<9;i++){q=await L.proj(p,[x,.35,z]);if(!q.front)break;const R=await L.rect(p);const M=phone?80:40,cx=Math.max(R.x+M,Math.min(R.x+R.w-M,q.cx)),cy=Math.max(R.y+M,Math.min(R.y+R.h-M,q.cy));
      await L.G[how==='ctrlpinch'?'ctrlpinch':'pinch'](p,cx,cy,2.2);const s=await L.settle(p);if(s.d<=s.min*1.02)break}
    const s=await L.st(p);q=await L.proj(p,[x,.35,z]);
    console.log(phone?'phone':'desk','v'+v,how.padEnd(9),name.padEnd(17),'zoom x'+(s.fitD/s.d).toFixed(2),'(max x'+(s.fitD/s.min).toFixed(2)+')','spot ndc',[q.nx.toFixed(2),q.ny.toFixed(2)].join(','),Math.abs(q.nx)<1&&Math.abs(q.ny)<1&&q.front?'ON SCREEN':'off screen','target',s.tx.toFixed(2),s.tz.toFixed(2));
    if(name==='corner far-left')await L.shot(p,`${OUT}reach_${phone?'m':'d'}_v${v}_${how}.png`)}
  /* 6: zoom in on a spot off the middle to the closest, then double tap / double click there */
  await p.evaluate(()=>__CAM().home());await L.settle(p);for(let i=0;i<14;i++){const q=await L.proj(p,[Lh*.5,.35,Lh*.3]),R=await L.rect(p),M=phone?80:40;await L.G.pinch(p,Math.max(R.x+M,Math.min(R.x+R.w-M,q.cx)),Math.max(R.y+M,Math.min(R.y+R.h-M,q.cy)),1.8);const s=await L.settle(p);if(s.d<=s.min*1.02)break}
  const a=await L.st(p);const R=await L.rect(p);await L.G.dtap(p,R.x+R.w*.5,R.y+R.h*.55);await L.sleep(400);const c=await L.settle(p);
  console.log(phone?'phone':'desk','v'+v,'double-tap at closest: before d',a.d.toFixed(2),'target',a.tx.toFixed(2),a.tz.toFixed(2),'-> after d',c.d.toFixed(2),'target',c.tx.toFixed(2),c.tz.toFixed(2),c.d>a.d*1.5?'JUMPED OUT TO THE MIDDLE':'stayed close');
  console.log('v'+v,'errors',p.errs.length,p.errs.slice(0,3));await p.ctx.close()}
await b.close()})();
