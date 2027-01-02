const L=require('./lib.js');(async()=>{const b=await L.launch();
for(const phone of [false,true]){const p=await L.open(b,{phone,v:1});
console.log(phone,await p.evaluate(()=>JSON.stringify([CC.state(),CC.rect(),document.getElementById('tip').textContent])));
await p.screenshot({path:'/home/user/proposals/camctl/t/smoke_'+(phone?'m':'d')+'.png'});console.log(p.errs);await p.ctx.close()}
await b.close()})();
