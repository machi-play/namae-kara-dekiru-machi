/* [library2] 図書館の前庭の比較ページ（このページだけの追加）: カードで案を #v0..#vN で切りかえ、季節・昼夜・視点はボタン。図書館はどの町でも町の名所として置く */
if(window.parent!==window){const f0=document.getElementById('fig');if(f0)f0.scrollIntoView=function(){}}
{const CFG=window.__L2CFG;
  const ST={v:0,sea:'春',time:'昼',cam:'front',town:0};
  const parseHash=()=>{const m=location.hash.match(/^#v(\d+)$/);if(m&&CFG.cards.some(c=>c.v===+m[1])&&ST.v!==+m[1]){ST.v=+m[1];return true}return false};
  parseHash();
  const flags=()=>{window.__LV=ST.v};flags();
  const mk0=makeTown;makeTown=(...a)=>{const T=mk0(...a),e=LMX.find(l=>l.k==='library'),fx=new Set(T.fx);
    T.A={...T.A,lm:e};T.lm2=null;T.time=ST.time;T.season=ST.sea;
    if(T.time!=='昼'){fx.delete('rainbow');fx.delete('birds')}if(T.time==='夜')fx.add('nocloud');fx.delete('snow');fx.delete('fireworks');T.fx=fx;T.sWhy='比較用';T.tWhy='比較用';return T};
  const css=document.createElement('style');css.textContent=`
  .l2p{margin:0 0 12px;background:#f7f3ea;border:1px solid #ddd3c0;border-radius:16px;padding:10px 12px 12px;font:13px/1.45 "Zen Maru Gothic","Hiragino Sans","Noto Sans JP",sans-serif;color:#2a2620}
  .l2p h2{margin:0 0 8px;font-size:15px;font-weight:900;color:#2a2620}
  .l2p .vs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:6px}
  .l2p a.vb{display:block;text-decoration:none;color:#2a2620;background:#fffdf8;border:1px solid #d8cdb9;border-radius:12px;padding:8px 10px}
  .l2p a.vb b{display:block;font-weight:900;font-size:13.5px}
  .l2p a.vb .d{display:block;font-size:12px;margin-top:3px}
  .l2p a.vb .r{display:block;font-size:11px;color:#6d6252;margin-top:4px}
  .l2p a.vb .x{display:block;font-size:11px;color:#8a4b2a;margin-top:3px}
  .l2p a.vb[aria-current=true]{background:#2f2a22;border-color:#2f2a22;color:#fff}
  .l2p a.vb[aria-current=true] .r{color:#e6dccb}.l2p a.vb[aria-current=true] .x{color:#ffc9a6}
  .l2p .row{display:flex;flex-wrap:wrap;gap:8px 18px;margin-top:10px;align-items:center}
  .l2p .gr{display:flex;flex-wrap:wrap;gap:4px;align-items:center}
  .l2p .gl{font-size:11px;font-weight:700;color:#6a6152;margin-right:2px}
  .l2p button{font:inherit;border:1px solid #cfc4b0;background:#fffdf8;color:#2a2620;border-radius:999px;padding:3px 12px;min-height:34px;cursor:pointer}
  .l2p button[aria-pressed=true]{background:#2f2a22;border-color:#2f2a22;color:#fff}
  .l2p button:focus-visible,.l2p a:focus-visible{outline:3px solid #c0623a;outline-offset:2px}
  @media (max-width:900px){.l2p .vs{grid-template-columns:repeat(2,minmax(0,1fr))}}
  @media (max-width:560px){.l2p .vs{grid-template-columns:1fr}}`;
  document.head.appendChild(css);
  const bx=document.createElement('section');bx.id='l2p';bx.className='l2p';bx.setAttribute('aria-label',CFG.title);
  const btn=(k,v,t)=>`<button type="button" data-${k}="${v}">${t}</button>`;
  bx.innerHTML=`<h2>${CFG.title}</h2><nav class="vs" aria-label="案">${CFG.cards.map(c=>`<a class="vb" data-v="${c.v}" href="#v${c.v}"><b>${c.v} ${c.t}</b><span class="d">${c.d}</span>${c.x?`<span class="x">減らしたもの：${c.x}</span>`:''}${c.r?`<span class="r">参考：${c.r}</span>`:''}</a>`).join('')}</nav>`+
    `<div class="row"><div class="gr" role="group" aria-label="季節"><span class="gl">季節</span>${['春','夏','秋','冬'].map(s=>btn('sea',s,s)).join('')}</div>`+
    `<div class="gr" role="group" aria-label="時間"><span class="gl">時間</span>${btn('time','昼','昼')+btn('time','夜','夜')}</div>`+
    `<div class="gr" role="group" aria-label="視点"><span class="gl">視点</span>${CFG.cams.map(([k,t])=>btn('cam',k,t)).join('')}</div>`+
    `<div class="gr" role="group" aria-label="町"><span class="gl">町</span>${CFG.towns.map(([n,b,t],i)=>btn('tw',i,t)).join('')}</div></div>`;
  $('fig').before(bx);
  const sync=()=>{bx.querySelectorAll('[data-v]').forEach(b=>b.setAttribute('aria-current',ST.v===+b.dataset.v));
    [['sea','sea'],['time','time'],['cam','cam']].forEach(([k,s])=>bx.querySelectorAll(`[data-${k}]`).forEach(b=>b.setAttribute('aria-pressed',b.dataset[k]===ST[s])));
    bx.querySelectorAll('[data-tw]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.tw===ST.town))};
  /* 視点: the library's own frame (its front is local +z); 'all' is the app's first view */
  const camTo=()=>{const R3=window.__R3;if(!R3||!R3.dbg)return;const {THREE,controls}=R3.dbg(),g=window.__libG;if(ST.cam==='all'||!g){R3.fitAll();return}
    g.updateMatrixWorld(true);const C=CFG.camDef[ST.cam],t=new THREE.Vector3(...C.t),off=new THREE.Vector3(Math.sin(C.az)*Math.cos(C.el),Math.sin(C.el),Math.cos(C.az)*Math.cos(C.el)).multiplyScalar(C.d),
      P=g.localToWorld(t.clone().add(off)),Tw=g.localToWorld(t.clone());controls.autoRotate=false;controls.minDistance=Math.min(controls.minDistance,P.distanceTo(Tw)*.9);R3.setPose({p:P,t:Tw});window.__lgLock=true};
  window.__l2Cam=camTo;
  const rebuild=()=>{if(!town||!R3.ready)return false;flags();window.__libG=null;const tw=CFG.towns[ST.town]||CFG.towns[0];$('n1').value=tw[0];$('b1').value=tw[1];syncMD();
    const v=read();town=makeTown(v.mode,v.n1,v.b1,v.n2,v.b2);town.lay=layout(town);try{apply(town)}catch(e){}
    R3.build(town);camTo();window.__l2Built=(window.__l2Built||0)+1;return true};
  window.__l2Set=o=>{Object.assign(ST,o);sync();if(o.v!=null&&location.hash!=='#v'+ST.v)history.replaceState(null,'','#v'+ST.v);if(o.cam&&Object.keys(o).length===1){camTo();return true}return rebuild()};
  window.__l2State=()=>({...ST});
  addEventListener('hashchange',()=>{if(parseHash()){sync();rebuild()}else sync()});
  bx.addEventListener('click',e=>{const a=e.target.closest('a.vb');if(a){e.preventDefault();ST.v=+a.dataset.v;history.replaceState(null,'','#v'+ST.v);sync();rebuild();return}
    const b=e.target.closest('button');if(!b)return;
    if(b.dataset.sea){ST.sea=b.dataset.sea;sync();rebuild();return}
    if(b.dataset.time){ST.time=b.dataset.time;sync();rebuild();return}
    if(b.dataset.tw!=null){ST.town=+b.dataset.tw;sync();rebuild();return}
    if(b.dataset.cam){ST.cam=b.dataset.cam;sync();camTo()}});
  sync();
  {const tw=CFG.towns[ST.town];$('n1').value=tw[0];$('b1').value=tw[1]}syncMD();setMode('one');update();go();
  {let n=0;const w=setInterval(()=>{if(++n>900){clearInterval(w);return}if(window.__R3&&$('mk').hidden&&!R3.busy&&town&&town.lay){clearInterval(w);setTimeout(()=>{camTo();window.__l2Ready=1},600)}},100)}
  setTimeout(()=>{$('mk')&&$('mk').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))},300);}
