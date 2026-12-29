/* [momo] comparison panel (this page only): cards pick the variant by #v and its number (a card may show a label in its place); town, scene and camera are buttons */
if(window.parent!==window){const f0=document.getElementById('fig');if(f0)f0.scrollIntoView=function(){}}
{const CFG=window.__MMCFG;
  const ST={v:CFG.def,town:0,scene:'momo',cam:'walk'};
  const parseHash=()=>{const m=location.hash.match(/^#v(\d+)$/);if(m&&CFG.cards.some(c=>c[0]===+m[1])&&ST.v!==+m[1]){ST.v=+m[1];return true}return false};
  parseHash();
  const flags=()=>{window.__MOMOV=ST.v;window.__MUC=ST.scene==='ume'?1:0;FLC.momo=CFG.col[ST.v]};flags();
  const css=document.createElement('style');css.textContent=`
  .mmp{margin:0 0 10px;background:#f6f3ec;border:1px solid #d9d2c3;border-radius:14px;padding:8px 12px 10px;font:12.5px/1.4 "Zen Maru Gothic","Hiragino Sans","Noto Sans JP",sans-serif;color:#24231f}
  .mmp h2{margin:0 0 6px;font-size:14px;font-weight:900;color:#24231f;display:flex;align-items:center;gap:8px}
  .mmp h2::before{content:'';width:14px;height:14px;border-radius:50%;background:radial-gradient(circle,#c8325f 0 22%,#f27aa6 24% 100%);border:1px solid #b05070}
  .mmp .vs{display:grid;grid-template-columns:repeat(${CFG.cards.length>3?2:3},minmax(0,1fr));gap:5px}
  .mmp .row{display:flex;flex-wrap:wrap;gap:6px 16px;margin-top:8px;align-items:center}
  .mmp .gr{display:flex;flex-wrap:wrap;gap:4px;align-items:center}
  .mmp .gl{font-size:11px;font-weight:700;color:#6a6355;margin-right:2px}
  .mmp button,.mmp a.vb{font:inherit;border:1px solid #cfc7b6;background:#fffdf8;color:#24231f;border-radius:999px;padding:3px 10px;min-height:34px;cursor:pointer;text-decoration:none}
  .mmp [aria-pressed=true],.mmp a.vb[aria-current=true]{background:#24231f;border-color:#24231f;color:#fff}
  .mmp button:focus-visible,.mmp a:focus-visible{outline:3px solid #2f7d4f;outline-offset:2px}
  .mmp a.vb{display:block;width:100%;text-align:left;border-radius:10px;padding:6px 8px;min-height:0}
  .mmp .vb b{font-weight:900;display:block}.mmp .vb small{display:block;font-size:11px;opacity:.92;margin-top:2px}.mmp .vb i{display:block;font-style:normal;font-size:10.5px;opacity:.75;margin-top:3px}
  @media (max-width:700px){.mmp .vs{grid-template-columns:repeat(1,minmax(0,1fr))}}`;
  document.head.appendChild(css);
  const bx=document.createElement('section');bx.id='mmp';bx.className='mmp';bx.setAttribute('aria-label',CFG.title);
  bx.innerHTML=`<h2>${CFG.title}</h2><nav class="vs" aria-label="案">${CFG.cards.map(([v,t,d,r,l])=>`<a class="vb" data-v="${v}" href="#v${v}"><b>${l||v} ${t}</b><small>${d}</small>${r?`<i>参考：${r}</i>`:''}</a>`).join('')}</nav>`+
    `<div class="row"><div class="gr" role="group" aria-label="町"><span class="gl">町</span>${CFG.towns.map(([n,b,d],i)=>`<button type="button" data-tw="${i}">${d}</button>`).join('')}</div>`+
    `<div class="gr" role="group" aria-label="場面"><span class="gl">場面</span>${CFG.scenes.map(([k,t])=>`<button type="button" data-sc="${k}">${t}</button>`).join('')}</div>`+
    `<div class="gr" role="group" aria-label="カメラ"><span class="gl">カメラ</span>${CFG.cams.map(([k,t])=>`<button type="button" data-cam="${k}">${t}</button>`).join('')}</div></div>`;
  $('fig').before(bx);
  const sync=()=>{bx.querySelectorAll('[data-v]').forEach(b=>b.setAttribute('aria-current',ST.v===+b.dataset.v));bx.querySelectorAll('[data-tw]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.tw===ST.town));
    bx.querySelectorAll('[data-sc]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.sc===ST.scene));bx.querySelectorAll('[data-cam]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.cam===ST.cam))};
  /* cameras (world-local spots recorded while the town was built): the field's cells (__mFld) and the plot plants (__mPl) */
  const camTo=()=>{const R3=window.__R3;if(!R3||!R3.dbg)return;const {world,THREE}=R3.dbg();const F=window.__mFld||[],Pl=(window.__mPl||[]).filter(p=>!p[4]);
    if(ST.cam==='far'||!F.length&&ST.cam!=='tree'&&ST.cam!=='ume'){R3.fitAll();return}
    world.updateMatrixWorld(true);
    if(ST.cam==='walk'){/* down the 花桃の里's walk from its near end, looking down it at 12 degrees, just over the crowns (the app's lowest view is 10 degrees), else the field */const W=window.__mWk||[];
      if(W.length){const ax=W[0][3],ln=ax?W[0][2]+W[0][4]:W[0][0]+W[0][4],S=W.map(w=>(ax?w[0]:w[2])+w[5]),s0=Math.min(...S),y=W[0][1],
          P3=(s,h)=>ax?new THREE.Vector3(s,y+h,ln):new THREE.Vector3(ln,y+h,s);
        R3.dbg().controls.autoRotate=false;R3.dbg().controls.minDistance=Math.min(R3.dbg().controls.minDistance,.3);
        R3.setPose({p:world.localToWorld(P3(s0-.35,.5)),t:world.localToWorld(P3(s0+1.4,.12))});window.__lgLock=true;return}
      /* no walk (the other cards): the field view */}
    const sc=world.getWorldScale(new THREE.Vector3()).x;let t,az,el,d;
    const cx=F.reduce((s,f)=>s+f[0],0)/Math.max(1,F.length),cz=F.reduce((s,f)=>s+f[2],0)/Math.max(1,F.length),cy=F.length?F[0][1]:0;
    if(ST.cam==='field'||ST.cam==='walk'){t=new THREE.Vector3(cx,cy+.05,cz);az=.6;el=.62;d=3.4}
    else if(ST.cam==='both'){/* the field and the plot plants nearest it in one frame */const p=Pl.reduce((m,p)=>!m||Math.hypot(p[0]-cx,p[2]-cz)<Math.hypot(m[0]-cx,m[2]-cz)?p:m,null);
      if(!p){R3.fitAll();return}const dd=Math.hypot(p[0]-cx,p[2]-cz);t=new THREE.Vector3((p[0]+cx)/2,cy+.05,(p[2]+cz)/2);az=Math.atan2(p[0]-cx,p[2]-cz)+1.57;el=.5;d=1.6+dd*1.3}
    else if(ST.cam==='close'){const e=F.reduce((m,f)=>f[0]+f[2]>m[0]+m[2]?f:m,F[0]);t=new THREE.Vector3(e[0]+.18,e[1]+(window.__mWk&&window.__mWk.length?.3:.09),e[2]+.18);az=.6;el=.42;d=window.__mWk&&window.__mWk.length?1.1:.62}
    else{const L=ST.cam==='ume'?(()=>{let best=null;Pl.forEach(a=>{if(a[3]!=='momo')return;Pl.forEach(b=>{if(b[3]!=='ume')return;const dd=Math.hypot(a[0]-b[0],a[2]-b[2]);if(dd>.25&&dd<.9&&(!best||dd<best[2]))best=[a,b,dd]})});return best})():null;
      if(L){t=new THREE.Vector3((L[0][0]+L[1][0])/2,L[0][1]+.13,(L[0][2]+L[1][2])/2);az=Math.atan2(L[1][2]-L[0][2],-(L[1][0]-L[0][0]));el=.25;d=.62+L[2]*.6}
      else{const p=Pl.find(p=>p[3]==='momo')||Pl[0];if(!p){R3.fitAll();return}t=new THREE.Vector3(p[0],p[1]+.14,p[2]);az=.6;el=.22;d=.55}}
    const off=new THREE.Vector3(Math.sin(az)*Math.cos(el),Math.sin(el),Math.cos(az)*Math.cos(el)).multiplyScalar(d);
    R3.dbg().controls.autoRotate=false;R3.dbg().controls.minDistance=Math.min(R3.dbg().controls.minDistance,d*sc*.9);R3.setPose({p:world.localToWorld(t.clone().add(off)),t:world.localToWorld(t.clone())});window.__lgLock=true};
  window.__lgCam=camTo;
  const rebuild=()=>{if(!town||!R3.ready)return false;flags();window.__mFld=[];window.__mPl=[];window.__mWk=[];const tw=CFG.towns[ST.town]||CFG.towns[0];$('n1').value=tw[0];$('b1').value=tw[1];syncMD();
    const v=read();town=makeTown(v.mode,v.n1,v.b1,v.n2,v.b2);town.lay=layout(town);try{apply(town)}catch(e){}
    R3.build(town);{let n=0;const w=setInterval(()=>{if(++n>600){clearInterval(w);return}if(!R3.busy){clearInterval(w);camTo();window.__lgBuilt=(window.__lgBuilt||0)+1}},100)}return true};
  window.__lgSet=o=>{Object.assign(ST,o);sync();if(o.v!=null&&location.hash!=='#v'+ST.v)history.replaceState(null,'','#v'+ST.v);if(o.cam&&Object.keys(o).length===1){camTo();return true}return rebuild()};
  window.__lgState=()=>({...ST});
  addEventListener('hashchange',()=>{if(parseHash()){sync();rebuild()}else sync()});
  bx.addEventListener('click',e=>{const a=e.target.closest('a.vb');if(a){e.preventDefault();ST.v=+a.dataset.v;history.replaceState(null,'','#v'+ST.v);sync();rebuild();return}
    const b=e.target.closest('[data-tw],[data-sc],[data-cam]');if(!b)return;
    if(b.dataset.tw){ST.town=+b.dataset.tw;sync();rebuild();return}
    if(b.dataset.sc){ST.scene=b.dataset.sc;if(ST.scene==='ume')ST.cam='ume';else if(ST.cam==='ume')ST.cam='tree';sync();rebuild();return}ST.cam=b.dataset.cam;sync();camTo()});
  sync();
  {const tw=CFG.towns[ST.town];$('n1').value=tw[0];$('b1').value=tw[1]}syncMD();setMode('one');update();go();
  {let n=0;const w=setInterval(()=>{if(++n>900){clearInterval(w);return}if(window.__R3&&$('mk').hidden&&!R3.busy&&town&&town.lay){clearInterval(w);setTimeout(()=>{camTo();window.__lgReady=1},600)}},100)}
  setTimeout(()=>{$('mk')&&$('mk').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))},300);}
