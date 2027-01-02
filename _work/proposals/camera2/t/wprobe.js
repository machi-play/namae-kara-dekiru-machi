const L=require('./lib.js');(async()=>{const b=await L.launch();const p=await L.open(b,{v:2});const R=await L.rect(p);console.log('rect',JSON.stringify(R),'scrollY',await p.evaluate(()=>scrollY));
for(const [fx,fy] of [[.5,.5],[.2,.2],[.5,.12]]){await p.evaluate(()=>__CAM().home());await L.settle(p);const x=R.x+R.w*fx,y=R.y+R.h*fy;
 const el=await p.evaluate(([x,y])=>{const e=document.elementFromPoint(x,y);return e.tagName+'#'+e.id+'.'+e.className},[x,y]);
 await p.mouse.move(x,y);for(let i=0;i<5;i++){await p.mouse.wheel(0,-100);await L.sleep(30)}const s=await L.settle(p);console.log(fx,fy,el,'zoom',(s.fitD/s.d).toFixed(2),'t',s.tx.toFixed(2),s.tz.toFixed(2),'scrollY',await p.evaluate(()=>scrollY))}
await b.close()})();
