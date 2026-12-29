const L=require('./lib.js');(async()=>{const b=await L.launch();const c=await L.ctx(b);const p=await L.page(c,'/home/user/proposals/stationfront/stationfront.html','#v0');
const out=process.argv[2]||'/tmp/claude-0/s/053378638906/scratchpad/sf';require('fs').mkdirSync(out,{recursive:true});
const jobs=JSON.parse(process.argv[3]||'[{"v":0}]');
for(const j of jobs){await L.set(p,j);await p.waitForTimeout(400);const st=await p.evaluate(()=>window.__sfState());await p.screenshot({path:`${out}/${j.tag||('v'+st.v+'_'+st.t+'_'+st.time+'_'+st.season+'_'+st.cam)}.png`});console.log(JSON.stringify(st))}
console.log('errs',JSON.stringify(p.errs.slice(0,5)));await b.close()})();
