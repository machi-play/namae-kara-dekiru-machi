/* [carshadow] comparison panel (this page only): cards pick the variant by #v0..#v3; town and time of day are buttons; 「車を追う」 keeps the camera close on one
   driving car (moving with it, so its shadow can be watched), 「次の車」 picks another, 「全体」 shows the whole island. */
if(window.parent!==window){const f0=document.getElementById('fig');if(f0)f0.scrollIntoView=function(){}}
{const CFG=window.__CSCFG;
  const ST={v:CFG.def,town:0,time:'昼',cam:'car',car:0,view:0};
  const parseHash=()=>{const m=location.hash.match(/^#v(\d)$/);if(m&&CFG.cards.some(c=>c[0]===+m[1])&&ST.v!==+m[1]){ST.v=+m[1];return true}return false};
  parseHash();
  const flags=()=>{window.__CSV=ST.v};flags();
  const mk0=makeTown;makeTown=(...a)=>{const T=mk0(...a),fx=new Set(T.fx);T.time=ST.time;if(T.time!=='昼')fx.delete('rainbow');T.fx=fx;T.tWhy=`比較用の「${T.time}」`;return T};
  const css=document.createElement('style');css.textContent=`
  .csp{margin:0 0 10px;background:#f6f3ec;border:1px solid #d9d2c3;border-radius:14px;padding:8px 12px 10px;font:12.5px/1.4 "Zen Maru Gothic","Hiragino Sans","Noto Sans JP",sans-serif;color:#24231f}
  .csp h2{margin:0 0 6px;font-size:14px;font-weight:900;color:#24231f}
  .csp .vs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:5px}
  .csp .row{display:flex;flex-wrap:wrap;gap:6px 16px;margin-top:8px;align-items:center}
  .csp .gr{display:flex;flex-wrap:wrap;gap:4px;align-items:center}
  .csp .gl{font-size:11px;font-weight:700;color:#6a6355;margin-right:2px}
  .csp button,.csp a.vb{font:inherit;border:1px solid #cfc7b6;background:#fffdf8;color:#24231f;border-radius:999px;padding:3px 10px;min-height:34px;cursor:pointer;text-decoration:none}
  .csp [aria-pressed=true],.csp a.vb[aria-current=true]{background:#24231f;border-color:#24231f;color:#fff}
  .csp button:focus-visible,.csp a:focus-visible{outline:3px solid #2f7d4f;outline-offset:2px}
  .csp a.vb{display:block;width:100%;text-align:left;border-radius:10px;padding:6px 8px;min-height:0}
  .csp .vb b{font-weight:900;display:block}.csp .vb small{display:block;font-size:11px;opacity:.92;margin-top:2px}.csp .vb i{display:block;font-style:normal;font-size:10.5px;opacity:.75;margin-top:3px}
  .csp.fs{margin:10px 0;display:grid;gap:6px}.csp.fs figure{margin:0}.csp.fs figcaption{font-size:11px;font-weight:700;color:#6a6355;margin-bottom:2px}.csp.fs .sc{overflow-x:auto}.csp.fs img{display:block;height:auto;width:100%;min-width:720px;border-radius:8px}
  @media (max-width:900px){.csp .vs{grid-template-columns:repeat(2,minmax(0,1fr))}}
  @media (max-width:520px){.csp .vs{grid-template-columns:repeat(1,minmax(0,1fr))}}`;
  document.head.appendChild(css);
  const bx=document.createElement('section');bx.id='csp';bx.className='csp';bx.setAttribute('aria-label',CFG.title);
  bx.innerHTML=`<h2>${CFG.title}</h2><nav class="vs" aria-label="案">${CFG.cards.map(([v,t,d,r])=>`<a class="vb" data-v="${v}" href="#v${v}"><b>${v} ${t}</b><small>${d}</small>${r?`<i>参考：${r}</i>`:''}</a>`).join('')}</nav>`+
    `<div class="row"><div class="gr" role="group" aria-label="町"><span class="gl">町</span>${CFG.towns.map(([n,b,d],i)=>`<button type="button" data-tw="${i}">${d}</button>`).join('')}</div>`+
    `<div class="gr" role="group" aria-label="時間"><span class="gl">時間</span>${['昼','朝','夕方'].map(t=>`<button type="button" data-tm="${t}">${t}</button>`).join('')}</div>`+
    `<div class="gr" role="group" aria-label="カメラ"><span class="gl">カメラ</span><button type="button" data-cam="car">車を追う</button><button type="button" data-cam="all">全体</button><button type="button" data-nx="1">次の車</button><button type="button" data-vw="1">向きを変える</button></div></div>`;
  const fs=document.createElement('section');fs.className='csp fs';fs.setAttribute('aria-label','コマ送り');
  $('fig').before(bx);$('fig').after(fs);
  const strips=()=>{fs.innerHTML=(CFG.strips[ST.v]||[]).map(([f,c])=>`<figure><figcaption>${c}</figcaption><div class="sc"><img src="strips/${f}.jpg" alt="${CFG.cards.find(x=>x[0]===ST.v)[1]}：${c}" loading="lazy"></div></figure>`).join('')};
  const sync=()=>{bx.querySelectorAll('[data-v]').forEach(b=>b.setAttribute('aria-current',ST.v===+b.dataset.v));bx.querySelectorAll('[data-tw]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.tw===ST.town));
    bx.querySelectorAll('[data-tm]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.tm===ST.time));bx.querySelectorAll('[data-cam]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.cam===ST.cam));strips()};
  /* the chase camera: run inside the app's frame, right after the cars have moved, so the car stands still in the picture and only the road slides under it.
     The offset is fixed in the world (it does not swing round when the car turns); 「向きを変える」 turns it by 90 degrees */
  const cars=()=>(window.__csCars||[]).filter(c=>c.car.visible&&c.p&&c.p.vis);
  window.__csFollow=()=>{if(ST.cam!=='car')return;const R3=window.__R3;if(!R3||!R3.dbg)return;const L=cars();if(!L.length)return;const cs=L[ST.car%L.length],{world,THREE,camera,controls}=R3.dbg();
    const P=world.localToWorld(cs.car.position.clone()),a=Math.PI*.25+ST.view*Math.PI/2,el=.9,d=1.25*world.getWorldScale(new THREE.Vector3()).x;
    controls.target.set(P.x,P.y+.03,P.z);camera.position.set(P.x+d*Math.cos(el)*Math.sin(a),P.y+d*Math.sin(el),P.z+d*Math.cos(el)*Math.cos(a));camera.lookAt(controls.target);window.__lgLock=true};
  const camTo=()=>{const R3=window.__R3;if(!R3||!R3.dbg)return;const {controls}=R3.dbg();controls.autoRotate=false;controls.minDistance=Math.min(controls.minDistance,.3);if(ST.cam==='all')R3.fitAll()};
  const rebuild=()=>{if(!town||!R3.ready)return false;flags();const tw=CFG.towns[ST.town]||CFG.towns[0];$('n1').value=tw[0];$('b1').value=tw[1];syncMD();
    const v=read();town=makeTown(v.mode,v.n1,v.b1,v.n2,v.b2);town.lay=layout(town);try{apply(town)}catch(e){}
    R3.build(town);camTo();window.__lgBuilt=(window.__lgBuilt||0)+1;return true};
  window.__lgSet=o=>{Object.assign(ST,o);sync();if(o.v!=null&&location.hash!=='#v'+ST.v)history.replaceState(null,'','#v'+ST.v);if((o.cam||o.car!=null||o.view!=null)&&o.v==null&&o.town==null&&!o.time){camTo();return true}return rebuild()};
  window.__lgState=()=>({...ST});
  addEventListener('hashchange',()=>{if(parseHash()){sync();rebuild()}else sync()});
  bx.addEventListener('click',e=>{const a=e.target.closest('a.vb');if(a){e.preventDefault();ST.v=+a.dataset.v;history.replaceState(null,'','#v'+ST.v);sync();rebuild();return}
    const b=e.target.closest('[data-tw],[data-tm],[data-cam],[data-nx],[data-vw]');if(!b)return;
    if(b.dataset.nx){ST.car++;ST.cam='car';sync();camTo();return}
    if(b.dataset.vw){ST.view=(ST.view+1)%4;ST.cam='car';sync();camTo();return}
    if(b.dataset.tw){ST.town=+b.dataset.tw;sync();rebuild();return}
    if(b.dataset.tm){ST.time=b.dataset.tm;sync();rebuild();return}ST.cam=b.dataset.cam;sync();camTo()});
  sync();
  {const tw=CFG.towns[ST.town];$('n1').value=tw[0];$('b1').value=tw[1]}syncMD();setMode('one');update();go();
  {let n=0;const w=setInterval(()=>{if(++n>900){clearInterval(w);return}if(window.__R3&&$('mk').hidden&&!R3.busy&&town&&town.lay){clearInterval(w);setTimeout(()=>{camTo();window.__lgReady=1},600)}},100)}
  setTimeout(()=>{$('mk')&&$('mk').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))},300);}
