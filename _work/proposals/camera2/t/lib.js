const {chromium,devices}=require('playwright');
const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const PAGE='file:///home/user/proposals/camera2/camera2.html';
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const launch=()=>chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
/* desktop 1440x900 or phone 390x844 (touch), deviceScaleFactor 2 */
async function open(b,{phone=false,v=0,url=PAGE}={}){
  const c=await b.newContext(phone?{viewport:{width:390,height:844},deviceScaleFactor:2,isMobile:true,hasTouch:true,userAgent:devices['iPhone 13'].userAgent}:{viewport:{width:1440,height:900},deviceScaleFactor:2});
  const p=await c.newPage();p.errs=[];p.on('pageerror',e=>p.errs.push(e.message));p.on('console',m=>{if(m.type()==='error')p.errs.push('console: '+m.text())});p.phone=phone;
  await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
  await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));await p.route('https://fonts.gstatic.com/**',r=>r.fulfill({body:'',contentType:'font/woff2'}));
  await p.goto(url+'#v'+v);
  await p.waitForFunction(()=>window.__caReady,null,{timeout:180000});await sleep(2500);
  await p.evaluate(()=>{document.getElementById('stage').scrollIntoView({block:'center'});document.activeElement&&document.activeElement.blur()});await sleep(300);
  await p.waitForFunction(()=>!__CAM().rv(),null,{timeout:300000,polling:500});await p.evaluate(()=>{window.__noRender=true});if(phone)p.cdp=await c.newCDPSession(p);p.ctx=c;return p}
const st=p=>p.evaluate(()=>{const C=__CAM(),t=C.controls.target,d=C.camera.position.distanceTo(t);return {tx:t.x,ty:t.y,tz:t.z,d,min:C.controls.minDistance,max:C.controls.maxDistance,fitD:C.fitD,edgeD:C.edgeD,N:C.N}});
async function settle(p,max=12000){let prev=null,calm=0;const t0=Date.now();
  while(Date.now()-t0<max){await sleep(150);const s=await st(p);
    if(prev&&Math.abs(s.d-prev.d)<1e-3*s.d&&Math.abs(s.tx-prev.tx)<1e-3&&Math.abs(s.tz-prev.tz)<1e-3){if(++calm>=3)break}else calm=0;prev=s}
  return st(p)}
const rect=p=>p.evaluate(()=>{const r=document.querySelector('#stage canvas').getBoundingClientRect();return {x:r.left,y:r.top,w:r.width,h:r.height}});
async function shot(p,path,full=false){await p.evaluate(()=>{window.__noRender=false});await p.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>requestAnimationFrame(r)))));
  if(full){await p.screenshot({path});await p.evaluate(()=>{window.__noRender=true});return}const r=await rect(p);await p.screenshot({path,clip:{x:r.x,y:r.y,width:r.w,height:r.h},timeout:180000});await p.evaluate(()=>{window.__noRender=true})}
const proj=(p,P)=>p.evaluate(([x,y,z])=>{const C=__CAM(),v=new C.THREE.Vector3(x,y,z).project(C.camera),r=C.cvs.getBoundingClientRect();return {nx:v.x,ny:v.y,cx:r.left+(v.x+1)/2*r.width,cy:r.top+(1-v.y)/2*r.height,front:v.z<1}},P);
async function touch(p,type,pts){await p.cdp.send('Input.dispatchTouchEvent',{type,touchPoints:pts.map((q,i)=>({x:q[0],y:q[1],id:i+1,radiusX:4,radiusY:4,force:1}))})}
const G={
  async tap(p,x,y){if(p.phone){await touch(p,'touchStart',[[x,y]]);await sleep(40);await touch(p,'touchEnd',[])}else await p.mouse.click(x,y)},
  async dtap(p,x,y){if(p.phone){for(let i=0;i<2;i++){await touch(p,'touchStart',[[x,y]]);await sleep(30);await touch(p,'touchEnd',[]);await sleep(90)}}else await p.mouse.dblclick(x,y)},
  async drag(p,x0,y0,x1,y1,{button='left',steps=12}={}){
    if(p.phone){await touch(p,'touchStart',[[x0,y0]]);for(let i=1;i<=steps;i++){await touch(p,'touchMove',[[x0+(x1-x0)*i/steps,y0+(y1-y0)*i/steps]]);await sleep(16)}await touch(p,'touchEnd',[]);return}
    await p.mouse.move(x0,y0);await p.mouse.down({button});for(let i=1;i<=steps;i++){await p.mouse.move(x0+(x1-x0)*i/steps,y0+(y1-y0)*i/steps);await sleep(16)}await p.mouse.up({button})},
  async two(p,cx,cy,r0,r1,dx=0,dy=0,steps=14){const at=k=>{const r=r0+(r1-r0)*k,x=cx+dx*k,y=cy+dy*k;return [[x-r,y],[x+r,y]]};
    await touch(p,'touchStart',[at(0)[0]]);await touch(p,'touchStart',at(0));for(let i=1;i<=steps;i++){await touch(p,'touchMove',at(i/steps));await sleep(16)}await touch(p,'touchEnd',[at(1)[1]]);await touch(p,'touchEnd',[])},
  /* phone: a real two-finger pinch; desktop: the mouse wheel over the spot */
  async pinch(p,x,y,f=2.5){if(p.phone)return G.two(p,x,y,30,30*f);await p.mouse.move(x,y);for(let i=0;i<Math.round(Math.log(f)/.15);i++){await p.mouse.wheel(0,-200);await sleep(20)}},
  async ctrlpinch(p,x,y,f=2.5){await p.mouse.move(x,y);await p.keyboard.down('Control');for(let i=0;i<Math.round(Math.log(f)/Math.log(1/.955));i++){await p.mouse.wheel(0,-10);await sleep(10)}await p.keyboard.up('Control')},
  async pan(p,x0,y0,x1,y1){if(p.phone)return G.two(p,x0,y0,40,40,x1-x0,y1-y0,16);return G.drag(p,x0,y0,x1,y1,{button:'right',steps:16})},
};
module.exports={open,st,settle,rect,shot,proj,G,sleep,launch,touch};
