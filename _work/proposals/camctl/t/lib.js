const {chromium,devices}=require('playwright');
const T3='/tmp/claude-0/s/053378638906/scratchpad/t3/node_modules/three/';
const URL='file:///home/user/proposals/camctl/test.html';
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
async function open(b,{phone=false,v=0,t=0}={}){
  const c=await b.newContext(phone?{...devices['iPhone 13']}:{viewport:{width:1280,height:860}});
  const p=await c.newPage();p.errs=[];p.on('pageerror',e=>p.errs.push(e.message));p.phone=phone;
  await p.route('https://cdn.jsdelivr.net/npm/three@0.160.0/**',r=>{const f=T3+r.request().url().split('three@0.160.0/')[1];r.fulfill({path:f,contentType:'application/javascript'})});
  await p.goto(URL+'#v'+v+(t?'-t'+t:''));
  await p.waitForFunction(()=>window.CC&&CC.state&&window.__R3.ready&&document.getElementById('intro').hidden,null,{timeout:90000});
  await p.evaluate(()=>{window.__noRender=true});await sleep(4000);
  await p.evaluate(()=>{document.getElementById('stage').scrollIntoView({block:'center'});document.activeElement&&document.activeElement.blur()});await sleep(300);
  if(phone)p.cdp=await c.newCDPSession(p);
  p.ctx=c;return p}
const st=p=>p.evaluate(()=>CC.state());
/* wait until the camera stops moving (rendering off meanwhile, so the per-frame easing runs at full speed) */
async function settle(p,max=15000){await p.evaluate(()=>{window.__noRender=true});let prev=null,calm=0;const t0=Date.now();
  while(Date.now()-t0<max){await sleep(120);const s=await st(p);
    if(prev&&!s.glide&&s.zoomTo===null&&Math.abs(s.d-prev.d)<1e-3*s.d&&Math.abs(s.tx-prev.tx)<1e-3&&Math.abs(s.tz-prev.tz)<1e-3&&Math.abs(s.az-prev.az)<1e-3&&Math.abs(s.polar-prev.polar)<1e-3){if(++calm>=3)break}else calm=0;prev=s}
  return st(p)}
async function shot(p,path){await p.evaluate(()=>{const r=document.getElementById('stage').getBoundingClientRect();if(r.top<0||r.bottom>innerHeight)document.getElementById('stage').scrollIntoView({block:'center'})});await p.evaluate(()=>{window.__noRender=false});await p.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>requestAnimationFrame(r)))));
  const r=await p.evaluate(()=>CC.rect());await p.screenshot({path,clip:{x:r.x,y:r.y,width:r.w,height:r.h}});await p.evaluate(()=>{window.__noRender=true});return r}
const proj=(p,P)=>p.evaluate(([x,y,z])=>CC.project(x,y,z),P);
const rect=p=>p.evaluate(()=>CC.rect());
/* ---- gestures ---- */
async function touch(p,type,pts){await p.cdp.send('Input.dispatchTouchEvent',{type,touchPoints:pts.map((q,i)=>({x:q[0],y:q[1],id:i+1,radiusX:4,radiusY:4,force:1}))})}
const G={
  async tap(p,x,y){if(p.phone){await touch(p,'touchStart',[[x,y]]);await sleep(40);await touch(p,'touchEnd',[])}else await p.mouse.click(x,y)},
  async dtap(p,x,y){if(p.phone){for(let i=0;i<2;i++){await touch(p,'touchStart',[[x,y]]);await sleep(30);await touch(p,'touchEnd',[]);await sleep(90)}}else await p.mouse.dblclick(x,y)},
  async drag(p,x0,y0,x1,y1,{button='left',shift=false,steps=12}={}){
    if(p.phone){await touch(p,'touchStart',[[x0,y0]]);for(let i=1;i<=steps;i++){await touch(p,'touchMove',[[x0+(x1-x0)*i/steps,y0+(y1-y0)*i/steps]]);await sleep(16)}await touch(p,'touchEnd',[]);return}
    if(shift)await p.keyboard.down('Shift');await p.mouse.move(x0,y0);await p.mouse.down({button});for(let i=1;i<=steps;i++){await p.mouse.move(x0+(x1-x0)*i/steps,y0+(y1-y0)*i/steps);await sleep(16)}await p.mouse.up({button});if(shift)await p.keyboard.up('Shift')},
  /* two fingers: start half-gap r0 around (cx,cy), end half-gap r1 around (cx+dx,cy+dy) */
  async two(p,cx,cy,r0,r1,dx=0,dy=0,steps=14){const at=k=>{const r=r0+(r1-r0)*k,x=cx+dx*k,y=cy+dy*k;return [[x-r,y],[x+r,y]]};
    await touch(p,'touchStart',[at(0)[0]]);await touch(p,'touchStart',at(0));for(let i=1;i<=steps;i++){await touch(p,'touchMove',at(i/steps));await sleep(16)}await touch(p,'touchEnd',[at(1)[1]]);await touch(p,'touchEnd',[])},
  async pinch(p,x,y,f=2.5){if(p.phone)return G.two(p,x,y,36,36*f);await p.mouse.move(x,y);await p.keyboard.down('Control');for(let i=0;i<Math.round(Math.log(f)/Math.log(1/.955));i++){await p.mouse.wheel(0,-100);await sleep(10)}await p.keyboard.up('Control')},
  async pan(p,x0,y0,x1,y1){if(p.phone)return G.two(p,x0,y0,40,40,x1-x0,y1-y0,16);return G.drag(p,x0,y0,x1,y1,{button:'right',steps:16})},
  async btn(p,id){await p.click('#'+id)},
};
module.exports={chromium,devices,open,settle,shot,proj,rect,st,G,sleep,launch:()=>chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']})};
