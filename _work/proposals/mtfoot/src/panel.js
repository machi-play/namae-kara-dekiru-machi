/* [mtfoot] comparison panel (this page only): cards pick the variant by #v0.. (the page reloads, since the ground is built with the town); town, season and camera are buttons */
if(window.parent!==window){const f0=document.getElementById('fig');if(f0)f0.scrollIntoView=function(){}}
{const CFG=window.__MFCFG;
  const ST={v:window.__DEV|0,town:0,win:false,cam:'shot'};
  const css=document.createElement('style');css.textContent=`
  .mfp{margin:0 0 10px;background:#f6f3ec;border:1px solid #d9d2c3;border-radius:14px;padding:8px 12px 10px;font:12.5px/1.4 "Zen Maru Gothic","Hiragino Sans","Noto Sans JP",sans-serif;color:#24231f}
  .mfp h2{margin:0 0 6px;font-size:14px;font-weight:900}
  .mfp .vs{display:grid;grid-template-columns:repeat(${CFG.cards.length},minmax(0,1fr));gap:5px}
  .mfp .row{display:flex;flex-wrap:wrap;gap:6px 16px;margin-top:8px;align-items:center}
  .mfp .gr{display:flex;flex-wrap:wrap;gap:4px;align-items:center}
  .mfp .gl{font-size:11px;font-weight:700;color:#6a6355;margin-right:2px}
  .mfp button,.mfp a.vb{font:inherit;border:1px solid #cfc7b6;background:#fffdf8;color:#24231f;border-radius:999px;padding:3px 10px;min-height:34px;cursor:pointer;text-decoration:none}
  .mfp [aria-pressed=true],.mfp a.vb[aria-current=true]{background:#24231f;border-color:#24231f;color:#fff}
  .mfp button:focus-visible,.mfp a:focus-visible{outline:3px solid #2f7d4f;outline-offset:2px}
  .mfp a.vb{display:block;width:100%;text-align:left;border-radius:10px;padding:6px 8px;min-height:0}
  .mfp .vb b{font-weight:900;display:block}.mfp .vb small{display:block;font-size:11px;opacity:.92;margin-top:2px}.mfp .vb i{display:block;font-style:normal;font-size:10.5px;opacity:.75;margin-top:3px}
  @media (max-width:900px){.mfp .vs{grid-template-columns:repeat(2,minmax(0,1fr))}}
  @media (max-width:520px){.mfp .vb small,.mfp .vb i{display:none}}`;
  document.head.appendChild(css);
  const bx=document.createElement('section');bx.className='mfp';bx.setAttribute('aria-label',CFG.title);
  bx.innerHTML=`<h2>${CFG.title}</h2><nav class="vs" aria-label="案">${CFG.cards.map(([v,t,d,r])=>`<a class="vb" data-v="${v}" href="#v${v}"><b>${v} ${t}</b><small>${d}</small>${r?`<i>参考：${r}</i>`:''}</a>`).join('')}</nav>`+
    `<div class="row"><div class="gr" role="group" aria-label="町"><span class="gl">町</span>${CFG.towns.map((t,i)=>`<button type="button" data-tw="${i}">${t.label}</button>`).join('')}</div>`+
    `<div class="gr" role="group" aria-label="季節"><span class="gl">季節</span><button type="button" data-win="0">そのまま</button><button type="button" data-win="1">冬</button></div>`+
    `<div class="gr" role="group" aria-label="カメラ"><span class="gl">カメラ</span>${CFG.cams.map(([k,t])=>`<button type="button" data-cam="${k}">${t}</button>`).join('')}</div></div>`;
  $('fig').before(bx);
  const sync=()=>{bx.querySelectorAll('[data-v]').forEach(b=>b.setAttribute('aria-current',ST.v===+b.dataset.v));bx.querySelectorAll('[data-tw]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.tw===ST.town));
    bx.querySelectorAll('[data-win]').forEach(b=>b.setAttribute('aria-pressed',(b.dataset.win==='1')===ST.win));bx.querySelectorAll('[data-cam]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.cam===ST.cam))};
  /* the views are given in the town's own frame: t the cell looked at, az the bearing of the eye, el its height angle, d its distance */
  const camTo=()=>{const C=window.__MFC&&__MFC();if(!C)return;if(ST.cam==='all'){C.home();return}const tw=CFG.towns[ST.town],V=tw.view,{THREE,world}=C,N=town.lay.N;
    world.updateMatrixWorld(true);const tl=new THREE.Vector3(V.t[0]-N/2,V.ty,V.t[1]-N/2),az=V.az*Math.PI/180,el=V.el*Math.PI/180,
      e=new THREE.Vector3(tl.x+V.d*Math.cos(el)*Math.sin(az),tl.y+V.d*Math.sin(el),tl.z+V.d*Math.cos(el)*Math.cos(az));
    window.__mfView={e:world.localToWorld(e),t:world.localToWorld(tl.clone()),fov:V.fov||40}};
  const rebuild=()=>{if(!R3.ready)return false;const tw=CFG.towns[ST.town]||CFG.towns[0],o=tw.o||{};$('n1').value=tw.n;$('b1').value=tw.b;syncMD();
    town=makeTown('one',tw.n,tw.b);if(o.lm){const e=[...LM,...LMX].find(l=>l.k===o.lm);town.A={...town.A,lm:e}}if(o.ter)town.ter=o.ter;if(o.season)town.season=o.season;if(ST.win)town.season='冬';
    town.lay=layout(town);try{apply(town)}catch(e){}R3.build(town);sync();camTo();return true};
  window.__mfSet=o=>{Object.assign(ST,o);sync();if(!('town' in o)&&!('win' in o)){camTo();return true}return rebuild()};
  window.__mfState=()=>({...ST});
  addEventListener('hashchange',()=>{const m=location.hash.match(/^#v(\d)$/);if(m&&+m[1]!==ST.v)location.reload()});
  /* the first touch, wheel or key on the picture hands the view back to the app */
  const back=()=>{if(window.__mfView){window.__mfView=null;__MFC().home();ST.cam='all';sync()}};
  ['pointerdown','wheel','keydown'].forEach(ev=>$('fig').addEventListener(ev,back,{capture:true,passive:true}));
  bx.addEventListener('click',e=>{const a=e.target.closest('a.vb');if(a){e.preventDefault();if(+a.dataset.v!==ST.v)location.hash='v'+a.dataset.v;return}
    const b=e.target.closest('[data-tw],[data-cam],[data-win]');if(!b)return;
    if(b.dataset.tw){ST.town=+b.dataset.tw;rebuild();return}if(b.dataset.win){ST.win=b.dataset.win==='1';rebuild();return}ST.cam=b.dataset.cam;sync();camTo()});
  sync();{const tw=CFG.towns[0];$('n1').value=tw.n;$('b1').value=tw.b}syncMD();setMode('one');update();go();
  {let n=0,done=false;const w=setInterval(()=>{if(++n>900){clearInterval(w);return}if(!done&&window.__MFC&&$('mk').hidden&&!R3.busy&&town&&town.lay){done=true;rebuild()}
    else if(done&&!R3.busy&&!__MFC().rv()){clearInterval(w);camTo();setTimeout(()=>{window.__mfReady=1},800)}},100)}
  setTimeout(()=>{$('mk')&&$('mk').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))},300);}
