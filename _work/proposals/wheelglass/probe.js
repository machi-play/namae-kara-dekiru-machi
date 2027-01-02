// node probe.js : which test names give a town with the wheel (landmark 'wheel' actually placed)
const {open}=require('./lib.js');
(async()=>{const {b,p,errs}=await open('',{width:900,height:600});
  const names=['輪','遊','喜','喜美','輪子','美輪','遊太','悦子','好美','円香','歓','大輪'];
  const r=await p.evaluate(ns=>__WGH.probe(ns),names);
  r.forEach(x=>console.log(x.join(' | ')));
  console.log('WH now',await p.evaluate(()=>R3.WH.length),'errs',JSON.stringify(errs));await b.close()})();
