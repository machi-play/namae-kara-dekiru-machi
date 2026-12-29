/* report pictures (deviceScaleFactor 2): for each variant the whole page (panel + town) at the closest view of the platform name board,
   and the stage alone; plus the far-left corner after zooming at it (7).  usage: node final.js <phone 0|1> <variants> */
const L=require('./lib.js');const phone=process.argv[2]==='1',VS=(process.argv[3]||'01234').split('').map(Number);const OUT='/home/user/proposals/camera2/shots/';
require('fs').mkdirSync(OUT,{recursive:true});const tag=phone?'m':'d';
(async()=>{const b=await L.launch();
for(const v of VS){const p=await L.open(b,{phone,v});
  await p.evaluate(()=>window.scrollTo(0,0));await L.shot(p,`${OUT}page_${tag}_v${v}_all.png`,true);
  await p.evaluate(()=>__caSet({cam:'sign'}));await L.sleep(1500);await p.evaluate(()=>document.getElementById('stage').scrollIntoView({block:'center'}));
  await L.shot(p,`${OUT}sign_${tag}_v${v}.png`);
  /* 7: zoom at the far-left corner with the real gesture, five times */
  await p.evaluate(()=>__CAM().home());await L.settle(p);const s0=await L.st(p),Lh=s0.N/2-.5;
  for(let i=0;i<8;i++){const q=await L.proj(p,[-Lh,.35,-Lh]),R=await L.rect(p),M=phone?80:40;await L.G.pinch(p,Math.max(R.x+M,Math.min(R.x+R.w-M,q.cx)),Math.max(R.y+M,Math.min(R.y+R.h-M,q.cy)),2.2);const s=await L.settle(p);if(s.d<=s.min*1.02)break}
  await L.shot(p,`${OUT}corner_${tag}_v${v}.png`);
  console.log(tag,'v'+v,'errors',p.errs.length,p.errs.slice(0,3));await p.ctx.close()}
await b.close()})();
