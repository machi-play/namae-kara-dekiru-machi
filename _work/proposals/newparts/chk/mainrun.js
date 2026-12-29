// node chk/mainrun.js file.html name out.png : build a town in the app page by its UI and shoot the view; reports page errors
const L=require('../lib.js');(async()=>{const [file,name,out]=process.argv.slice(2);const b=await L.launch();const p=await L.page(b,'file://'+file,{width:1000,height:760});
await p.waitForTimeout(3000);await p.evaluate(n=>{document.getElementById('m1').click();document.getElementById('n1').value=n;document.getElementById('n1').dispatchEvent(new Event('input',{bubbles:true}));document.getElementById('b1').value='2000-07-01';},name);
await p.waitForTimeout(500);await p.evaluate(()=>document.getElementById('go').click());
for(let i=0;i<120;i++){await p.waitForTimeout(1000);await p.evaluate(()=>{const m=document.getElementById('mk');if(m&&!m.hidden)m.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))});if(i>25&&await p.evaluate(()=>!!document.querySelector('#fig canvas')))break}
await p.waitForTimeout(8000);await p.locator('#fig canvas').first().screenshot({path:out,timeout:120000});console.log('errs',JSON.stringify(p.errs));await b.close()})();
