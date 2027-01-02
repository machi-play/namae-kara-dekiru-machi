/* test page only (not part of the patch): the meeting demo. With ?meet=1 in the page's address (a long narrow pavement, or failing that a narrow spot by a post;
   ?meet=3 a narrow spot by a post (a lamp, a pole: a short narrowing with room for two before and after it); ?meet=2 a wide pavement, for contrast), once the town is up
   it picks a stretch of pavement, takes two of the walkers (the others are hidden for the while) and sets them walking toward each other from either side of it, so they meet
   there in a few seconds; the camera is held close by, looking across the pavement from the street. When they are past each other (or after 18 s) it starts again.
   A message {meet:'again'} from the comparison page starts it again at once, {meet:'1'|'2'|'3'} switches the stretch. Needs the test copies' accessors window.__wk and window.__wc. */
{const Q=new URLSearchParams(location.search);let mode=Q.get('meet');
  const tag=document.createElement('div');tag.setAttribute('aria-live','polite');
  tag.style.cssText='position:fixed;left:50%;top:8px;transform:translateX(-50%);z-index:99999;pointer-events:none;font:600 14px/1.4 sans-serif;background:rgba(20,18,16,.72);color:#fff;padding:4px 12px;border-radius:999px;white-space:nowrap;display:none';
  const say=t=>{tag.textContent=t;tag.style.display=t?'block':'none'};
  let W=null,D=null,t0=0,again=false,seenAt=0;
  /* a straight run of pavements through middle nodes (two pavements in line, nothing else there), from s both ways: [{s,d}] in order */
  const inl=n=>n&&n.kd==='mid'&&n.e.length===2&&n.e.every(e=>e.k==='p'&&e.lo);
  const runOf=s=>{const fw=(d)=>{const r=[];let cur=s,dd=d;for(let i=0;i<30;i++){const n=dd>0?cur.B:cur.A;if(!inl(n))break;const e=n.e.find(e=>e!==cur);if(e===s||r.some(x=>x.s===e))break;const de=e.A===n?1:-1;r.push({s:e,d:de});cur=e;dd=de}return r};
    return [...fw(-1).reverse().map(x=>({s:x.s,d:-x.d})),{s,d:1},...fw(1)]};
  /* its samples in order: where (x,y,z), how far along (t), the room across (wd), whether two fit side by side there (ok2, as the patch's own wider-spot test), on which walk and where on it */
  const samples=run=>{const out=[];let t=0,px=null,pz=null;run.forEach(({s,d},i)=>{const K=s.K;for(let j=0;j<K;j++){const k=d>0?j:K-1-j;if(i&&j===0)continue;const x=s.f[k*3],z=s.f[k*3+2];if(px!==null)t+=Math.hypot(x-px,z-pz);px=x;pz=z;
      out.push({x,y:s.f[k*3+1],z,t,wd:s.hi[k]-s.lo[k],ok2:Math.min(-s.lo[k],.06)+Math.min(s.hi[k],.06)>=.079,s,d,i,u:k/(K-1)*s.len,ck:!!s.ck})}});return out};
  const at=(sm,t)=>{let b=sm[0];for(const p of sm)if(Math.abs(p.t-t)<Math.abs(b.t-t))b=p;return b};
  /* the stretch: narrow (a part too narrow for the two to pass, on one walk, with room for two before and after it) or wide (room for two side by side all along), and room to walk up to it from both sides */
  /* (kind: 'long' a long narrow pavement (too narrow to pass side by side, wide enough to brush past: 4 cm or more), entered from a wide part, the other walker coming out of it;
     'post' a short narrowing; 'wide'). Each pick: the run, its samples, where the two set out (t1 going forward, t2 coming back) and where the camera looks (cc) */
  const pick=(P2,kind)=>{const need=.03*(P2[0].sc+P2[1].sc)+.006,seen=new Set();let best=null;
    for(const s0 of W.WS){if(s0.k!=='p'||!s0.lo||!s0.A||!s0.B||seen.has(s0))continue;const run0=runOf(s0);run0.forEach(r=>seen.add(r.s));
     for(const run of [run0,run0.slice().reverse().map(r=>({s:r.s,d:-r.d}))]){const sm=samples(run);if(sm.length<20)continue;const T=sm[sm.length-1].t;
      if(kind==='long'){const iv=[];sm.forEach((p,k)=>{if(p.wd<need){const l=iv[iv.length-1];if(l&&p.t-sm[l[1]].t<.1)l[1]=k;else iv.push([k,k])}});
        for(const [a,b] of iv){const ta=sm[a].t,tb=sm[b].t;if(tb-ta<.55||ta-.3<.16||ta+.5>T-.08)continue;const ins=sm.slice(a,b+1);if(ins.some(p=>p.wd<.04))continue;
          if(!sm.some(p=>p.ok2&&p.t<ta-.12&&p.t>ta-.45)||sm.some(p=>p.t>ta-.35&&p.t<ta-.03&&p.wd<need))continue;
          const sc=-Math.hypot(sm[a].x,sm[a].z)*.5;if(!best||sc>best.sc)best={sc,sm,run,t1:ta-.3,t2:ta+.5,cc:ta+.08,kind}}}
      else if(kind==='post'){/* the narrow parts, closer than 10 cm merged */const iv=[];sm.forEach((p,k)=>{if(p.wd<need){const l=iv[iv.length-1];if(l&&p.t-sm[l[1]].t<.1)l[1]=k;else iv.push([k,k])}});
        for(const [a,b] of iv){const ta=sm[a].t,tb=sm[b].t,c=(ta+tb)/2,L=(tb-ta)/2+.42;if(tb-ta>.35||c-L<.16||c+L>T-.16)continue;
          const one=sm.slice(a,b+1).every(p=>p.s===sm[a].s),before=sm.some(p=>p.ok2&&p.t<ta-.12&&p.t>ta-.45),after=sm.some(p=>p.ok2&&p.t>tb+.12&&p.t<tb+.45),
            clear=!sm.some(p=>p.t>c-L-.05&&p.t<c+L+.05&&p.wd<need&&(p.t<ta-.1||p.t>tb+.1)),ck=sm.some(p=>p.ck&&p.t>c-L&&p.t<c+L);
          /* (best on one walk with room on it before and after the narrow part, so the wait short of it is in view) */
          const sa=sm[a].s,m0=one?sm[a].u*(sm[a].d>0?1:-1)+(sm[a].d>0?0:sa.len):0,m1=one?sa.len-(sm[b].u*(sm[b].d>0?1:-1)+(sm[b].d>0?0:sa.len)):0,mg=one?Math.min(m0,m1):0;
          if(!before||!after||!clear)continue;const sc=(one?100:0)+Math.min(mg,.2)*200+(ck?0:20)-(tb-ta)*20-Math.hypot(sm[a].x,sm[a].z)*.5;if(!best||sc>best.sc)best={sc,sm,run,t1:c-L,t2:c+L,cc:c,kind}}}
      else for(let k=0;k<sm.length;k++){const c=sm[k].t,L=.42;if(c-L<.16||c+L>T-.16)continue;/* (room for two side by side all along, as the patch's own wider-spot test) */if(sm.some(p=>p.t>c-L-.05&&p.t<c+L+.05&&!p.ok2))continue;
        const ck=sm.some(p=>p.ck&&p.t>c-L&&p.t<c+L),sc=(ck?0:20)-Math.hypot(sm[k].x,sm[k].z)*.5;if(!best||sc>best.sc)best={sc,sm,run,t1:c-L,t2:c+L,cc:c,kind}}}}
    return best};
  const SAY={long:'すれちがい：細い歩道',post:'すれちがい：柱のわきの狭い所',wide:'すれちがい：広い歩道（くらべる用）'};
  /* a walker put at distance t along the run, going forward (dir 1) or back (-1), as if it had come along the run's walks before it */
  const place=(w,st,t,dir)=>{const p=at(st.sm,t),s=p.s,d=p.d*dir,q=W.pos(s,p.u,[0,0,0]);
    if(w.fm){for(const [o,m] of w.fm){o.material.dispose();o.material=m}w.fm=null}
    const hs=dir>0?st.run.slice(0,p.i).map(r=>({s:r.s,d:r.d})):st.run.slice(p.i+1).reverse().map(r=>({s:r.s,d:-r.d}));
    Object.assign(w,{s,d,u:p.u,hs:hs.slice(-6),xw:false,ox:0,oz:0,ovx:0,ovz:0,st:0,pz:700,yb:undefined,gb:null,sq:null,er:1e9,lv:0,m:'net',fv:0,fa:1,home:null,dv:null,rt:null,out:0,
      lg:0,lgt:0,vk:0,gl:0,lk:undefined,ckd:undefined,yd:0,yc:0,sd:0,ss:s,su:p.u,lxc:0,lxs:null,en:null,est:0,cv:0,x:q[0],y:q[1],z:q[2]});
    w.yaw=Math.atan2((s.q[0]-s.p[0])*d,(s.q[1]-s.p[1])*d);w.g.visible=true;if(w.g.scale.x<.99)w.g.scale.setScalar(1);w.g.position.set(w.x,w.y,w.z)};
  const start=()=>{const P=W.P,c=P.filter(w=>!w.G&&!w.wide),P2=(c.length>=2?c:P.filter(w=>!w.G)).slice(0,2);if(P2.length<2){say('すれちがえる人がいません');return}
    const st=mode==='2'?pick(P2,'wide'):mode==='3'?pick(P2,'post'):pick(P2,'long')||pick(P2,'post');if(!st){say(mode!=='2'?'このまちには、すれちがいを見せられる狭い歩道がありません':'広い歩道が見つかりません');return}
    const p=at(st.sm,st.cc),q=at(st.sm,st.cc+.05),e=[q.x-p.x,q.z-p.z],el=Math.hypot(...e)||1;e[0]/=el;e[1]/=el;
    /* the camera: from the street side of the pavement (against its outward side), 40 degrees round toward the first walker's way and 36 degrees up, 1.05 away */
    const o=p.s.o||[-e[1],e[0]],h=[-o[0]*Math.cos(.7)-e[0]*Math.sin(.7),-o[1]*Math.cos(.7)-e[1]*Math.sin(.7)],R=1.05,a=.63;
    D={st,P2,e,c:[p.x,p.y+.06,p.z],cam:[p.x+h[0]*R*Math.cos(a),p.y+.06+R*Math.sin(a),p.z+h[1]*R*Math.cos(a)],t:0,done:0};
    place(P2[0],st,st.t1,1);place(P2[1],st,st.t2,-1);say(SAY[st.kind])};
  let lt=-1;const tick=t=>{if(t===lt||W!==window.__wk||!mode)return;lt=t;if(!D)start();if(!D)return;const dt=D.t0?Math.min(60,t-D.t0):0;D.t0=t;D.t+=dt;
    /* the others are hidden for the while (they walk on out of sight and do not meet the two) */
    for(const w of W.P)if(!D.P2.includes(w)){w.g.visible=false;if(w.sh)w.sh.m.visible=false}
    const C=window.__wc,cam=C.camera,ctl=C.controls,wl=v=>C.world.localToWorld(cam.position.clone().set(...v));
    ctl.autoRotate=false;ctl.minDistance=Math.min(ctl.minDistance,.5);ctl.target.copy(wl(D.c));cam.position.copy(wl(D.cam));cam.lookAt(ctl.target);
    const [a,b]=D.P2,pr=w=>(w.x-D.c[0])*D.e[0]+(w.z-D.c[2])*D.e[1],off=w=>Math.abs((w.x-D.c[0])*D.e[1]-(w.z-D.c[2])*D.e[0])>.4;
    if(!D.done&&(pr(a)>pr(b)+.12||off(a)||off(b)||!a.g.visible||!b.g.visible))D.done=D.t;
    if(again||D.done&&D.t-D.done>1500||D.t>18000){again=false;const P2=D.P2,st=D.st;D.t=0;D.done=0;place(P2[0],st,st.t1,1);place(P2[1],st,st.t2,-1)}};
  /* (for the test's own frame capture: where the demo is, in its own time) */window.__meet={get t(){return D?D.t:-1},get on(){return !!D},get kind(){return D?D.st.kind:''}};
  addEventListener('message',e=>{const m=e.data&&e.data.meet;if(!m)return;if(m==='again')again=true;else{mode=String(m);D=null}});
  document.body.appendChild(tag);
  setInterval(()=>{if(!mode)return;const w=window.__wk;if(!w){if(window.__wc&&!seenAt)seenAt=performance.now();if(seenAt&&performance.now()-seenAt>15000)say('この案には、通りを歩く人がいません');return}
      if(w===W)return;if(!w.P.some(o=>o.g.visible&&o.g.scale.x>.99))return;W=w;D=null;W.anim.push(tick)},400)}
