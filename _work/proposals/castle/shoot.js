// node shoot.js cv cond out [w h] [focusOpts JSON|none]
const {chromium}=require('playwright');
(async()=>{const [cv,c,out,W='1200',H='760',fo='']=process.argv.slice(2);
  const b=await chromium.launch();const p=await b.newPage({viewport:{width:+W,height:+H+400}});
  const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push('console:'+m.text())});
  await p.goto(`file:///home/user/proposals/castle/index.html?cv=${cv}&c=${c}`);
  await p.waitForFunction(()=>window.__castleAt&&document.getElementById('mk').hidden,null,{timeout:60000});
  await p.waitForTimeout(800);
  if(!process.env.SHOWP)await p.evaluate(()=>{const h=document.getElementById('cvp');h.open=false;h.style.display='none'});
  if(fo==='none'){}else if(fo)await p.evaluate(o=>window.__R3.focusCastle(o),JSON.parse(fo));else await p.evaluate(()=>document.getElementById('cfocus').click());
  await p.waitForTimeout(1500);
  await p.locator('#fig').screenshot({path:out});
  console.log(JSON.stringify({out,errs}));await b.close()})();
