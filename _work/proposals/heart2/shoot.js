// node shoot.js hv month out [close|over] : one screenshot of the 3D view (#fig), panel hidden
const {chromium}=require('playwright');
(async()=>{const [hv,m,out,view='close',W='1200',H='740']=process.argv.slice(2);
  const b=await chromium.launch();const p=await b.newPage({viewport:{width:+W,height:+H+300}});
  const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',x=>{if(x.type()==='error')errs.push('console:'+x.text())});
  await p.goto(`file:///home/user/proposals/heart2/index.html?hv=${hv}&m=${m}`);
  await p.waitForFunction(()=>window.R3&&R3.lmG&&R3.lmG.heart&&document.getElementById('mk').hidden,null,{timeout:90000});
  await p.waitForTimeout(1200);
  await p.evaluate(()=>{document.getElementById('hvp').style.display='none'});
  await p.waitForTimeout(2000);if(view==='close'){await p.evaluate(()=>__HT.focus(4.2));await p.waitForTimeout(400);await p.evaluate(()=>__HT.focus(4.2))}
  await p.waitForTimeout(1500);
  await p.locator('#fig').screenshot({path:out});
  console.log(JSON.stringify({out,errs}));await b.close()})();
