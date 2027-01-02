const L=require('./lib.js');(async()=>{const b=await L.launch();const p=await L.open(b,{phone:true,v:+(process.argv[2]||2)});const R=await L.rect(p);
await p.evaluate(()=>{window.__pl=[];const c=__CAM().cvs;['pointerdown','pointerup','pointercancel'].forEach(k=>c.addEventListener(k,e=>__pl.push(k[7]+e.pointerId)))});
const pts=[[.5,.5],[.1,.1],[.9,.9],[.1,.9],[.5,.5],[.5,.5]];
for(const [fx,fy] of pts){await p.evaluate(()=>__CAM().home());await L.settle(p);await p.evaluate(()=>{__pl=[]});const x=R.x+Math.max(40,Math.min(R.w-40,R.w*fx)),y=R.y+Math.max(40,Math.min(R.h-40,R.h*fy));
 const el=await p.evaluate(([x,y])=>{const e=document.elementFromPoint(x,y);return e.tagName+'#'+e.id},[x-66,y]);
 await L.G.pinch(p,x,y,2.2);const s=await L.settle(p);console.log(fx,fy,el,'zoom',(s.fitD/s.d).toFixed(2),JSON.stringify(await p.evaluate(()=>__pl)))}
await b.close()})();
