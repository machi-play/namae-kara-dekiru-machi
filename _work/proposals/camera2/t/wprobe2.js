const L=require('./lib.js');(async()=>{const b=await L.launch();const p=await L.open(b,{v:2});const R=await L.rect(p);
await p.evaluate(()=>{window.__wl=[];addEventListener('wheel',e=>__wl.push([e.deltaX,e.deltaY,e.deltaMode,e.ctrlKey,e.target.tagName]),{capture:true})});
const x=R.x+R.w*.5,y=R.y+R.h*.5;await p.mouse.move(x,y);for(let i=0;i<3;i++){await p.mouse.wheel(0,-200);await L.sleep(50)}
console.log(JSON.stringify(await p.evaluate(()=>__wl)));const s=await L.st(p);console.log(JSON.stringify(s));
await p.keyboard.press('Control+0').catch(()=>{});
await p.click('#zIn');await L.sleep(1500);console.log('after + button',JSON.stringify(await L.st(p)));
await b.close()})();
