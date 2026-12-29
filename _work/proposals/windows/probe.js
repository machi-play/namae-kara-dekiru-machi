// node probe.js name1,name2,... : the house kinds each name's town gets (to choose the test towns)
const {open}=require('./lib.js');
(async()=>{const names=(process.argv[2]||'大輝,和美,翔太').split(',');const {b,p,errs}=await open();
  for(const n of names){const r=await p.evaluate(n=>{__WNH.TOWNS[0]=[n,'','2000-05-01'];__WNH.tn=0;__WNH.rebuild();const s=__WNH.stats();return {n,houses:s.houses,kinds:s.kinds,calls:s.calls,tris:s.tris}},n);console.log(JSON.stringify(r))}
  console.log('errs',JSON.stringify(errs));await b.close()})();
