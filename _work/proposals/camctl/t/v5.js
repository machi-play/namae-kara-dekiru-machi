const L=require('./lib.js');const {G,settle,shot,st}=L;(async()=>{const b=await L.launch();const p=await L.open(b,{phone:true,v:5});
for(const far of [false,true]){await p.evaluate(f=>{CC.v5far=f;CC.reset()},far);await settle(p);for(let i=0;i<3;i++){await G.btn(p,'zIn');await settle(p)}
 for(const k of [0,1]){await shot(p,`/home/user/proposals/camctl/t/v5_${far?'far':'near'}_${k}.png`);const R=await L.rect(p);await G.drag(p,R.x+R.w*.3,R.y+R.h*.7,R.x+R.w*.3+R.h*(Math.PI/4)/(2*Math.PI*.55),R.y+R.h*.7);await settle(p)}}
console.log(p.errs, await p.evaluate(()=>[document.getElementById('ccHome').className,document.getElementById('ccHome').hidden]));await b.close()})();
