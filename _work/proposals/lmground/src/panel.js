/* [lmground] comparison panel (this page only): cards pick the rule by #v0..#v2; landmark, town, scene and camera are buttons. The landmark is set on the town before it is laid out. */
if(window.parent!==window){const f0=document.getElementById('fig');if(f0)f0.scrollIntoView=function(){}}
{const CFG=window.__LGCFG;
  const ST={t:'lg',v:CFG.def,d:1,lm:CFG.lmDef,town:0,scene:'昼',cam:'near'};const LM0={lg:CFG.lmDef,dr:'hall'};
  const hk=()=>ST.t==='dr'?'#d'+ST.d:'#v'+ST.v;
  const parseHash=()=>{const m=location.hash.match(/^#([vd])(\d)$/);if(!m)return false;const t=m[1]==='d'?'dr':'lg',n=+m[2];if(t==='lg'&&!CFG.cards.some(c=>c[0]===n)||t==='dr'&&!CFG.cardsD.hall.some(c=>c[0]===n))return false;
    if(t===ST.t&&(t==='lg'?ST.v:ST.d)===n)return false;if(t!==ST.t){ST.t=t;if(t==='dr'&&ST.lm!=='hall'&&ST.lm!=='hospital')ST.lm='hall'}if(t==='lg')ST.v=n;else ST.d=n;return true};
  parseHash();
  const towns=()=>ST.lm==='zoo'?CFG.townsZoo:ST.lm==='light'?CFG.townsLight:CFG.towns;
  const flags=()=>{window.__LGV=ST.t==='dr'?1:ST.v;window.__HDV=ST.t==='dr'?ST.d:0};flags();
  const mk0=makeTown;makeTown=(...a)=>{const T=mk0(...a),e=[...LM,...LMX].find(l=>l.k===ST.lm),fx=new Set(T.fx);
    if(e){T.A={...T.A,lm:e};T.lm2=null}T.time=ST.scene==='夜'?'夜':'昼';T.season=ST.scene==='冬'?'冬':'夏';
    if(T.time!=='昼')fx.delete('rainbow');if(T.time==='夜'&&!T.cv.has('estar'))fx.add('nocloud');T.fx=fx;T.tWhy=`比較用の「${T.season}・${T.time}」`;return T};
  const css=document.createElement('style');css.textContent=`
  .lgp{margin:0 0 10px;background:#f6f3ec;border:1px solid #d9d2c3;border-radius:14px;padding:8px 12px 10px;font:12.5px/1.35 "Zen Maru Gothic","Hiragino Sans","Noto Sans JP",sans-serif;color:#24231f}
  .lgp [hidden]{display:none!important}
  .lgp .tp{display:flex;gap:6px;margin:0 0 8px}.lgp .tp button{font-weight:700}
  .lgp h2{margin:0 0 6px;font-size:14px;font-weight:900;color:#24231f;display:flex;align-items:center;gap:8px}
  .lgp h2::before{content:'';width:22px;height:12px;border-radius:2px;background:linear-gradient(90deg,#7fbf5a 0 40%,#d8d2c4 40% 60%,#74777d 60%);border:1px solid #9a9488}
  .lgp .vs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:5px}
  .lgp .row{display:flex;flex-wrap:wrap;gap:6px 16px;margin-top:8px;align-items:center}
  .lgp .gr{display:flex;flex-wrap:wrap;gap:4px;align-items:center}
  .lgp .gl{font-size:11px;font-weight:700;color:#6a6355;margin-right:2px}
  .lgp button,.lgp a.vb{font:inherit;border:1px solid #cfc7b6;background:#fffdf8;color:#24231f;border-radius:999px;padding:3px 10px;min-height:34px;cursor:pointer;text-decoration:none}
  .lgp button.rd{border-style:dashed}
  .lgp [aria-pressed=true],.lgp a.vb[aria-current=true]{background:#24231f;border-color:#24231f;color:#fff}
  .lgp button:focus-visible,.lgp a:focus-visible{outline:3px solid #2f7d4f;outline-offset:2px}
  .lgp .vb{display:block;width:100%;text-align:left;border-radius:10px;padding:6px 8px;min-height:0}
  .lgp .vb b{font-weight:900;display:block}.lgp .vb small{display:block;font-size:11px;opacity:.9;margin-top:1px}
  @media (max-width:760px){.lgp .vs{grid-template-columns:repeat(1,minmax(0,1fr))}}`;
  document.head.appendChild(css);
  const bx=document.createElement('section');bx.id='lgp';bx.className='lgp';bx.setAttribute('aria-label',CFG.title);
  const lmBtn=([k,n,r])=>`<button type="button" data-lm="${k}"${r?' class="rd"':''}>${n}</button>`;
  bx.innerHTML=`<div class="tp" role="group" aria-label="テーマ">${CFG.topics.map(([k,t])=>`<button type="button" data-tp="${k}">${t}</button>`).join('')}</div><h2 id="lgh"></h2><nav class="vs" aria-label="案" id="lgcards"></nav>`+
    `<div class="row" data-only="lg"><div class="gr" role="group" aria-label="草地の名所"><span class="gl">草地＋歩道</span>${CFG.lms.filter(l=>!l[2]).map(lmBtn).join('')}</div></div>`+
    `<div class="row" data-only="lg"><div class="gr" role="group" aria-label="車寄せの名所"><span class="gl">車寄せ</span>${CFG.lms.filter(l=>l[2]).map(lmBtn).join('')}</div></div>`+
    `<div class="row" data-only="dr"><div class="gr" role="group" aria-label="建物"><span class="gl">建物</span>${CFG.lms.filter(l=>l[0]==='hall'||l[0]==='hospital').map(lmBtn).join('')}</div></div>`+
    `<div class="row"><div class="gr" role="group" aria-label="町" id="lgtowns"></div>`+
    `<div class="gr" role="group" aria-label="場面"><span class="gl">場面</span>${['昼','夜','冬'].map(t=>`<button type="button" data-sc="${t}">${t}</button>`).join('')}</div>`+
    `<div class="gr" role="group" aria-label="カメラ"><span class="gl">カメラ</span>${CFG.cams.map(([k,t])=>`<button type="button" data-cam="${k}">${t}</button>`).join('')}</div></div>`;
  $('fig').before(bx);
  const drawTowns=()=>{$('lgtowns').innerHTML=`<span class="gl">町</span>`+towns().map(([n,b,d],i)=>`<button type="button" data-tw="${i}" title="${d}">${d}</button>`).join('')};
  const drawCards=()=>{const dr=ST.t==='dr',L=dr?CFG.cardsD[ST.lm]||CFG.cardsD.hall:CFG.cards,cur=dr?ST.d:ST.v;$('lgh').textContent=dr?CFG.titleD:CFG.title;
    $('lgcards').innerHTML=L.map(([v,t,d])=>`<a class="vb" data-v="${v}" href="#${dr?'d':'v'}${v}"${v===cur?' aria-current="true"':''}><b>${v} ${t}</b><small>${d}</small></a>`).join('')};
  const sync=()=>{drawTowns();drawCards();bx.querySelectorAll('[data-tp]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.tp===ST.t));bx.querySelectorAll('[data-only]').forEach(r=>r.hidden=r.dataset.only!==ST.t);
    bx.querySelectorAll('[data-lm]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.lm===ST.lm));bx.querySelectorAll('[data-tw]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.tw===ST.town));
    bx.querySelectorAll('[data-sc]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.sc===ST.scene));bx.querySelectorAll('[data-cam]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.cam===ST.cam))};
  /* cameras: 'all' is the app's own first view; 'near' looks at the landmark's front from a little to one side; 'top' looks down on its plot and the street in front */
  const camTo=()=>{const R3=window.__R3;if(!R3||!R3.dbg)return;const {world,THREE,controls,camera}=R3.dbg();const F=(window.__lgFoc||[]).find(f=>f.k===ST.lm);if(ST.cam==='all'||!F){R3.fitAll();return}
    world.updateMatrixWorld(true);const C=CFG.camDef[ST.cam],sc=world.getWorldScale(new THREE.Vector3()).x,d=C.d*(F.S/2),
      dl=new THREE.Vector3(Math.sin(C.az),0,Math.cos(C.az)).applyAxisAngle(new THREE.Vector3(0,1,0),F.face||0),off=dl.multiplyScalar(Math.cos(C.el)).add(new THREE.Vector3(0,Math.sin(C.el),0)).multiplyScalar(d),
      fz=new THREE.Vector3(Math.sin(F.face||0),0,Math.cos(F.face||0)).multiplyScalar(C.fwd*(F.S/2)),tl=new THREE.Vector3(F.x,F.y+C.dy,F.z).add(fz);
    controls.autoRotate=false;controls.minDistance=Math.min(controls.minDistance,d*sc*.9);R3.setPose({p:world.localToWorld(tl.clone().add(off)),t:world.localToWorld(tl.clone())});window.__lgLock=true};
  window.__lgCam=camTo;
  const rebuild=()=>{if(!town||!R3.ready)return false;flags();window.__lgFoc=[];const tw=towns()[ST.town]||towns()[0];$('n1').value=tw[0];$('b1').value=tw[1];syncMD();
    const v=read();town=makeTown(v.mode,v.n1,v.b1,v.n2,v.b2);town.lay=layout(town);try{apply(town)}catch(e){}
    R3.build(town);camTo();window.__lgBuilt=(window.__lgBuilt||0)+1;return true};
  window.__lgSet=o=>{Object.assign(ST,o);if(o.lm&&o.town==null)ST.town=Math.min(ST.town,towns().length-1);sync();if(o.t&&o.lm==null&&o.t==='dr'&&ST.lm!=='hall'&&ST.lm!=='hospital'){ST.lm='hall';sync()}if((o.v!=null||o.d!=null||o.t)&&location.hash!==hk())history.replaceState(null,'','#'+hk().slice(1));if(o.cam&&Object.keys(o).length===1){camTo();return true}return rebuild()};
  window.__lgState=()=>({...ST});
  addEventListener('hashchange',()=>{if(parseHash()){sync();rebuild()}else sync()});
  bx.addEventListener('click',e=>{const tp=e.target.closest('[data-tp]');if(tp){if(tp.dataset.tp===ST.t)return;LM0[ST.t]=ST.lm;ST.t=tp.dataset.tp;ST.lm=LM0[ST.t];ST.town=0;history.replaceState(null,'',hk());sync();rebuild();return}
    const a=e.target.closest('a.vb');if(a){e.preventDefault();if(ST.t==='dr')ST.d=+a.dataset.v;else ST.v=+a.dataset.v;history.replaceState(null,'',hk());sync();rebuild();return}
    const b=e.target.closest('[data-lm],[data-tw],[data-sc],[data-cam]');if(!b)return;
    if(b.dataset.lm){const z0=ST.lm==='zoo';ST.lm=b.dataset.lm;if(z0!==(ST.lm==='zoo'))ST.town=0;sync();rebuild();return}
    if(b.dataset.tw){ST.town=+b.dataset.tw;sync();rebuild();return}
    if(b.dataset.sc){ST.scene=b.dataset.sc;sync();rebuild();return}ST.cam=b.dataset.cam;sync();camTo()});
  sync();
  {const tw=towns()[ST.town];$('n1').value=tw[0];$('b1').value=tw[1]}syncMD();setMode('one');update();go();
  {let n=0;const w=setInterval(()=>{if(++n>900){clearInterval(w);return}if(window.__R3&&$('mk').hidden&&!R3.busy&&town&&town.lay){clearInterval(w);setTimeout(()=>{camTo();window.__lgReady=1},600)}},100)}
  setTimeout(()=>{$('mk')&&$('mk').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))},300);}
