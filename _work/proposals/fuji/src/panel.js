/* [fuji] comparison panel (this page only): cards pick the variant by #v0, #v4, #v6, #v8; town, time of day and camera are buttons. The town is always in spring (藤 blooms late April to May). */
if(window.parent!==window){const f0=document.getElementById('fig');if(f0)f0.scrollIntoView=function(){}}
{const CFG=window.__FJCFG;
  const ST={v:CFG.def,town:0,scene:'昼',cam:'town'};
  const parseHash=()=>{const m=location.hash.match(/^#v(\d)$/);if(m&&CFG.cards.some(c=>c[0]===+m[1])&&ST.v!==+m[1]){ST.v=+m[1];return true}return false};
  parseHash();
  const flags=()=>{window.__FJV=ST.v};flags();
  const mk0=makeTown;makeTown=(...a)=>{const T=mk0(...a),fx=new Set(T.fx);T.time=ST.scene;T.season='春';
    if(T.time!=='昼')fx.delete('rainbow');T.fx=fx;T.tWhy=`比較用の「${T.season}・${T.time}」`;return T};
  const css=document.createElement('style');css.textContent=`
  .fjp{margin:0 0 10px;background:#f6f3ec;border:1px solid #d9d2c3;border-radius:14px;padding:8px 12px 10px;font:12.5px/1.4 "Zen Maru Gothic","Hiragino Sans","Noto Sans JP",sans-serif;color:#24231f}
  .fjp h2{margin:0 0 6px;font-size:14px;font-weight:900;color:#24231f}
  .fjp .vs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:5px}
  .fjp .row{display:flex;flex-wrap:wrap;gap:6px 16px;margin-top:8px;align-items:center}
  .fjp .gr{display:flex;flex-wrap:wrap;gap:4px;align-items:center}
  .fjp .gl{font-size:11px;font-weight:700;color:#6a6355;margin-right:2px}
  .fjp button,.fjp a.vb{font:inherit;border:1px solid #cfc7b6;background:#fffdf8;color:#24231f;border-radius:999px;padding:3px 10px;min-height:34px;cursor:pointer;text-decoration:none}
  .fjp [aria-pressed=true],.fjp a.vb[aria-current=true]{background:#24231f;border-color:#24231f;color:#fff}
  .fjp button:focus-visible,.fjp a:focus-visible{outline:3px solid #2f7d4f;outline-offset:2px}
  .fjp a.vb{display:block;width:100%;text-align:left;border-radius:10px;padding:6px 8px;min-height:0}
  .fjp .vb b{font-weight:900;display:block}.fjp .vb small{display:block;font-size:11px;opacity:.92;margin-top:2px}.fjp .vb i{display:block;font-style:normal;font-size:10.5px;opacity:.75;margin-top:3px}
  @media (max-width:900px){.fjp .vs{grid-template-columns:repeat(2,minmax(0,1fr))}}
  @media (max-width:520px){.fjp .vs{grid-template-columns:repeat(1,minmax(0,1fr))}}`;
  document.head.appendChild(css);
  const bx=document.createElement('section');bx.id='fjp';bx.className='fjp';bx.setAttribute('aria-label',CFG.title);
  bx.innerHTML=`<h2>${CFG.title}</h2><nav class="vs" aria-label="案">${CFG.cards.map(([v,t,d,r])=>`<a class="vb" data-v="${v}" href="#v${v}"><b>${v} ${t}</b><small>${d}</small>${r?`<i>参考：${r}</i>`:''}</a>`).join('')}</nav>`+
    `<div class="row"><div class="gr" role="group" aria-label="町"><span class="gl">町</span>${CFG.towns.map(([n,b,d],i)=>`<button type="button" data-tw="${i}">${d}</button>`).join('')}</div>`+
    `<div class="gr" role="group" aria-label="時間"><span class="gl">時間</span>${['昼','夕方'].map(t=>`<button type="button" data-sc="${t}">${t}</button>`).join('')}</div>`+
    `<div class="gr" role="group" aria-label="カメラ"><span class="gl">カメラ</span>${CFG.cams.map(([k,t])=>`<button type="button" data-cam="${k}">${t}</button>`).join('')}</div></div>`;
  $('fig').before(bx);
  const sync=()=>{bx.querySelectorAll('[data-v]').forEach(b=>b.setAttribute('aria-current',ST.v===+b.dataset.v));bx.querySelectorAll('[data-tw]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.tw===ST.town));
    bx.querySelectorAll('[data-sc]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.sc===ST.scene));bx.querySelectorAll('[data-cam]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.cam===ST.cam))};
  /* cameras: 'close' a corner of the field, 'walk' that corner from eye height, standing outside the trellis (away from its middle), 'plot' the plant in the flower plot nearest the middle, 'field' the field at the usual distance, 'town' the field and the town round it, 'all' the app's own first view (far: past the near/far switch) */
  const camTo=()=>{const R3=window.__R3;if(!R3||!R3.dbg||!town||!town.lay)return;const {world,THREE}=R3.dbg(),L=town.lay,N=L.N;if(ST.cam==='all'){R3.fitAll();return}
    const F=L.all.filter(c=>c.fld),P=L.all.filter(c=>c.flw&&!c.fld&&!c.o).sort((a,b)=>Math.hypot(a.i-N/2,a.j-N/2)-Math.hypot(b.i-N/2,b.j-N/2)),pt=c=>new THREE.Vector3(c.i-N/2+.5,c.e*.3,c.j-N/2+.5);
    let t,C=CFG.camDef[ST.cam],az=C?.az;if(ST.cam==='plot'){if(!P.length){R3.fitAll();return}t=pt(P[0])}else{if(!F.length){R3.fitAll();return}
      t=F.reduce((s,c)=>s.add(pt(c)),new THREE.Vector3()).divideScalar(F.length);if(ST.cam==='close'||ST.cam==='walk'){const c0=F.reduce((a,c)=>pt(c).distanceTo(t)>pt(a).distanceTo(t)?c:a,F[0]),m=t;t=pt(c0);
        if(ST.cam==='walk')az=Math.atan2(t.x-m.x,t.z-m.z)+.45;else t.lerp(m,.25)}}
    t.y+=C.dy;world.updateMatrixWorld(true);const sc=world.getWorldScale(new THREE.Vector3()).x,off=new THREE.Vector3(Math.sin(az)*Math.cos(C.el),Math.sin(C.el),Math.cos(az)*Math.cos(C.el)).multiplyScalar(C.d);
    R3.dbg().controls.autoRotate=false;R3.dbg().controls.minDistance=Math.min(R3.dbg().controls.minDistance,C.d*sc*.9);R3.setPose({p:world.localToWorld(t.clone().add(off)),t:world.localToWorld(t.clone())});window.__lgLock=true};
  window.__lgCam=camTo;
  const rebuild=()=>{if(!town||!R3.ready)return false;flags();const tw=CFG.towns[ST.town]||CFG.towns[0];$('n1').value=tw[0];$('b1').value=tw[1];syncMD();
    const v=read();town=makeTown(v.mode,v.n1,v.b1,v.n2,v.b2);town.lay=layout(town);try{apply(town)}catch(e){}
    R3.build(town);camTo();window.__lgBuilt=(window.__lgBuilt||0)+1;return true};
  window.__lgSet=o=>{Object.assign(ST,o);sync();if(o.v!=null&&location.hash!=='#v'+ST.v)history.replaceState(null,'','#v'+ST.v);if(o.cam&&Object.keys(o).length===1){camTo();return true}return rebuild()};
  window.__lgState=()=>({...ST});
  addEventListener('hashchange',()=>{if(parseHash()){sync();rebuild()}else sync()});
  bx.addEventListener('click',e=>{const a=e.target.closest('a.vb');if(a){e.preventDefault();ST.v=+a.dataset.v;history.replaceState(null,'','#v'+ST.v);sync();rebuild();return}
    const b=e.target.closest('[data-tw],[data-sc],[data-cam]');if(!b)return;
    if(b.dataset.tw){ST.town=+b.dataset.tw;sync();rebuild();return}
    if(b.dataset.sc){ST.scene=b.dataset.sc;sync();rebuild();return}ST.cam=b.dataset.cam;sync();camTo()});
  sync();
  {const tw=CFG.towns[ST.town];$('n1').value=tw[0];$('b1').value=tw[1]}syncMD();setMode('one');update();go();
  {let n=0;const w=setInterval(()=>{if(++n>900){clearInterval(w);return}if(window.__R3&&$('mk').hidden&&!R3.busy&&town&&town.lay){clearInterval(w);setTimeout(()=>{camTo();window.__lgReady=1},600)}},100)}
  setTimeout(()=>{$('mk')&&$('mk').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))},300);}
