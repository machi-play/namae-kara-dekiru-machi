// node page.js deadend.html outprefix W H : open #v0..#v3, every camera, screenshot the whole frame (dsf 2)
const L=require('./lib.js');const [HTML,OUT,W,H]=process.argv.slice(2);
(async()=>{for(const v of [0,1,2,3]){const {b,p,errs}=await L.open(HTML+'#v'+v,{width:+W||1100,height:+H||900},2);
  // the hash is part of the file url: open it like that
  await p.waitForFunction(()=>window.__deReady,null,{timeout:900000});
  for(const cam of (process.env.CAMS||'near,foot,front,top,all').split(',')){await p.evaluate(c=>window.__deSet({cam:c}),cam);await p.waitForTimeout(1500);await p.screenshot({path:`${OUT}_v${v}_${cam}.png`,timeout:240000})}
  console.log('v',v,JSON.stringify(await p.evaluate(()=>[window.__DEV,window.__deState()])),'errors',errs.length,errs.slice(0,3).join(' | '));await b.close()}})();
