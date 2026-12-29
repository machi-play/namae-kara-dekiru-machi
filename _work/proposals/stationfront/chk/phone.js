const L=require('./lib.js');(async()=>{const b=await L.launch();const c=await L.ctx(b,{width:390,height:844},{isMobile:true,hasTouch:true});const p=await L.page(c,'/home/user/proposals/stationfront/stationfront.html','#v2');
await L.set(p,{v:2,t:2,time:'昼',season:'冬',cam:'front'});await p.waitForTimeout(1500);await p.screenshot({path:'/tmp/claude-0/s/053378638906/scratchpad/sf/phone_v2.png',timeout:90000});
await L.set(p,{v:4,t:1,time:'夜',season:'夏',cam:'side'});await p.waitForTimeout(1500);await p.screenshot({path:'/tmp/claude-0/s/053378638906/scratchpad/sf/phone_v4.png',timeout:90000});
const c2=await L.ctx(b);const q=await L.page(c2,'/home/user/proposals/stationfront/stationfront.html','#v5');await L.set(q,{v:5,t:2,time:'昼',season:'冬',cam:'wide'});await q.waitForTimeout(1500);await q.screenshot({path:'/tmp/claude-0/s/053378638906/scratchpad/sf/pc_v5_wide.png',timeout:90000});
await L.set(q,{v:3,t:1,time:'昼',season:'夏',cam:'app'});await q.waitForTimeout(1500);await q.screenshot({path:'/tmp/claude-0/s/053378638906/scratchpad/sf/pc_v3_app.png',timeout:90000});
console.log('errs',JSON.stringify(p.errs),JSON.stringify(q.errs));await b.close()})();
