// node shot.js dirs(comma) '{focus json}' tag seasons(comma, - = as is) times(comma) ITEMNAME [W H]
const {chromium}=require('playwright');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const [V,F,TAG,SS,TT,IT,W,H]=process.argv.slice(2);const vs=V.split(','),FS=[].concat(JSON.parse(F)),seas=SS.split(','),times=TT.split(',');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
for(const f of FS)for(const v of vs)for(const s of seas)for(const t of times){const p=await b.newPage({viewport:{width:+(W||1500),height:+(H||900)},deviceScaleFactor:1});let err=[];p.on('pageerror',e=>err.push(e.message));
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const fp=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:fp,contentType:'application/javascript'})});
 await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
 await p.goto('file://'+__dirname+'/'+v+'/index.html');await p.waitForFunction(()=>window.__catK===0,null,{timeout:300000});
 if(s!=='-')await p.evaluate(s=>document.querySelector('#stbar button[data-s="'+s+'"]').click(),s);
 await p.evaluate(t=>document.querySelector('#stbar button[data-t="'+t+'"]').click(),t);await p.waitForTimeout(300);
 const k=await p.evaluate(([f,IT])=>{const k=CAT_ITEMS_ALL.findIndex(i=>i.n===IT);CAT_ITEMS_ALL[k].f=Object.assign({},CAT_ITEMS_ALL[k].f||{},f);return k},[f,IT]);await p.evaluate(k=>window.__catShow(k),k);await p.waitForTimeout(5000);
 await p.addStyleTag({content:'.sign,.rot,#home,.zm,#fig button{display:none!important}'});await p.waitForTimeout(300);
 const bb=await p.evaluate(()=>{const r=document.getElementById('fig').getBoundingClientRect();return {x:r.x,y:r.y+scrollY,width:r.width,height:r.height}});const out=TAG+(FS.length>1?'_'+FS.indexOf(f):'')+'_'+v+'_'+(s==='-'?'as':s)+'_'+t+'.png';await p.screenshot({path:out,clip:bb,fullPage:true,timeout:300000});console.log(out,'err',err.length,err.slice(0,2).join('|'));await p.close()}await b.close()})();
