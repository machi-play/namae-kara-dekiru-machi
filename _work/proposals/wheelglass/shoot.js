// node shoot.js : shots/v{v}_{cd}_{cam}.png for every variant x 昼/夜/冬 x close/face/q34/graze/home (wheel stopped at a0=0), panel hidden; page errors
const {open,D}=require('./lib.js');const fs=require('fs');fs.mkdirSync(D+'shots',{recursive:true});
(async()=>{const {b,p,errs}=await open('',{width:1000,height:700});
  await p.evaluate(()=>{document.getElementById('wgp').style.display='none'});const fig=await p.locator('#fig').boundingBox();
  const only=process.argv[2]?process.argv[2].split(','):null;
  for(const cd of ['hiru','yoru','fuyu'])for(const v of (process.env.VS?process.env.VS.split(",").map(Number):[0,1,2,3,4,5,6,7])){if(only&&!only.includes(cd+v))continue;
    await p.evaluate(([cd,v])=>{__WGH.cd=cd;WG.v=v;__WGH.rebuild()},[cd,v]);await p.waitForTimeout(600);
    for(const cam of ['close','face','q34','graze','home']){await p.evaluate(c=>__WGH.focus(c),cam);await p.waitForTimeout(cam==='home'?900:600);
      await p.screenshot({path:`${D}shots/v${v}_${cd}_${cam}.png`,clip:fig})}
    console.log(cd,v)}
  console.log('pageerrors:',JSON.stringify(errs));await b.close()})();
