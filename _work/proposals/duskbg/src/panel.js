/* [duskbg] comparison panel (this page only): cards pick the variant by #v0..#v3; town, time of day and camera are buttons; 回す turns the view slowly all the way round. */
if(window.parent!==window){const f0=document.getElementById('fig');if(f0)f0.scrollIntoView=function(){}}
{const CFG=window.__CRCFG;
  const ST={v:CFG.def,town:0,scene:'夕方',cam:'all',spin:false};
  const parseHash=()=>{const m=location.hash.match(/^#v(\d)$/);if(m&&CFG.cards.some(c=>c[0]===+m[1])&&ST.v!==+m[1]){ST.v=+m[1];return true}return false};
  parseHash();
  const flags=()=>{window.__DBV=ST.v};flags();
  const mk0=makeTown;makeTown=(...a)=>{const T=mk0(...a),fx=new Set(T.fx),cv=new Set(T.cv);T.time=ST.scene==='朝'?'朝':'夕方';fx.delete('rainbow');
    if(ST.scene==='一番星')cv.add('estar');else cv.delete('estar');T.fx=fx;T.cv=cv;T.tWhy=`比較用の「${T.time}」`;return T};
  const css=document.createElement('style');css.textContent=`
  .crp{margin:0 0 10px;background:#f6f3ec;border:1px solid #d9d2c3;border-radius:14px;padding:8px 12px 10px;font:12.5px/1.4 "Zen Maru Gothic","Hiragino Sans","Noto Sans JP",sans-serif;color:#24231f}
  .crp h2{margin:0 0 6px;font-size:14px;font-weight:900;color:#24231f;display:flex;align-items:center;gap:8px}
  .crp h2::before{content:'';width:22px;height:12px;border-radius:2px;background:linear-gradient(90deg,#f2b230 0 55%,#9a4b35 55% 75%,#f4f4f4 75%);border:1px solid #9a9488}
  .crp .vs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:5px}
  .crp .row{display:flex;flex-wrap:wrap;gap:6px 16px;margin-top:8px;align-items:center}
  .crp .gr{display:flex;flex-wrap:wrap;gap:4px;align-items:center}
  .crp .gl{font-size:11px;font-weight:700;color:#6a6355;margin-right:2px}
  .crp button,.crp a.vb{font:inherit;border:1px solid #cfc7b6;background:#fffdf8;color:#24231f;border-radius:999px;padding:3px 10px;min-height:34px;cursor:pointer;text-decoration:none}
  .crp [aria-pressed=true],.crp a.vb[aria-current=true]{background:#24231f;border-color:#24231f;color:#fff}
  .crp button:focus-visible,.crp a:focus-visible{outline:3px solid #2f7d4f;outline-offset:2px}
  .crp a.vb{display:block;width:100%;text-align:left;border-radius:10px;padding:6px 8px;min-height:0}
  .crp .vb b{font-weight:900;display:block}.crp .vb small{display:block;font-size:11px;opacity:.92;margin-top:2px}.crp .vb i{display:block;font-style:normal;font-size:10.5px;opacity:.75;margin-top:3px}
  @media (max-width:900px){.crp .vs{grid-template-columns:repeat(2,minmax(0,1fr))}}
  @media (max-width:520px){.crp .vs{grid-template-columns:repeat(1,minmax(0,1fr))}}`;
  document.head.appendChild(css);
  const bx=document.createElement('section');bx.id='crp';bx.className='crp';bx.setAttribute('aria-label',CFG.title);
  bx.innerHTML=`<h2>${CFG.title}</h2><nav class="vs" aria-label="案">${CFG.cards.map(([v,t,d,r])=>`<a class="vb" data-v="${v}" href="#v${v}"><b>${v} ${t}</b><small>${d}</small>${r?`<i>参考：${r}</i>`:''}</a>`).join('')}</nav>`+
    `<div class="row"><div class="gr" role="group" aria-label="町"><span class="gl">町</span>${CFG.towns.map(([n,b,d],i)=>`<button type="button" data-tw="${i}">${d}</button>`).join('')}</div>`+
    `<div class="gr" role="group" aria-label="場面"><span class="gl">場面</span>${['夕方','一番星','朝'].map(t=>`<button type="button" data-sc="${t}">${t}</button>`).join('')}</div>`+
    `<div class="gr" role="group" aria-label="カメラ"><span class="gl">カメラ</span>${CFG.cams.map(([k,t])=>`<button type="button" data-cam="${k}">${t}</button>`).join('')}<button type="button" data-spin="1">回す</button></div></div>`;
  $('fig').before(bx);
  const sync=()=>{bx.querySelectorAll('[data-v]').forEach(b=>b.setAttribute('aria-current',ST.v===+b.dataset.v));bx.querySelectorAll('[data-tw]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.tw===ST.town));
    bx.querySelectorAll('[data-sc]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.sc===ST.scene));bx.querySelectorAll('[data-cam]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.cam===ST.cam));bx.querySelectorAll('[data-spin]').forEach(b=>b.setAttribute('aria-pressed',ST.spin))};
  /* cameras around the town's own centre, from the app's first view: turned by az (radians, to the left), looking down by el, at d times the first view's distance */
  const camTo=()=>{const R3=window.__R3;if(!R3||!R3.dbg)return;R3.fitAll();if(ST.cam==='all'&&!ST.az){R3.spin(ST.spin);return}const {camera,controls,THREE}=R3.dbg(),C=Object.assign({az:0,el:null,d:1},CFG.camDef[ST.cam]||{});
    const o=camera.position.clone().sub(controls.target),sp=new THREE.Spherical().setFromVector3(o);sp.theta+=C.az+(ST.az||0);if(C.el!=null)sp.phi=Math.PI/2-C.el;sp.radius*=C.d;
    controls.minDistance=Math.min(controls.minDistance,sp.radius*.9);R3.setPose({p:controls.target.clone().add(new THREE.Vector3().setFromSpherical(sp)),t:controls.target.clone()});window.__lgLock=true;R3.spin(ST.spin)};
  window.__lgCam=camTo;
  const rebuild=()=>{if(!town||!R3.ready)return false;flags();window.__lgFoc=[];const tw=CFG.towns[ST.town]||CFG.towns[0];$('n1').value=tw[0];$('b1').value=tw[1];syncMD();
    const v=read();town=makeTown(v.mode,v.n1,v.b1,v.n2,v.b2);town.lay=layout(town);try{apply(town)}catch(e){}
    R3.build(town);camTo();window.__lgBuilt=(window.__lgBuilt||0)+1;return true};
  window.__lgSet=o=>{Object.assign(ST,o);sync();if(o.v!=null&&location.hash!=='#v'+ST.v)history.replaceState(null,'','#v'+ST.v);if((o.cam||o.az!=null)&&Object.keys(o).every(k=>k==='cam'||k==='az')){camTo();return true}return rebuild()};
  window.__lgState=()=>({...ST});
  addEventListener('hashchange',()=>{if(parseHash()){sync();rebuild()}else sync()});
  bx.addEventListener('click',e=>{const a=e.target.closest('a.vb');if(a){e.preventDefault();ST.v=+a.dataset.v;history.replaceState(null,'','#v'+ST.v);sync();rebuild();return}
    const b=e.target.closest('[data-tw],[data-sc],[data-cam],[data-spin]');if(!b)return;
    if(b.dataset.spin){ST.spin=!ST.spin;sync();window.__R3&&window.__R3.spin(ST.spin);return}
    if(b.dataset.tw){ST.town=+b.dataset.tw;sync();rebuild();return}
    if(b.dataset.sc){ST.scene=b.dataset.sc;sync();rebuild();return}ST.cam=b.dataset.cam;ST.az=0;sync();camTo()});
  sync();
  {const tw=CFG.towns[ST.town];$('n1').value=tw[0];$('b1').value=tw[1]}syncMD();setMode('one');update();go();
  {let n=0;const w=setInterval(()=>{if(++n>900){clearInterval(w);return}if(window.__R3&&$('mk').hidden&&!R3.busy&&town&&town.lay){clearInterval(w);setTimeout(()=>{camTo();window.__lgReady=1},600)}},100)}
  setTimeout(()=>{$('mk')&&$('mk').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))},300);}
