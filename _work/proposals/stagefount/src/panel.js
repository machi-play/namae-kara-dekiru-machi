/* [stagefount] comparison panel (this page only): two rows of cards pick the stage spotlights and the fountain glow (#s0f0 .. #s3f2); scene and camera are buttons. The town is given both the open-air stage and the fountain square before it is laid out. */
if(window.parent!==window){const f0=document.getElementById('fig');if(f0)f0.scrollIntoView=function(){}}
{const CFG=window.__SFCFG;
  const ST={s:CFG.def[0],f:CFG.def[1],town:0,scene:'夜',cam:'stage'};
  const parseHash=()=>{const m=location.hash.match(/^#s(\d)f(\d)$/);if(!m)return false;const s=+m[1],f=+m[2];
    if(!CFG.stage.some(c=>c[0]===s)||!CFG.fount.some(c=>c[0]===f)||(ST.s===s&&ST.f===f))return false;ST.s=s;ST.f=f;return true};
  parseHash();
  const flags=()=>{window.__SSV=ST.s;window.__FGV=ST.f};flags();
  const mk0=makeTown;makeTown=(...a)=>{const T=mk0(...a),all=[...LM,...LMX],st=all.find(l=>l.k==='stage'),fo=all.find(l=>l.k==='fountain'),fx=new Set(T.fx);
    if(st&&fo){T.A={...T.A,lm:st};T.lm2=fo}T.time=ST.scene;T.season='夏';
    fx.delete('rainbow');if(T.time==='夜'&&!T.cv.has('estar'))fx.add('nocloud');T.fx=fx;T.tWhy=`比較用の「${T.season}・${T.time}」`;return T};
  const css=document.createElement('style');css.textContent=`
  .sfp{margin:0 0 10px;background:#f6f3ec;border:1px solid #d9d2c3;border-radius:14px;padding:8px 12px 10px;font:12.5px/1.4 "Zen Maru Gothic","Hiragino Sans","Noto Sans JP",sans-serif;color:#24231f}
  .sfp h2{margin:0 0 6px;font-size:14px;font-weight:900;color:#24231f;display:flex;align-items:center;gap:8px}
  .sfp h2::before{content:'';width:22px;height:12px;border-radius:2px;background:linear-gradient(90deg,#f2b230 0 55%,#9a4b35 55% 75%,#f4f4f4 75%);border:1px solid #9a9488}
  .sfp h3{margin:8px 0 4px;font-size:12.5px;font-weight:900;color:#4a4438}
  .sfp .vs{display:grid;gap:5px}.sfp .vs.n4{grid-template-columns:repeat(4,minmax(0,1fr))}.sfp .vs.n3{grid-template-columns:repeat(3,minmax(0,1fr))}
  .sfp .row{display:flex;flex-wrap:wrap;gap:6px 16px;margin-top:8px;align-items:center}
  .sfp .gr{display:flex;flex-wrap:wrap;gap:4px;align-items:center}
  .sfp .gl{font-size:11px;font-weight:700;color:#6a6355;margin-right:2px}
  .sfp button,.sfp a.vb{font:inherit;border:1px solid #cfc7b6;background:#fffdf8;color:#24231f;border-radius:999px;padding:3px 10px;min-height:34px;cursor:pointer;text-decoration:none}
  .sfp [aria-pressed=true],.sfp a.vb[aria-current=true]{background:#24231f;border-color:#24231f;color:#fff}
  .sfp button:focus-visible,.sfp a:focus-visible{outline:3px solid #2f7d4f;outline-offset:2px}
  .sfp a.vb{display:block;width:100%;text-align:left;border-radius:10px;padding:6px 8px;min-height:0}
  .sfp .vb b{font-weight:900;display:block}.sfp .vb small{display:block;font-size:11px;opacity:.92;margin-top:2px}.sfp .vb i{display:block;font-style:normal;font-size:10.5px;opacity:.75;margin-top:3px}
  @media (max-width:900px){.sfp .vs.n4,.sfp .vs.n3{grid-template-columns:repeat(2,minmax(0,1fr))}}
  @media (max-width:520px){.sfp .vs.n4,.sfp .vs.n3{grid-template-columns:repeat(1,minmax(0,1fr))}}`;
  document.head.appendChild(css);
  const cards=(L,key)=>`<nav class="vs n${L.length}" aria-label="${key==='s'?'ステージ':'噴水'}の案">${L.map(([v,t,d,r])=>`<a class="vb" data-${key}="${v}" href="#"><b>${v} ${t}</b><small>${d}</small>${r?`<i>参考：${r}</i>`:''}</a>`).join('')}</nav>`;
  const bx=document.createElement('section');bx.id='sfp';bx.className='sfp';bx.setAttribute('aria-label',CFG.title);
  bx.innerHTML=`<h2>${CFG.title}</h2><h3>野外ステージのスポットライト</h3>${cards(CFG.stage,'s')}<h3>噴水のきらめき</h3>${cards(CFG.fount,'f')}`+
    `<div class="row"><div class="gr" role="group" aria-label="町"><span class="gl">町</span>${CFG.towns.map(([n,b,d],i)=>`<button type="button" data-tw="${i}">${d}</button>`).join('')}</div>`+
    `<div class="gr" role="group" aria-label="時間"><span class="gl">時間</span>${['夕方','夜'].map(t=>`<button type="button" data-sc="${t}">${t}</button>`).join('')}</div>`+
    `<div class="gr" role="group" aria-label="カメラ"><span class="gl">カメラ</span>${CFG.cams.map(([k,t])=>`<button type="button" data-cam="${k}">${t}</button>`).join('')}</div></div>`;
  $('fig').before(bx);
  const hashOf=()=>'#s'+ST.s+'f'+ST.f;
  const sync=()=>{bx.querySelectorAll('[data-s]').forEach(b=>{b.setAttribute('aria-current',ST.s===+b.dataset.s);b.href='#s'+b.dataset.s+'f'+ST.f});
    bx.querySelectorAll('[data-f]').forEach(b=>{b.setAttribute('aria-current',ST.f===+b.dataset.f);b.href='#s'+ST.s+'f'+b.dataset.f});
    bx.querySelectorAll('[data-tw]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.tw===ST.town));
    bx.querySelectorAll('[data-sc]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.sc===ST.scene));bx.querySelectorAll('[data-cam]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.cam===ST.cam))};
  /* cameras, in each landmark's own frame (x to its right, z toward its street): 'stage' the stage and its light rig from the lawn, 'fount' the fountain from the square, 'all' the app's own first view */
  const camTo=()=>{const R3=window.__R3;if(!R3||!R3.dbg)return;const {world,THREE}=R3.dbg();const C=CFG.camDef[ST.cam],F=C&&(window.__lgFoc||[]).find(f=>f.k===C.lm);if(ST.cam==='all'||!F){R3.fitAll();return}
    world.updateMatrixWorld(true);const sc=world.getWorldScale(new THREE.Vector3()).x,fa=F.face||0,
      L=(x,y,z)=>new THREE.Vector3(F.x+x*Math.cos(fa)+z*Math.sin(fa),F.y+y,F.z-x*Math.sin(fa)+z*Math.cos(fa)),tl=L(...C.t),az=fa+C.az,
      off=new THREE.Vector3(Math.sin(az)*Math.cos(C.el),Math.sin(C.el),Math.cos(az)*Math.cos(C.el)).multiplyScalar(C.d);
    R3.dbg().controls.autoRotate=false;R3.dbg().controls.minDistance=Math.min(R3.dbg().controls.minDistance,C.d*sc*.9);R3.setPose({p:world.localToWorld(tl.clone().add(off)),t:world.localToWorld(tl.clone())});window.__lgLock=true};
  window.__lgCam=camTo;
  const rebuild=()=>{const R3=window.__R3;if(!town||!R3||!R3.ready)return false;flags();window.__lgFoc=[];const tw=CFG.towns[ST.town]||CFG.towns[0];$('n1').value=tw[0];$('b1').value=tw[1];syncMD();
    const v=read();town=makeTown(v.mode,v.n1,v.b1,v.n2,v.b2);town.lay=layout(town);try{apply(town)}catch(e){}
    R3.build(town);camTo();window.__lgBuilt=(window.__lgBuilt||0)+1;return true};
  window.__lgSet=o=>{Object.assign(ST,o);sync();if((o.s!=null||o.f!=null)&&location.hash!==hashOf())history.replaceState(null,'',hashOf());if(o.cam&&Object.keys(o).length===1){camTo();return true}return rebuild()};
  window.__lgState=()=>({...ST,lms:town&&town.lay?town.lay.lms:null,time:town&&town.time});
  addEventListener('hashchange',()=>{if(parseHash()){sync();rebuild()}else sync()});
  bx.addEventListener('click',e=>{const a=e.target.closest('a.vb');if(a){e.preventDefault();
      if(a.dataset.s!=null){ST.s=+a.dataset.s;if(ST.cam==='fount')ST.cam='stage'}else{ST.f=+a.dataset.f;if(ST.cam==='stage')ST.cam='fount'}
      history.replaceState(null,'',hashOf());sync();rebuild();return}
    const b=e.target.closest('[data-tw],[data-sc],[data-cam]');if(!b)return;
    if(b.dataset.tw){ST.town=+b.dataset.tw;sync();rebuild();return}
    if(b.dataset.sc){ST.scene=b.dataset.sc;sync();rebuild();return}ST.cam=b.dataset.cam;sync();camTo()});
  sync();
  {const tw=CFG.towns[ST.town];$('n1').value=tw[0];$('b1').value=tw[1]}syncMD();setMode('one');update();go();
  {let n=0;const w=setInterval(()=>{if(++n>900){clearInterval(w);return}if(window.__R3&&$('mk').hidden&&!window.__R3.busy&&town&&town.lay){clearInterval(w);setTimeout(()=>{camTo();window.__lgReady=1},600)}},100)}
  setTimeout(()=>{$('mk')&&$('mk').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))},300);}
