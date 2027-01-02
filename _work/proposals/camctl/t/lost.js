/* can't get lost: random gesture sequences; after every gesture the screen centre must still be on the island and the target inside it.
   usage: node lost.js <phone 0|1> <variants> <gestures per variant> <seed> */
const L=require('./lib.js'),fs=require('fs');const {G,settle,shot,proj,rect,st,sleep}=L;
const phone=process.argv[2]==='1',VS=(process.argv[3]||'012345').split('').map(Number),NG=+(process.argv[4]||30);let seed=+(process.argv[5]||7);
const rnd=()=>{seed=(seed*1103515245+12345)&0x7fffffff;return seed/0x7fffffff};
const OUT='/home/user/proposals/camctl/t/lost_'+(phone?'m':'d')+'/';fs.mkdirSync(OUT,{recursive:true});
(async()=>{const b=await L.launch();const res={};
for(const v of VS){const p=await L.open(b,{phone,v});const R=await rect(p);const rx=()=>R.x+20+rnd()*(R.w-40),ry=()=>R.y+20+rnd()*(R.h-40);
  const kinds=['tap','dtap','drag','drag','pinchIn','pinchOut','pan','btnIn','btnOut','rot','auto','home','vdrag'];const log=[];let worst=1e9,fails=0;
  for(let i=0;i<NG;i++){const k=kinds[Math.floor(rnd()*kinds.length)],x=rx(),y=ry(),x2=rx(),y2=ry();
    try{if(k==='tap')await G.tap(p,x,y);else if(k==='dtap')await G.dtap(p,x,y);else if(k==='drag')await G.drag(p,x,y,x2,y2,{button:'left'});
      else if(k==='vdrag')await G.drag(p,x,y,x,y2);
      else if(k==='pinchIn')await G.pinch(p,x,y,2.2+rnd()*2);else if(k==='pinchOut'){if(phone)await G.two(p,x,y,120,40);else{await p.mouse.move(x,y);await p.keyboard.down('Control');for(let j=0;j<12;j++)await p.mouse.wheel(0,100);await p.keyboard.up('Control')}}
      else if(k==='pan'){if(phone)await G.two(p,x,y,40,40,x2-x,y2-y);else await G.drag(p,x,y,x2,y2,{button:rnd()<.5?'right':'left',shift:rnd()<.5})}
      else if(k==='btnIn')await G.btn(p,'zIn');else if(k==='btnOut')await G.btn(p,'zOut');else if(k==='rot')await G.btn(p,rnd()<.5?'rotL':'rotR');else if(k==='auto')await G.btn(p,'rotA');
      else if(k==='home'){if(await p.evaluate(()=>{const h=document.getElementById('ccHome');return h&&!h.hidden&&!h.classList.contains('off')}))await G.btn(p,'ccHome')}}catch(e){log.push('gesture error '+k+' '+e.message.slice(0,80))}
    if(rnd()<.35){await sleep(300)}else await settle(p,6000);/* sometimes the next gesture comes while the camera is still moving */
    const s=await st(p);
    const ok=await p.evaluate(()=>{const cam=window.__cam,t=window.__ctl.target,s=CC.state(),h=s.N/2;const dir=t.clone().sub(cam.position).normalize();const k=(0.35-cam.position.y)/dir.y;const gx=cam.position.x+dir.x*k,gz=cam.position.z+dir.z*k;
      return {inT:Math.abs(t.x)<=h&&Math.abs(t.z)<=h,gx,gz,inC:k>0&&Math.abs(gx)<=h+.01&&Math.abs(gz)<=h+.01,m:h-Math.max(Math.abs(gx),Math.abs(gz))}});
    worst=Math.min(worst,ok.m);if(!(ok.inT&&ok.inC)){fails++;log.push(`#${i} ${k} OFF: centre ground (${ok.gx.toFixed(2)},${ok.gz.toFixed(2)})`)}
    log.push(`#${i} ${k} zoom ${s.zoom.toFixed(2)} t(${s.tx.toFixed(2)},${s.tz.toFixed(2)}) auto ${s.auto}`)}
  await settle(p,8000);await shot(p,`${OUT}v${v}_end.png`);
  res[v]={fails,worstMargin:+worst.toFixed(2),N:(await st(p)).N,errs:p.errs};console.log(phone?'phone':'desk','v'+v,'fails',fails,'worst centre margin',worst.toFixed(2),'errors',p.errs.length,p.errs.slice(0,2));
  fs.writeFileSync(`${OUT}v${v}_log.txt`,log.join('\n'));await p.ctx.close()}
fs.writeFileSync(OUT+'res.json',JSON.stringify(res,null,1));await b.close()})();
