const L=require('./lib.js');
(async()=>{const b=await L.launch();const p=await L.page(b,'file:///home/user/proposals/newparts/probe.html');await p.waitForTimeout(3000);
const names=process.argv[2].split(',');
const r=await p.evaluate(names=>names.map(n=>{try{const {makeTown,layout}=window.__app;const T=makeTown('one',n,'2000-07-01','','');T.lay=layout(T);const L=T.lay;
  const st=(L.lms||[]);let rail=null;L.all.forEach(c=>{if(c.o&&c.o.k==='lm'&&c.o.ref&&c.o.ref.rail)rail=c.o.ref.rail});
  const xing=rail?[rail.neg,rail.pos].reduce((a,R)=>a+R.cells.filter(c=>c.t==='road').length,0):0;
  const water=L.all.filter(c=>c.t==='river'||c.t==='sea').length;const houses=L.all.filter(c=>c.o&&c.o.k==='b'&&!c.o.apt).length,chim=L.all.filter(c=>c.o&&c.o.k==='b'&&c.o.chim).length;
  return [n,T.ter,T.season,T.time,[...T.fx].join('/'),st.join('/'),rail?(rail.neg.end+'|'+rail.pos.end):'-',xing,water,houses,chim].join(' ')}catch(e){return n+' ERR '+e.message}}),names);
console.log(r.join('\n'));console.log(p.errs.slice(0,3));await b.close()})();
