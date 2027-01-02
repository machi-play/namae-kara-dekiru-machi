const L=require('./lib2.js');
(async()=>{const b=await L.launch();const p=await L.open(b,'F6G3');for(const town of ['炎川','炎海']){await L.set(p,{town,cam:'side'});const T=await p.evaluate(()=>window.__fw2.T);await L.at(p,0,T.r+T.p+1.0);await p.waitForTimeout(300);await L.shot(p,L.SP+'fw2/side_'+(town==='炎川'?'r':'s')+'.png');
 await L.set(p,{town,cam:'low'});await L.at(p,0,T.r+T.p+1.0);await p.waitForTimeout(300);await L.shot(p,L.SP+'fw2/low_'+(town==='炎川'?'r':'s')+'.png')}console.log(p.errs);await b.close()})();
