/* [lotlevel] comparison panel (this page only): cards pick the variant by #v0, #v1 (window.__LLV, read by layout and build); town and camera are buttons. */
if(window.parent!==window){const f0=document.getElementById('fig');if(f0)f0.scrollIntoView=function(){}}
{const CFG=window.__LLCFG;
  const ST={v:CFG.def,town:0,cam:'first'};
  const parseHash=()=>{const m=location.hash.match(/^#v(\d)$/);if(m&&CFG.cards.some(c=>c[0]===+m[1])&&ST.v!==+m[1]){ST.v=+m[1];return true}return false};
  parseHash();
  const flags=()=>{window.__LLV=ST.v};flags();
  const css=document.createElement('style');css.textContent=`
  .llp{margin:0 0 10px;background:#f6f3ec;border:1px solid #d9d2c3;border-radius:14px;padding:8px 12px 10px;font:12.5px/1.4 "Zen Maru Gothic","Hiragino Sans","Noto Sans JP",sans-serif;color:#24231f}
  .llp h2{margin:0 0 6px;font-size:14px;font-weight:900;color:#24231f}
  .llp .vs{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:5px}
  .llp .row{display:flex;flex-wrap:wrap;gap:6px 16px;margin-top:8px;align-items:center}
  .llp .gr{display:flex;flex-wrap:wrap;gap:4px;align-items:center}
  .llp .gl{font-size:11px;font-weight:700;color:#6a6355;margin-right:2px}
  .llp button,.llp a.vb{font:inherit;border:1px solid #cfc7b6;background:#fffdf8;color:#24231f;border-radius:999px;padding:3px 10px;min-height:34px;cursor:pointer;text-decoration:none}
  .llp [aria-pressed=true],.llp a.vb[aria-current=true]{background:#24231f;border-color:#24231f;color:#fff}
  .llp button:focus-visible,.llp a:focus-visible{outline:3px solid #2f7d4f;outline-offset:2px}
  .llp a.vb{display:block;width:100%;text-align:left;border-radius:10px;padding:6px 8px;min-height:0}
  .llp .vb b{font-weight:900;display:block}.llp .vb small{display:block;font-size:11px;opacity:.92;margin-top:2px}.llp .vb i{display:block;font-style:normal;font-size:10.5px;opacity:.75;margin-top:3px}
  @media (max-width:1000px){.llp .vs{grid-template-columns:repeat(3,minmax(0,1fr))}}
  @media (max-width:560px){.llp .vs{grid-template-columns:repeat(1,minmax(0,1fr))}}`;
  document.head.appendChild(css);
  const bx=document.createElement('section');bx.id='llp';bx.className='llp';bx.setAttribute('aria-label',CFG.title);
  bx.innerHTML=`<h2>${CFG.title}</h2><nav class="vs" aria-label="案">${CFG.cards.map(([v,t,d,r])=>`<a class="vb" data-v="${v}" href="#v${v}"><b>${v} ${t}</b><small>${d}</small>${r?`<i>参考：${r}</i>`:''}</a>`).join('')}</nav>`+
    `<div class="row"><div class="gr" role="group" aria-label="町"><span class="gl">町</span>${CFG.towns.map(([n,b,d],i)=>`<button type="button" data-tw="${i}">${d}</button>`).join('')}</div>`+
    `<div class="gr" role="group" aria-label="カメラ"><span class="gl">カメラ</span>${CFG.cams.map(([k,t])=>`<button type="button" data-cam="${k}">${t}</button>`).join('')}</div></div>`;
  $('fig').before(bx);
  const sync=()=>{bx.querySelectorAll('[data-v]').forEach(b=>b.setAttribute('aria-current',ST.v===+b.dataset.v));bx.querySelectorAll('[data-tw]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.tw===ST.town));
    bx.querySelectorAll('[data-cam]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.cam===ST.cam))};
  /* cameras: 'first' the app's own first view; 'near' closer, from the same side, on the plot named for the town (where its park or shrine stands in 0, the same cell for every card); 'top' from high above the whole island (as steep as the app's controls allow) */
  const camTo=()=>{const R3=window.__R3;if(!R3||!R3.dbg)return;R3.fitAll();if(ST.cam==='first')return;const {world,THREE,camera,controls,N}=R3.dbg();world.updateMatrixWorld(true);
    const off=camera.position.clone().sub(controls.target),L=off.length();let t=controls.target.clone(),p;
    if(ST.cam==='near'){const tw=CFG.towns[ST.town],[i,j]=tw[3];t=world.localToWorld(new THREE.Vector3(i-N/2+.5,.3,j-N/2+.5));p=t.clone().add(off.clone().multiplyScalar(.42))}
    else{const h=new THREE.Vector3(off.x,0,off.z).normalize().multiplyScalar(L*.06);p=t.clone().add(new THREE.Vector3(h.x,L*1.3,h.z))}
    controls.autoRotate=false;controls.minDistance=Math.min(controls.minDistance,p.distanceTo(t)*.9);controls.maxDistance=Math.max(controls.maxDistance,p.distanceTo(t)*1.1);R3.setPose({p,t});window.__lgLock=true};
  window.__lgCam=camTo;
  const rebuild=()=>{if(!town||!R3.ready)return false;flags();const tw=CFG.towns[ST.town]||CFG.towns[0];$('n1').value=tw[0];$('b1').value=tw[1];syncMD();
    const v=read();town=makeTown(v.mode,v.n1,v.b1,v.n2,v.b2);if(ST.sea)town.season=ST.sea;/* test hook: a season other than the birthday's (set only by __lgSet) */town.lay=layout(town);try{apply(town)}catch(e){}
    R3.build(town);camTo();window.__lgBuilt=(window.__lgBuilt||0)+1;return true};
  window.__lgSet=o=>{Object.assign(ST,o);sync();if(o.v!=null&&location.hash!=='#v'+ST.v)history.replaceState(null,'','#v'+ST.v);if(o.cam&&Object.keys(o).length===1){camTo();return true}return rebuild()};
  window.__lgState=()=>({...ST});window.__lgTown=()=>town;
  addEventListener('hashchange',()=>{if(parseHash()){sync();rebuild()}else sync()});
  bx.addEventListener('click',e=>{const a=e.target.closest('a.vb');if(a){e.preventDefault();ST.v=+a.dataset.v;history.replaceState(null,'','#v'+ST.v);sync();rebuild();return}
    const b=e.target.closest('[data-tw],[data-cam]');if(!b)return;
    if(b.dataset.tw){ST.town=+b.dataset.tw;sync();rebuild();return}ST.cam=b.dataset.cam;sync();camTo()});
  sync();
  {const tw=CFG.towns[ST.town];$('n1').value=tw[0];$('b1').value=tw[1]}syncMD();setMode('one');update();go();
  {let n=0;const w=setInterval(()=>{if(++n>900){clearInterval(w);return}if(window.__R3&&$('mk').hidden&&!R3.busy&&town&&town.lay){clearInterval(w);setTimeout(()=>{camTo();window.__lgReady=1},600)}},100)}
  setTimeout(()=>{$('mk')&&$('mk').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))},300);}
