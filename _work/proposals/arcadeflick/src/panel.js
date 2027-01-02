/* [arcadeflick] comparison panel (this page only): the flicker on the arcade's red gate banner, #v0 (the app unchanged) / #v1 (fixed).
   The arcade is set as the town's landmark before the town is laid out; town, scene and camera are buttons. */
if(window.parent!==window){const f0=document.getElementById('fig');if(f0)f0.scrollIntoView=function(){}}
{const CFG=window.__AGCFG;
  const ST={v:CFG.vDef,town:0,scene:'昼',cam:CFG.cams[0][0]};
  const parseHash=()=>{const mv=location.hash.match(/v(\d)/);let ch=false;
    if(mv&&CFG.wins.some(c=>c[0]===+mv[1])&&ST.v!==+mv[1]){ST.v=+mv[1];ch=true}return ch};
  parseHash();const hk=()=>'#v'+ST.v;
  const flags=()=>{window.__AFL=ST.v};flags();
  const mk0=makeTown;makeTown=(...a)=>{const T=mk0(...a),e=[...LM,...LMX].find(l=>l.k==='arcade'),fx=new Set(T.fx);
    if(e){T.A={...T.A,lm:e};T.lm2=null}T.time=ST.scene==='夜'?'夜':'昼';T.season=ST.scene==='冬'?'冬':'夏';
    if(T.time!=='昼')fx.delete('rainbow');if(T.time==='夜'&&!T.cv.has('estar'))fx.add('nocloud');T.fx=fx;T.tWhy=`比較用の「${T.season}・${T.time}」`;return T};
  const css=document.createElement('style');css.textContent=`
  #opw,.mks{display:none!important}
  .agp{margin:0 0 10px;background:#f6f3ec;border:1px solid #d9d2c3;border-radius:14px;padding:8px 12px 10px;font:12.5px/1.35 "Zen Maru Gothic","Hiragino Sans","Noto Sans JP",sans-serif;color:#24231f}
  .agp h2{margin:8px 0 5px;font-size:13.5px;font-weight:900;color:#24231f;display:flex;align-items:center;gap:8px}.agp h2:first-child{margin-top:0}
  .agp h2::before{content:'';width:20px;height:11px;border-radius:2px;background:repeating-linear-gradient(90deg,#d8434f 0 4px,#fbf8f0 4px 8px);border:1px solid #9a9488}
  .agp .vs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:5px}
  .agp .row{display:flex;flex-wrap:wrap;gap:6px 16px;margin-top:9px;align-items:center}
  .agp .gr{display:flex;flex-wrap:wrap;gap:4px;align-items:center}
  .agp .gl{font-size:11px;font-weight:700;color:#6a6355;margin-right:2px}
  .agp button,.agp a.vb{font:inherit;border:1px solid #cfc7b6;background:#fffdf8;color:#24231f;border-radius:999px;padding:3px 10px;min-height:34px;cursor:pointer;text-decoration:none}
  .agp [aria-pressed=true],.agp a.vb[aria-current=true]{background:#24231f;border-color:#24231f;color:#fff}
  .agp button:focus-visible,.agp a:focus-visible{outline:3px solid #2f7d4f;outline-offset:2px}
  .agp .vb{display:block;width:100%;text-align:left;border-radius:10px;padding:6px 8px;min-height:0}
  .agp .vb b{font-weight:900;display:block}.agp .vb small{display:block;font-size:11px;opacity:.9;margin-top:1px}
  @media (max-width:560px){.agp .vs{grid-template-columns:minmax(0,1fr)}}`;
  document.head.appendChild(css);
  const bx=document.createElement('section');bx.id='agp';bx.className='agp';bx.setAttribute('aria-label',CFG.title);
  const card=(k,[v,t,d])=>`<a class="vb" data-${k}="${v}" href="#"><b>${v} ${t}</b><small>${d}</small></a>`;
  bx.innerHTML=`<h2>門の赤い看板</h2><nav class="vs" aria-label="門の赤い看板">${CFG.wins.map(c=>card('v',c)).join('')}</nav>`+
    `<div class="row"><div class="gr" role="group" aria-label="町"><span class="gl">町</span>${CFG.towns.map(([n,b,d],i)=>`<button type="button" data-tw="${i}">${d}</button>`).join('')}</div>`+
    `<div class="gr" role="group" aria-label="場面"><span class="gl">場面</span>${['昼','夜','冬'].map(t=>`<button type="button" data-sc="${t}">${t}</button>`).join('')}</div></div>`+
    `<div class="row"><div class="gr" role="group" aria-label="カメラ"><span class="gl">カメラ</span>${CFG.cams.map(([k,t])=>`<button type="button" data-cam="${k}">${t}</button>`).join('')}</div></div>`;
  $('fig').before(bx);
  const sync=()=>{bx.querySelectorAll('[data-v]').forEach(b=>b.setAttribute('aria-current',ST.v===+b.dataset.v));
    bx.querySelectorAll('[data-tw]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.tw===ST.town));bx.querySelectorAll('[data-sc]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.sc===ST.scene));bx.querySelectorAll('[data-cam]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.cam===ST.cam))};
  /* cameras in the arcade's own frame (x across the lane, +z toward the street); the corner shops' side depends on the town */
  /* the opening's demo town may still hold the 3D view: put it back in the figure (as the app's own go() does) */
  const stg=()=>{const it=$('intro');if($('stage').parentNode!==$('fig')||!stg.d){stg.d=1;if($('stage').parentNode!==$('fig'))$('fig').insertBefore($('stage'),$('load'));R3.reobserve&&R3.reobserve();R3.still=false;R3.spin&&R3.spin(false)}if(it&&!it.hidden)it.hidden=true;{const ow=$('opw');if(ow&&ow.isConnected)ow.remove()}/* the opening is skipped on this page: while it is in the page the app does not draw the town */$('fig').classList.remove('pre')};
  const camTo=()=>{const R3=window.__R3;if(!R3||!R3.dbg)return;stg();const {world,THREE,controls}=R3.dbg();const F=(window.__agFoc||[]).slice(-1)[0];if(!F){R3.fitAll();return}
    const sd=((town&&town.seed)||0)%6===1?-1:1,C=CFG.camDef[ST.cam],m=a=>a.map((v,i)=>i===0&&C.side?v*(C.side==='yama'?-sd:sd):v),p=m(C.p),t=m(C.t);world.updateMatrixWorld(true);
    /* from where the arcade stands once built (not where it is in the middle of the build's drop-in) */const L=a=>{const f=F.face,x=a[0]*Math.cos(f)+a[2]*Math.sin(f),z=-a[0]*Math.sin(f)+a[2]*Math.cos(f);return world.localToWorld(new THREE.Vector3(F.x+x,F.y+a[1],F.z+z))};
    const sc=world.getWorldScale(new THREE.Vector3()).x;controls.autoRotate=false;controls.minDistance=Math.min(controls.minDistance,.2*sc);R3.setPose({p:L(p),t:L(t)});window.__agLock=true};
  window.__agCam=camTo;window.__agT=()=>town;window.__afST=ST;
  const rebuild=()=>{if(!town||!R3.ready)return false;flags();window.__agFoc=[];const tw=CFG.towns[ST.town]||CFG.towns[0];$('n1').value=tw[0];$('b1').value=tw[1];syncMD();
    const v=read();town=makeTown(v.mode,v.n1,v.b1,v.n2,v.b2);town.lay=layout(town);try{apply(town)}catch(e){}
    R3.build(town);setTimeout(camTo,50);window.__agBuilt=(window.__agBuilt||0)+1;return true};
  window.__agSet=o=>{Object.assign(ST,o);sync();if(location.hash!==hk())history.replaceState(null,'',hk());if(o.cam&&Object.keys(o).length===1){camTo();return true}return rebuild()};
  addEventListener('hashchange',()=>{if(parseHash()){sync();rebuild()}else sync()});
  bx.addEventListener('click',e=>{const a=e.target.closest('a.vb');if(a){e.preventDefault();ST.v=+a.dataset.v;history.replaceState(null,'',hk());sync();rebuild();return}
    const b=e.target.closest('[data-tw],[data-sc],[data-cam]');if(!b)return;
    if(b.dataset.tw){ST.town=+b.dataset.tw;sync();rebuild();return}if(b.dataset.sc){ST.scene=b.dataset.sc;sync();rebuild();return}ST.cam=b.dataset.cam;sync();camTo()});
  sync();
  /* the opening is skipped on this page, the same way a tap skips it (that also lets the page under it be used) */setTimeout(()=>{const op=$('op');if(op&&op.isConnected)op.click()},0);
  {const tw=CFG.towns[ST.town];$('n1').value=tw[0];$('b1').value=tw[1]}syncMD();setMode('one');update();go();
  {let n=0;const w=setInterval(()=>{if(++n>900){clearInterval(w);return}if(window.__R3&&$('mk').hidden&&!R3.busy&&town&&town.lay){clearInterval(w);setTimeout(()=>{camTo();window.__agReady=1},600)}},100)}
  setTimeout(()=>{$('mk')&&$('mk').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))},300);}
