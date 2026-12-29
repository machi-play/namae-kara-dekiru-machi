// quick look: given hashes, cams, burst ages -> images
const L=require('./lib2.js');
const [list,cams,ages,town,season,tag]=[process.argv[2].split(','),process.argv[3].split(','),process.argv[4].split(',').map(Number),({r:'炎川',s:'炎海'})[process.argv[5]||'r'],({su:'夏',wi:'冬'})[process.argv[6]||'su'],process.argv[7]||'v'];
(async()=>{const b=await L.launch();const p=await L.open(b,list[0]);
for(const h of list){const F=+h.match(/F(\d)/)[1],G=+h.match(/G(\d)/)[1];await L.set(p,{F,G,town,season});
 for(const cam of cams){await p.evaluate(c=>window.__npSetCam(c),cam);await p.waitForTimeout(300);const T=await p.evaluate(()=>window.__fw2.T);
  for(const a of ages){await L.at(p,0,a<0?-a:T.r+T.p+a);await p.waitForTimeout(250);await L.shot(p,L.SP+`fw2/${tag}_${h}_${cam}_${a}.png`)}}
 console.log(h,p.errs.slice(0,3))}
await b.close()})();
