/* edge reach: for each variant, bring each edge midpoint and corner of the island to the screen centre using real gestures, as far zoomed in as possible.
   usage: node reach.js <phone 0|1> <variants e.g. 012345> <town index> */
const L=require('./lib.js'),fs=require('fs');const {G,settle,shot,proj,rect,st,sleep}=L;
const phone=process.argv[2]==='1',VS=(process.argv[3]||'012345').split('').map(Number),TOWN=+(process.argv[4]||0);
const OUT='/home/user/proposals/camctl/t/reach_'+(phone?'m':'d')+'_t'+TOWN+'/';fs.mkdirSync(OUT,{recursive:true});
const inC=q=>q.front&&Math.abs(q.nx)<.25&&Math.abs(q.ny)<.25;
(async()=>{const b=await L.launch();const res={};
for(const v of VS){const p=await L.open(b,{phone,v,t:TOWN});const s0=await st(p),Lh=s0.N/2-.5;
  const PTS=[['角 左奥',-Lh,-Lh],['角 右奥',Lh,-Lh],['角 右手前',Lh,Lh],['角 左手前',-Lh,Lh],['辺 奥',0,-Lh],['辺 右',Lh,0],['辺 手前',0,Lh],['辺 左',-Lh,0]];
  for(const pt of PTS)pt.push(.35);/* the ground level the zoomed-in view centres on */
  res[v]={N:s0.N,maxZoom:s0.maxZoom,pts:[]};
  for(const [name,x,z,y] of PTS){await p.evaluate(()=>CC.reset());await settle(p);const P=[x,y,z];let R=await rect(p),cx=R.x+R.w/2,cy=R.y+R.h/2;
    const steps=[],far=name==='角 左奥';let best=0,n=0;
    const check=async()=>{const s=await st(p),q=await proj(p,P);if(inC(q))best=Math.max(best,s.zoom);return {s,q}};
    const step=async(label,g,fn)=>{R=await rect(p);cx=R.x+R.w/2;cy=R.y+R.h/2;if(far)await shot(p,`${OUT}v${v}_far_${n}.png`);await fn();const s=await settle(p);steps.push({label,g:g&&{...g,pts:(g.pts||[]).map(a=>[a[0]-R.x,a[1]-R.y])}});n++;return check()};
    await check();
    if(v===0){/* today: zoom with ＋ and turn all the way round at each zoom, looking for any pose that puts the spot in the middle */
      for(let lv=0;lv<4;lv++){if(lv)await step('＋',{k:'btn',id:'zIn'},()=>G.btn(p,'zIn'));
        for(let a=0;a<8;a++){const px=R.h*(Math.PI/4)/(2*Math.PI*.55);await G.drag(p,cx-px/2,cy,cx+px/2,cy,{steps:8});await settle(p);await check()}}}
    else if(v===1){for(let i=0;i<6;i++){const q=await proj(p,P);const {s}=await step(phone?'その場所でピンチ':'その場所でトラックパッドのピンチ',{k:'pinch',pts:[[q.cx,q.cy]]},()=>G.pinch(p,q.cx,q.cy,2.5));if(s.zoom>s.maxZoom*.98)break}}
    else if(v===2){let q=await proj(p,P);await step(phone?'タップ':'クリック',{k:'tap',pts:[[q.cx,q.cy]]},()=>G.tap(p,q.cx,q.cy));
      for(let i=0;i<4;i++){q=await proj(p,P);const {s}=await step(phone?'ダブルタップ':'ダブルクリック',{k:'dtap',pts:[[q.cx,q.cy]]},()=>G.dtap(p,q.cx,q.cy));if(s.zoom>s.maxZoom*.98)break}}
    else if(v===3){let q=await proj(p,P);await step(phone?'タップ':'クリック',{k:'tap',pts:[[q.cx,q.cy]]},()=>G.tap(p,q.cx,q.cy));
      for(let i=0;i<5;i++){q=await proj(p,P);const {s}=await step(phone?'ピンチ':'トラックパッドのピンチ',{k:'pinch',pts:[[q.cx,q.cy]]},()=>G.pinch(p,q.cx,q.cy,2.5));if(s.zoom>s.maxZoom*.98)break}}
    else if(v===4){for(let i=0;i<4;i++){const {s}=await step('＋',{k:'btn',id:'zIn'},()=>G.btn(p,'zIn'));if(s.zoom>s.maxZoom*.98)break}
      for(let i=0;i<6;i++){const q=await proj(p,P);if(inC(q)&&Math.hypot(q.nx,q.ny)<.08)break;
        /* a stroke through the middle of the screen, in the direction that brings the spot toward the middle (at most 40% of the screen, like a thumb) */
        const t=await st(p),q2=await proj(p,[t.tx+(x-t.tx)*.15,.35,t.tz+(z-t.tz)*.15]);let ux=cx-q2.cx,uy=cy-q2.cy;const un=Math.hypot(ux,uy)||1;ux/=un;uy/=un;
        const lim=Math.min(R.w,R.h)*.4,m=q.front?Math.min(lim,Math.hypot(cx-q.cx,cy-q.cy)):lim,dx=ux*m,dy=uy*m,sx=cx-dx/2,sy=cy-dy/2;
        await step(phone?'2本指でずらす':'右ドラッグでずらす',{k:'pan',pts:[[sx,sy],[sx+dx,sy+dy]]},()=>G.pan(p,sx,sy,sx+dx,sy+dy))}}
    else if(v===5){for(let i=0;i<4;i++){const {s}=await step('＋',{k:'btn',id:'zIn'},()=>G.btn(p,'zIn'));if(s.zoom>s.maxZoom*.98)break}
      for(let i=0;i<5;i++){const s=await st(p);let dl=Math.atan2(-x,-z)-s.az;dl=Math.atan2(Math.sin(dl),Math.cos(dl));if(Math.abs(dl)<.03)break;
        let px=-dl*R.h/(2*Math.PI*.55);px=Math.max(-R.w*.8,Math.min(R.w*.8,px));await step('横ドラッグで回す',{k:'drag',pts:[[cx-px/2,cy+R.h*.2],[cx+px/2,cy+R.h*.2]]},()=>G.drag(p,cx-px/2,cy+R.h*.2,cx+px/2,cy+R.h*.2,{steps:14}))}}
    const fin=await check();if(far)await shot(p,`${OUT}v${v}_far_${n}.png`);await shot(p,`${OUT}v${v}_${PTS.findIndex(a=>a[0]===name)}.png`);
    const r={name,x,z,best:+best.toFixed(2),finZoom:+fin.s.zoom.toFixed(2),finNdc:[+fin.q.nx.toFixed(2),+fin.q.ny.toFixed(2)],gestures:steps.length,steps:far?steps:undefined};res[v].pts.push(r);
    console.log(phone?'phone':'desk','v'+v,name,'best',r.best,'fin',r.finZoom,r.finNdc,'g',r.gestures)}
  res[v].errs=p.errs;console.log('v'+v,'errors',p.errs.length,p.errs.slice(0,3));await p.ctx.close()}
let old={};try{old=JSON.parse(fs.readFileSync(OUT+'res.json','utf8'))}catch(e){}fs.writeFileSync(OUT+'res.json',JSON.stringify(Object.assign(old,res),null,1));await b.close()})();
