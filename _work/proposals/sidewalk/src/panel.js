/* [sidewalk] comparison panel (this page only): one card per rule (#v0..#v5); town, scene and camera are buttons */
if(window.parent!==window){const f0=document.getElementById('fig');if(f0)f0.scrollIntoView=function(){}}
{const CFG=window.__SWCFG;
  const ST={v:CFG.def,town:0,scene:'昼',cam:'near'};
  const parseHash=()=>{const m=location.hash.match(/^#v(\d)$/);if(m&&CFG.cards.some(c=>c[0]===+m[1])&&ST.v!==+m[1]){ST.v=+m[1];return true}return false};
  parseHash();
  const flags=()=>{window.__SWV=ST.v};flags();
  const mk0=makeTown;makeTown=(...a)=>{const T=mk0(...a),fx=new Set(T.fx);T.time=ST.scene==='夜'?'夜':'昼';T.season=ST.scene==='冬'?'冬':'夏';fx.delete('snow');
    if(T.time!=='昼')fx.delete('rainbow');if(T.time==='夜'&&!T.cv.has('estar'))fx.add('nocloud');T.fx=fx;T.tWhy=`比較用の「${T.season}・${T.time}」`;return T};
  const css=document.createElement('style');css.textContent=`
  .swp{margin:0 0 10px;background:#f6f3ec;border:1px solid #d9d2c3;border-radius:14px;padding:8px 12px 10px;font:12.5px/1.35 "Zen Maru Gothic","Hiragino Sans","Noto Sans JP",sans-serif;color:#24231f}
  .swp h2{margin:0 0 6px;font-size:14px;font-weight:900;color:#24231f;display:flex;align-items:center;gap:8px}
  .swp h2::before{content:'';width:22px;height:12px;border-radius:2px;background:linear-gradient(180deg,#dcdcd8 0 30%,#fbfaf5 30% 40%,#74777d 40%);border:1px solid #9a9488}
  .swp .vs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:5px}
  .swp .row{display:flex;flex-wrap:wrap;gap:6px 16px;margin-top:8px;align-items:center}
  .swp .gr{display:flex;flex-wrap:wrap;gap:4px;align-items:center}
  .swp .gl{font-size:11px;font-weight:700;color:#6a6355;margin-right:2px}
  .swp button,.swp a.vb{font:inherit;border:1px solid #cfc7b6;background:#fffdf8;color:#24231f;border-radius:999px;padding:3px 10px;min-height:34px;cursor:pointer;text-decoration:none}
  .swp [aria-pressed=true],.swp a.vb[aria-current=true]{background:#24231f;border-color:#24231f;color:#fff}
  .swp button:focus-visible,.swp a:focus-visible{outline:3px solid #2f7d4f;outline-offset:2px}
  .swp a.vb{display:block;width:100%;text-align:left;border-radius:10px;padding:7px 10px;min-height:0}
  .swp .vb b{font-weight:900;display:block}.swp .vb small{display:block;font-size:11px;opacity:.92;margin-top:1px}.swp .vb i{display:block;font-style:normal;font-size:10.5px;opacity:.75;margin-top:2px}
  @media (max-width:760px){.swp .vs{grid-template-columns:repeat(1,minmax(0,1fr))}}`;
  document.head.appendChild(css);
  const bx=document.createElement('section');bx.id='swp';bx.className='swp';bx.setAttribute('aria-label',CFG.title);
  bx.innerHTML=`<h2>${CFG.title}</h2><nav class="vs" aria-label="歩道の付け方">${CFG.cards.map(([v,t,d,r])=>`<a class="vb" data-v="${v}" href="#v${v}"><b>${v} ${t}</b><small>${d}</small><i>参考：${r}</i></a>`).join('')}</nav>`+
    `<div class="row"><div class="gr" role="group" aria-label="町"><span class="gl">町</span>${CFG.towns.map((t,i)=>`<button type="button" data-tw="${i}">${t.label}</button>`).join('')}</div>`+
    `<div class="gr" role="group" aria-label="場面"><span class="gl">場面</span>${['昼','夜','冬'].map(t=>`<button type="button" data-sc="${t}">${t}</button>`).join('')}</div>`+
    `<div class="gr" role="group" aria-label="カメラ"><span class="gl">カメラ</span>${CFG.cams.map(([k,t])=>`<button type="button" data-cam="${k}">${t}</button>`).join('')}</div></div>`;
  $('fig').before(bx);
  const sync=()=>{bx.querySelectorAll('[data-v]').forEach(b=>b.setAttribute('aria-current',ST.v===+b.dataset.v));bx.querySelectorAll('[data-tw]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.tw===ST.town));
    bx.querySelectorAll('[data-sc]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.sc===ST.scene));bx.querySelectorAll('[data-cam]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.cam===ST.cam))};
  /* cameras: 'all' is the app's own first view; 'near' looks at the town's chosen street corner; 'top' looks straight down on it */
  const camTo=()=>{const R3=window.__R3;if(!R3||!R3.dbg)return;const {world,THREE,controls}=R3.dbg();const tw=CFG.towns[ST.town];if(ST.cam==='all'||!town||!town.lay){R3.fitAll();return}
    world.updateMatrixWorld(true);const N=town.lay.N,c=town.lay.C[tw.pick[0]][tw.pick[1]],C=CFG.camDef[ST.cam],sc=world.getWorldScale(new THREE.Vector3()).x,
      tl=new THREE.Vector3(c.i-N/2+.5+(tw.dx||0),c.e*.3+.05,c.j-N/2+.5+(tw.dz||0)),az=(ST.cam==='near'?tw.az:0)+C.az,el=(ST.cam==='near'&&tw.el)||C.el,d=(ST.cam==='near'&&tw.d)||C.d,
      off=new THREE.Vector3(Math.sin(az)*Math.cos(el),Math.sin(el),Math.cos(az)*Math.cos(el)).multiplyScalar(d);
    controls.autoRotate=false;controls.minDistance=Math.min(controls.minDistance,d*sc*.9);R3.setPose({p:world.localToWorld(tl.clone().add(off)),t:world.localToWorld(tl.clone())});window.__swLock=true};
  window.__swCam=camTo;
  const rebuild=()=>{if(!town||!R3.ready)return false;flags();const tw=CFG.towns[ST.town];$('n1').value=tw.n;$('b1').value=tw.b;syncMD();
    const v=read();town=makeTown(v.mode,v.n1,v.b1,v.n2,v.b2);town.lay=layout(town);try{apply(town)}catch(e){}
    R3.build(town);camTo();window.__swBuilt=(window.__swBuilt||0)+1;return true};
  window.__swSet=o=>{Object.assign(ST,o);sync();if(o.v!=null&&location.hash!=='#v'+ST.v)history.replaceState(null,'','#v'+ST.v);if(o.cam&&Object.keys(o).length===1){camTo();return true}return rebuild()};
  window.__swState=()=>({...ST});
  addEventListener('hashchange',()=>{if(parseHash()){sync();rebuild()}else sync()});
  bx.addEventListener('click',e=>{const a=e.target.closest('a.vb');if(a){e.preventDefault();ST.v=+a.dataset.v;history.replaceState(null,'','#v'+ST.v);sync();rebuild();return}
    const b=e.target.closest('[data-tw],[data-sc],[data-cam]');if(!b)return;
    if(b.dataset.tw){ST.town=+b.dataset.tw;sync();rebuild();return}
    if(b.dataset.sc){ST.scene=b.dataset.sc;sync();rebuild();return}ST.cam=b.dataset.cam;sync();camTo()});
  sync();
  {const tw=CFG.towns[ST.town];$('n1').value=tw.n;$('b1').value=tw.b}syncMD();setMode('one');update();go();
  {let n=0;const w=setInterval(()=>{if(++n>900){clearInterval(w);return}if(window.__R3&&$('mk').hidden&&!R3.busy&&town&&town.lay){clearInterval(w);setTimeout(()=>{camTo();window.__swReady=1},600)}},100)}
  setTimeout(()=>{$('mk')&&$('mk').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))},300);}
