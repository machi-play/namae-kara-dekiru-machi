const L=require('./lib.js');(async()=>{const NM=['旅','中央','新大塚','東中野原','南千住大橋','西多摩川原町','タビビ','ハナミズキ'];const V=(process.env.FV||'1,2,3,4,5').split(',').map(Number);
const b=await L.launch();const c=await L.ctx(b);const p=await L.page(c,'/home/user/proposals/stationfront/stationfront.html','#v0');const out=[];
for(const v of V)for(const nm of NM){await p.evaluate(nm=>{window.__sfName=nm},nm);await L.set(p,{v,t:0,time:'昼',season:'夏',cam:'front'});
 const f=await p.evaluate(()=>window.__sfFit.slice());out.push({v,nm,f});const bad=f.filter(x=>!x.ok);const mins=Math.min(...f.map(x=>x.s/x.s0));
 console.log(v,nm,'n',f.length,'bad',bad.length,'minScale',mins.toFixed(2),JSON.stringify(f.map(x=>x.id+':'+(x.s/x.s0).toFixed(2))));if(v===1||nm.length>=5)await p.screenshot({path:`/tmp/claude-0/s/053378638906/scratchpad/sf/fit_${v}_${nm}.png`,timeout:90000}).catch(()=>console.log('shot timeout'))}
require('fs').writeFileSync('/tmp/claude-0/s/053378638906/scratchpad/fit'+(process.env.FV||'')+'.json',JSON.stringify(out));console.log('errs',JSON.stringify(p.errs));await b.close()})();
