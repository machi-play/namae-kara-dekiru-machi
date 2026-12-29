const L=require('./lib2.js');
(async()=>{const b=await L.launch();const p=await L.open(b,'F0G0');console.log('open',p.errs);
 for(const h of [[2,1],[3,2],[4,3],[5,4],[6,3],[1,0],[0,3],[6,0]]){await L.set(p,{F:h[0],G:h[1]});await L.at(p,0,(await p.evaluate(()=>window.__fw2.T.r+window.__fw2.T.p))+1.0);await p.waitForTimeout(300);await L.shot(p,L.SP+`fw2/s_F${h[0]}G${h[1]}.png`);console.log(h,p.errs.slice(0,3),await p.evaluate(()=>JSON.stringify(window.__fw2.T)))}
 await b.close()})();
