// node finddir.js app_h.html : build two-name towns (reduced motion: no reveal) through the UI and print each one's bridge cells' directions
const {chromium}=require('playwright');const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';const [SRC]=process.argv.slice(2);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const p=await b.newPage({viewport:{width:600,height:450},reducedMotion:'reduce'});
 await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
 await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
 await p.goto('file://'+SRC,{timeout:0,waitUntil:'domcontentloaded'});await p.waitForFunction(()=>window.__R3h&&window.__R3h.ready,null,{timeout:0});
 const P=[['陽翔',5,'結愛',8],['真心',1,'彩桜',12],['健誠',11,'美奈',2],['湖雪',7,'虹七',10],['悠陸',4,'樹和',9],['平正',3,'直美',6],['太郎',10,'奈子',1],['蓮湊',2,'希彩',5],['勇翼',8,'珠井',11],['花山',6,'川海',3],['凪鯨',9,'滝湖',12],['星月',12,'雨冬',7]];
 for(const [n1,m1,n2,m2] of P){await p.evaluate(([n1,m1,n2,m2])=>{const $=i=>document.getElementById(i);for(let k=0;k<2;k++)$('op')?.click();$('m2').click();
   $('n1').value=n1;$('b1').value=`2000-${String(m1).padStart(2,'0')}-01`;$('n2').value=n2;$('b2').value=`2000-${String(m2).padStart(2,'0')}-01`;$('go').click()},[n1,m1,n2,m2]);
  await p.waitForFunction(()=>document.getElementById('mk').classList.contains('can'),null,{timeout:0,polling:500});
  const r=await p.evaluate(()=>{const T=window.__town(),C=T.lay.C,o={};C.forEach(r=>r.forEach(c=>{if(c&&c.t==='bridge')o[c.dir]=(o[c.dir]||0)+1}));return {name:T.name,time:T.time,dirs:o}});
  console.log(n1,m1,n2,m2,JSON.stringify(r))}
 await b.close()})();
