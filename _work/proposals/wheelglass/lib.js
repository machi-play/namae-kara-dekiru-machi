// shared Playwright setup: three.js from the local copy, page errors collected, the page opened and ready
const {chromium}=require('playwright');const D='/home/user/proposals/wheelglass/';
const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
async function open(qs='',vp={width:1200,height:800},reduce=false){const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
  const ctx=await b.newContext({viewport:vp,reducedMotion:reduce?'reduce':'no-preference'});const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error'&&!/fonts\.g|ERR_|Failed to load resource/.test(m.text()))errs.push('console:'+m.text())});
  await p.route(/cdn\.jsdelivr\.net\/npm\/three@0\.160\.0\//,r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'text/javascript'})});
  await p.route(/fonts\.(googleapis|gstatic)\.com/,r=>r.abort());
  await p.goto('file://'+D+'index.html'+qs);await p.waitForFunction(()=>window.__WGH&&__WGH.ready,null,{timeout:240000});await p.waitForTimeout(800);
  return {b,p,errs}}
module.exports={open,D};
