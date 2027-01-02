/* [fireworks2] comparison panel (from the 花火まわり page) (this page only). The hash picks the variant of each topic (e.g. #C1, #B2, #A1D2); 0 is the app unchanged.
   Time, season, town and camera are buttons; the name decides the town, the season and time are set over it before the town is drawn. */
/* inside the comparison page's frame, the app's own scroll to the town must not move the page around it */
if(window.parent!==window){const f0=document.getElementById('fig');if(f0)f0.scrollIntoView=function(){}}
{const CFG=window.__NPCFG,Q=new URLSearchParams(location.search);
  const ST={town:CFG.towns[0][0],time:CFG.times[0],season:CFG.seasons?CFG.seasons[0]:null,cam:CFG.cams[0][0]};CFG.topics.forEach(tp=>{ST[tp.k]=tp.def});
  const parseHash=()=>{let ch=false;(location.hash.match(/[A-G]\d/g)||[]).forEach(m=>{const tp=CFG.topics.find(t=>t.k===m[0]);if(tp&&tp.cards.some(c=>c[0]===+m[1])&&ST[m[0]]!==+m[1]){ST[m[0]]=+m[1];ch=true}});return ch};
  parseHash();
  const flags=()=>{const F={};CFG.topics.forEach(tp=>{F[tp.k]=ST[tp.k]});window.__NP=F};
  flags();
  const mk0=makeTown;makeTown=(...a)=>{const T=mk0(...a),fx=new Set(T.fx);if(ST.season)T.season=ST.season;T.time=ST.time;
    if(CFG.fireworks){fx.add('fireworks');fx.delete('birds')}if(ST.season!=='冬')fx.delete('snow');if(T.time!=='昼')fx.delete('rainbow');if(T.time==='夜'&&!T.cv.has('estar'))fx.add('nocloud');
    T.fx=fx;T.tWhy=`比較用の「${T.time}」`;if(ST.season)T.sWhy=`比較用の「${T.season}」`;return T};
  const css=document.createElement('style');css.textContent=`
  .npp{margin:0 0 10px;background:#fbf4ea;border:1px solid #e4cfb2;border-radius:14px;padding:8px 12px 10px;font:12.5px/1.35 "Hiragino Sans","Noto Sans JP",sans-serif;color:#2b2622}
  .npp summary{font-weight:700;font-size:13.5px;cursor:pointer;list-style:none;display:flex;justify-content:space-between;align-items:center;gap:8px;color:#3a2a1e}
  .npp summary::-webkit-details-marker{display:none}.npp summary::after{content:'たたむ';font-size:11.5px;font-weight:500;color:#8a6f55}.npp:not([open]) summary::after{content:'ひらく'}
  .npp .tp{margin-top:6px}.npp .tp h4{margin:4px 0 3px;font-size:12px;color:#8a4a2a}
  .npp .vs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:5px}
  .npp .row{display:flex;flex-wrap:wrap;gap:6px 16px;margin-top:7px;align-items:center}
  .npp .gr{display:flex;flex-wrap:wrap;gap:4px;align-items:center}
  .npp .gl{font-size:11px;font-weight:700;color:#8a5a3a;margin-right:2px}
  .npp button,.npp a.vb{font:inherit;border:1px solid #dcc5a5;background:#fffaf3;color:#2b2622;border-radius:999px;padding:3px 10px;min-height:32px;cursor:pointer;text-decoration:none}
  .npp [aria-pressed=true],.npp a.vb[aria-current=true]{background:#2a2420;border-color:#2a2420;color:#fff}
  .npp button:focus-visible,.npp a:focus-visible{outline:3px solid #c8572c;outline-offset:2px}
  .npp .vb{display:block;width:100%;text-align:left;border-radius:10px;padding:5px 8px;min-height:0}
  .npp .vb b{font-weight:700}.npp .vb small{display:block;font-size:11px;opacity:.85}.npp .vb i{display:block;font-style:normal;font-size:10.5px;opacity:.7}
  .npp .st{font-size:11.5px;color:#8a6f55}
  @media (max-width:760px){.npp .vs{grid-template-columns:repeat(2,minmax(0,1fr))}}`;
  document.head.appendChild(css);
  const bx=document.createElement('details');bx.id='npp';bx.className='npp';bx.open=true;bx.setAttribute('aria-label',CFG.title);
  const hashFor=(k,v)=>'#'+CFG.topics.map(t=>t.k+(t.k===k?v:ST[t.k])).join('');
  bx.innerHTML=`<summary>${CFG.title}</summary>`+CFG.topics.map(tp=>`<div class="tp"><h4>${tp.name}</h4><nav class="vs" aria-label="${tp.name}の案">${tp.cards.map(([v,t,d,r])=>`<a class="vb" data-k="${tp.k}" data-v="${v}" href="#${tp.k}${v}"><b>${tp.k}${v} ${t}</b><small>${d}</small><i>${r}</i></a>`).join('')}</nav></div>`).join('')+
    `<div class="row"><div class="gr" role="group" aria-label="時間"><span class="gl">時間</span>${CFG.times.map(t=>`<button type="button" data-t="${t}">${t}</button>`).join('')}</div>`+
    (CFG.seasons?`<div class="gr" role="group" aria-label="季節"><span class="gl">季節</span>${CFG.seasons.map(t=>`<button type="button" data-s="${t}">${t}</button>`).join('')}</div>`:'')+
    `<div class="gr" role="group" aria-label="町"><span class="gl">町</span>${CFG.towns.map(([n,d])=>`<button type="button" data-n="${n}" title="${d}">${n}</button>`).join('')}</div>`+
    `<div class="gr" role="group" aria-label="カメラ"><span class="gl">カメラ</span>${CFG.cams.map(([k,t])=>`<button type="button" data-cam="${k}">${t}</button>`).join('')}</div><span class="st" id="npst" aria-live="polite"></span></div>`;
  $('fig').before(bx);
  const sync=()=>{bx.querySelectorAll('[data-k]').forEach(b=>{b.setAttribute('aria-current',ST[b.dataset.k]===+b.dataset.v);b.href=hashFor(b.dataset.k,b.dataset.v)});
    bx.querySelectorAll('[data-t]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.t===ST.time));bx.querySelectorAll('[data-s]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.s===ST.season));
    bx.querySelectorAll('[data-n]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.n===ST.town));bx.querySelectorAll('[data-cam]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.cam===ST.cam))};
  const note=t=>{$('npst').textContent=t};
  /* cameras: 'all' is the app's own view; any other names a focus point the town registered (world-local point and the plot's facing), seen from a direction given in the plot's frame */
  const camTo=()=>{const R3=window.__R3;if(!R3||!R3.dbg)return;const {world,THREE,controls}=R3.dbg();controls.maxPolarAngle=THREE.MathUtils.degToRad(80);window.__npNoLift=false;if(ST.cam==='all'){R3.fitAll();note('');return}
    const FW=window.__fw2;if((ST.cam==='low'||ST.cam==='side')&&FW&&FW.sh[0]){world.updateMatrixWorld(true);const L=town.lay,N=L.N,l0=FW.sh[0].l,cs=FW.sh.map(s=>s.c),cm=new THREE.Vector3();cs.forEach(c=>cm.add(new THREE.Vector3(...c)));cm.multiplyScalar(1/cs.length);
      const rc=new THREE.Raycaster(),ms=[];world.traverse(m=>{if(m.isMesh&&m.visible)ms.push(m)});const clear=(a,b)=>{const A=world.localToWorld(a.clone()),B=world.localToWorld(b.clone()),d=B.clone().sub(A),n=d.length();rc.set(A,d.normalize());rc.far=n*.98;return !rc.intersectObjects(ms,false).length};
      let P=null,Tg=null;
      if(ST.cam==='low'){/* from a street, at eye height, looking up at the shells */const R0=FW.sh[0].R;Tg=new THREE.Vector3(...cs[0]).add(new THREE.Vector3(0,-.75*R0,0));
        const cand=L.all.filter(c=>c.t==='road').map(c=>{const x=c.i-N/2+.5,z=c.j-N/2+.5,d=Math.hypot(x-l0[0],z-l0[2]);return {c,x,z,d}}).filter(o=>o.d>R0*1.3&&o.d<R0*4.2).sort((a,b)=>Math.abs(a.d-R0*2.3)-Math.abs(b.d-R0*2.3));
        const roomy=p=>[0,1,2,3,4,5,6,7].every(k=>clear(p,p.clone().add(new THREE.Vector3(Math.cos(k*.785)*.6,.25,Math.sin(k*.785)*.6))))&&clear(p,p.clone().add(new THREE.Vector3(0,1.5,0)))&&[[1,0,0],[-1,0,0],[0,0,1],[0,0,-1],[0,-1,0]].every(([a,b2,c])=>clear(p,new THREE.Vector3(...cs[0]).add(new THREE.Vector3(a*R0,b2*R0,c*R0))));
        for(const o of cand){const p=new THREE.Vector3(o.x,o.c.e*.3+.08,o.z);if(roomy(p)&&clear(p,Tg)){P=p;break}}
        if(!P)for(const o of cand){const p=new THREE.Vector3(o.x,o.c.e*.3+.08,o.z);if(clear(p,Tg)&&[[1,0,0],[-1,0,0],[0,-1,0]].every(([a,b2,c])=>clear(p,new THREE.Vector3(...cs[0]).add(new THREE.Vector3(a*R0,b2*R0,c*R0))))){P=p;break}}if(!P&&cand.length){const o=cand[0];P=new THREE.Vector3(o.x,o.c.e*.3+.07,o.z)}}
      else{/* beside the barge, across the water, low: the whole climb and the burst */Tg=new THREE.Vector3(l0[0],(l0[1]+cs[0][1])*.5+.7,l0[2]);
        for(const [hh,dd] of [[.9,13],[1.6,13],[.9,10],[2.4,13],[3.2,13]])for(let k=0;k<24&&!P;k++){const a=k*Math.PI/12,p=new THREE.Vector3(l0[0]+Math.sin(a)*dd,l0[1]+hh,l0[2]+Math.cos(a)*dd);if(clear(p,new THREE.Vector3(l0[0],l0[1]+.12,l0[2]))&&clear(p,new THREE.Vector3(l0[0],(l0[1]+cs[0][1])/2,l0[2]))&&clear(p,new THREE.Vector3(...cs[0])))P=p}
        if(!P)P=new THREE.Vector3(l0[0],l0[1]+.9,l0[2]+11)}
      if(P){controls.maxPolarAngle=THREE.MathUtils.degToRad(125);window.__npNoLift=true;controls.minDistance=Math.min(controls.minDistance,P.distanceTo(Tg)*world.getWorldScale(new THREE.Vector3()).x*.9);controls.autoRotate=false;R3.setPose({p:world.localToWorld(P),t:world.localToWorld(Tg)});window.__npLock=true;note('');return}}
    const C=CFG.camDef[ST.cam],F=window.__npFoc[C.f];if(!F){R3.fitAll();note('この町にはこの場所がありません');return}note('');world.updateMatrixWorld(true);
    const sc=world.getWorldScale(new THREE.Vector3()).x,dl=new THREE.Vector3(...C.dir).normalize().applyAxisAngle(new THREE.Vector3(0,1,0),F.face||0),
      off=dl.multiplyScalar(Math.cos(C.el)).add(new THREE.Vector3(0,Math.sin(C.el),0)).multiplyScalar(C.d),tl=F.p.clone().add(new THREE.Vector3(...(C.off||[0,0,0])));
    if(C.avoid){const rc=new THREE.Raycaster(),ms=[];world.traverse(m=>{if(m.isMesh&&m.visible)ms.push(m)});const base=dl.clone(),up=new THREE.Vector3(0,1,0);
      for(let k=0;k<12;k++){const a=(k%2?1:-1)*Math.ceil(k/2)*Math.PI/6,o2=base.clone().applyAxisAngle(up,a).multiplyScalar(Math.cos(C.el)*C.d).add(new THREE.Vector3(0,Math.sin(C.el)*C.d,0)),
        A=world.localToWorld(tl.clone()),B=world.localToWorld(tl.clone().add(o2)),dir=B.clone().sub(A),Ln=dir.length();rc.set(A.clone().addScaledVector(dir.normalize(),.08*sc),dir);rc.far=Ln;if(!rc.intersectObjects(ms,false).length){off.copy(o2);break}}}
    controls.autoRotate=false;controls.minDistance=Math.min(controls.minDistance,C.d*sc*.9);R3.setPose({p:world.localToWorld(tl.clone().add(off)),t:world.localToWorld(tl.clone())});window.__npLock=true};
  window.__npCam=camTo;
  const rebuild=()=>{if(!town||!R3.ready)return false;flags();const v=read();town=makeTown(v.mode,v.n1,v.b1,v.n2,v.b2);town.lay=layout(town);try{apply(town)}catch(e){}
    R3.build(town);camTo();window.__npBuilt=(window.__npBuilt||0)+1;return true};
  window.__npRebuild=rebuild;
  window.__npSet=o=>{Object.assign(ST,o);if(o.town){$('n1').value=ST.town}sync();return rebuild()};
  window.__npState=()=>({...ST});window.__npSetCam=c=>{ST.cam=c;sync();camTo()};
  addEventListener('hashchange',()=>{if(parseHash()){sync();rebuild()}else sync()});
  bx.addEventListener('click',e=>{const a=e.target.closest('a.vb');if(a){e.preventDefault();ST[a.dataset.k]=+a.dataset.v;history.replaceState(null,'',hashFor(a.dataset.k,a.dataset.v));sync();rebuild();return}
    const b=e.target.closest('[data-t],[data-s],[data-n],[data-cam]');if(!b)return;
    if(b.dataset.t){ST.time=b.dataset.t;sync();rebuild();return}if(b.dataset.s){ST.season=b.dataset.s;sync();rebuild();return}
    if(b.dataset.n){ST.town=b.dataset.n;$('n1').value=ST.town;sync();rebuild();return}ST.cam=b.dataset.cam;sync();camTo()});
  sync();
  $('n1').value=Q.get('n')||ST.town;$('b1').value=CFG.bday||'2000-07-01';syncMD();setMode('one');update();go();
  /* once the first town has risen, frame the chosen camera */
  {let n=0;const w=setInterval(()=>{if(++n>900){clearInterval(w);return}if(window.__R3&&$('mk').hidden&&!R3.busy&&town&&town.lay){clearInterval(w);setTimeout(()=>{camTo();window.__npReady=1},600)}},100)}
  setTimeout(()=>{$('mk')&&$('mk').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))},300);}
