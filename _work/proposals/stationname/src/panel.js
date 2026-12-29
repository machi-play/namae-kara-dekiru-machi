/* [stationname] comparison panel (this page only): cards pick the variant by #v0..#v4; time, town and camera are buttons. The name decides the town; the time is set over it before the town is drawn. */
if(window.parent!==window){const f0=document.getElementById('fig');if(f0)f0.scrollIntoView=function(){}}
{const CFG=window.__SNCFG,Q=new URLSearchParams(location.search);
  const ST={v:CFG.def,town:CFG.towns[0][0],time:CFG.times[0],cam:CFG.cams[0][0]};
  const parseHash=()=>{const m=location.hash.match(/^#v(\d)$/);if(m&&CFG.cards.some(c=>c[0]===+m[1])&&ST.v!==+m[1]){ST.v=+m[1];return true}return false};
  parseHash();
  const flags=()=>{window.__SN={v:ST.v}};flags();
  const mk0=makeTown;makeTown=(...a)=>{const T=mk0(...a),fx=new Set(T.fx);T.time=ST.time;if(T.time!=='昼')fx.delete('rainbow');if(T.time==='夜'&&!T.cv.has('estar'))fx.add('nocloud');T.fx=fx;T.tWhy=`比較用の「${T.time}」`;return T};
  const css=document.createElement('style');css.textContent=`
  .snp{margin:0 0 10px;background:#f6f3ec;border:1px solid #d9d2c3;border-radius:14px;padding:8px 12px 10px;font:12.5px/1.35 "Zen Maru Gothic","Hiragino Sans","Noto Sans JP",sans-serif;color:#24231f}
  .snp h2{margin:0 0 6px;font-size:14px;font-weight:900;color:#24231f;display:flex;align-items:center;gap:8px}
  .snp h2::before{content:'';width:22px;height:12px;border-radius:2px;background:linear-gradient(#fff 0 62%,#2f7d4f 62%);border:1px solid #9a9488}
  .snp .vs{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:5px}
  .snp .row{display:flex;flex-wrap:wrap;gap:6px 16px;margin-top:8px;align-items:center}
  .snp .gr{display:flex;flex-wrap:wrap;gap:4px;align-items:center}
  .snp .gl{font-size:11px;font-weight:700;color:#6a6355;margin-right:2px}
  .snp button,.snp a.vb{font:inherit;border:1px solid #cfc7b6;background:#fffdf8;color:#24231f;border-radius:999px;padding:3px 10px;min-height:34px;cursor:pointer;text-decoration:none}
  .snp [aria-pressed=true],.snp a.vb[aria-current=true]{background:#24231f;border-color:#24231f;color:#fff}
  .snp a.vb[aria-current=true] i{opacity:.85}
  .snp button:focus-visible,.snp a:focus-visible{outline:3px solid #2f7d4f;outline-offset:2px}
  .snp .vb{display:block;width:100%;text-align:left;border-radius:10px;padding:6px 8px;min-height:0}
  .snp .vb b{font-weight:900;display:block}.snp .vb small{display:block;font-size:11px;opacity:.9;margin-top:1px}.snp .vb i{display:block;font-style:normal;font-size:10.5px;opacity:.7;margin-top:2px}
  .snp .st{font-size:11.5px;color:#6a6355}
  @media (max-width:760px){.snp .vs{grid-template-columns:repeat(2,minmax(0,1fr))}.snp .vs a:first-child{grid-column:1/-1}}`;
  document.head.appendChild(css);
  const bx=document.createElement('section');bx.id='snp';bx.className='snp';bx.setAttribute('aria-label',CFG.title);
  bx.innerHTML=`<h2>${CFG.title}</h2><nav class="vs" aria-label="案">${CFG.cards.map(([v,t,d,r])=>`<a class="vb" data-v="${v}" href="#v${v}"><b>${v} ${t}</b><small>${d}</small><i>${r}</i></a>`).join('')}</nav>`+
    `<div class="row"><div class="gr" role="group" aria-label="時間"><span class="gl">時間</span>${CFG.times.map(t=>`<button type="button" data-t="${t}">${t}</button>`).join('')}</div>`+
    `<div class="gr" role="group" aria-label="町"><span class="gl">町</span>${CFG.towns.map(([n,d])=>`<button type="button" data-n="${n}" title="${d}">${n}</button>`).join('')}</div>`+
    `<div class="gr" role="group" aria-label="カメラ"><span class="gl">カメラ</span>${CFG.cams.map(([k,t])=>`<button type="button" data-cam="${k}">${t}</button>`).join('')}</div><span class="st" id="snst" aria-live="polite"></span></div>`;
  $('fig').before(bx);
  const sync=()=>{bx.querySelectorAll('[data-v]').forEach(b=>b.setAttribute('aria-current',ST.v===+b.dataset.v));
    bx.querySelectorAll('[data-t]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.t===ST.time));
    bx.querySelectorAll('[data-n]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.n===ST.town));bx.querySelectorAll('[data-cam]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.cam===ST.cam))};
  const note=t=>{$('snst').textContent=t};
  /* cameras: 'all' is the app's own first view; the others look at a point the station registered, from a direction in the station's frame */
  const camTo=()=>{const R3=window.__R3;if(!R3||!R3.dbg)return;const {world,THREE,controls,camera}=R3.dbg();if(ST.cam==='all'){R3.fitAll();note('');return}
    const C=CFG.camDef[ST.cam],F=window.__snFoc[C.f];if(!F){R3.fitAll();note('');return}note('');world.updateMatrixWorld(true);
    /* 'app': the app's own viewing angle, as close as the app's zoom allows, centred on the station */
    if(C.app){R3.fitAll();const d=camera.position.clone().sub(controls.target).setLength(controls.minDistance*1.0005),t=world.localToWorld(F.p.clone());R3.setPose({p:t.clone().add(d),t});window.__npLock=true;return}
    const sc=world.getWorldScale(new THREE.Vector3()).x,dl=new THREE.Vector3(...C.dir).normalize().applyAxisAngle(new THREE.Vector3(0,1,0),F.face||0),
      off=dl.multiplyScalar(Math.cos(C.el)).add(new THREE.Vector3(0,Math.sin(C.el),0)).multiplyScalar(C.d),tl=F.p.clone();
    controls.autoRotate=false;controls.minDistance=Math.min(controls.minDistance,C.d*sc*.9);R3.setPose({p:world.localToWorld(tl.clone().add(off)),t:world.localToWorld(tl.clone())});window.__npLock=true};
  window.__snCam=camTo;
  const rebuild=()=>{if(!town||!R3.ready)return false;flags();window.__snTxt=[];window.__snFoc={};const v=read();town=makeTown(v.mode,v.n1,v.b1,v.n2,v.b2);town.lay=layout(town);try{apply(town)}catch(e){}
    R3.build(town);camTo();window.__snBuilt=(window.__snBuilt||0)+1;return true};
  window.__snSet=o=>{Object.assign(ST,o);if(o.town){$('n1').value=ST.town}sync();if(o.v!=null&&location.hash!=='#v'+ST.v)history.replaceState(null,'','#v'+ST.v);if(o.cam&&Object.keys(o).length===1){camTo();return true}return rebuild()};
  window.__snState=()=>({...ST});
  addEventListener('hashchange',()=>{if(parseHash()){sync();rebuild()}else sync()});
  bx.addEventListener('click',e=>{const a=e.target.closest('a.vb');if(a){e.preventDefault();ST.v=+a.dataset.v;history.replaceState(null,'','#v'+ST.v);sync();rebuild();return}
    const b=e.target.closest('[data-t],[data-n],[data-cam]');if(!b)return;
    if(b.dataset.t){ST.time=b.dataset.t;sync();rebuild();return}
    if(b.dataset.n){ST.town=b.dataset.n;$('n1').value=ST.town;sync();rebuild();return}ST.cam=b.dataset.cam;sync();camTo()});
  sync();
  $('n1').value=Q.get('n')||ST.town;$('b1').value=CFG.bday||'2000-07-01';syncMD();setMode('one');update();go();
  {let n=0;const w=setInterval(()=>{if(++n>900){clearInterval(w);return}if(window.__R3&&$('mk').hidden&&!R3.busy&&town&&town.lay){clearInterval(w);setTimeout(()=>{camTo();window.__npReady=1},600)}},100)}
  setTimeout(()=>{$('mk')&&$('mk').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))},300);}
