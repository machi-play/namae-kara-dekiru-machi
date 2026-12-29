const L=require('./lib.js');
(async()=>{const {b,p,errs}=await L.open('/home/user/proposals/deadend/deadend.html#v1',{width:1100,height:1400});
 for(let i=0;i<12;i++){await p.waitForTimeout(10000);console.log(i,JSON.stringify(await p.evaluate(()=>{const C=window.__DEC&&__DEC();const R=C&&C.rv();return {dec:!!C,rv:R?{t:typeof R.t==='number'?R.t:typeof R.t,keys:Object.keys(R).join()}:null,busy:String(window.__R3&&!!__R3.busy),mk:document.getElementById('mk').hidden,ready:String(window.__deReady),hidden:document.hidden}})))}
 console.log(errs);await b.close()})();
