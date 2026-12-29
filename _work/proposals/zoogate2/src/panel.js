/* [zoogate2] comparison panel (this page only, after zoo2's): cards pick the version by #v0..#v5 (#v0 = the app as it is; #v5 = zoo2 with bed 2 and its collar; #v1..#v4 = zoo2 with bed 2 and gate 1..4);
   town, scene and camera are buttons. The zoo is set on the town before it is laid out. */
if(window.parent!==window){const f0=document.getElementById('fig');if(f0)f0.scrollIntoView=function(){}}
{const CFG=window.__ZOCFG;
  const ST={v:CFG.def,town:0,scene:'町',cam:'gate'};
  const parseHash=()=>{const m=location.hash.match(/^#v(\d)$/);if(m&&CFG.cards.some(c=>c[0]===+m[1])&&ST.v!==+m[1]){ST.v=+m[1];return true}return false};
  parseHash();
  const flags=()=>{window.__ZOV=ST.v?2:0;window.__ZOG=ST.v===5?0:ST.v};flags();
  const mk0=makeTown;makeTown=(...a)=>{const T=mk0(...a),e=[...LM,...LMX].find(l=>l.k==='zoo'),fx=new Set(T.fx);
    if(e){T.A={...T.A,lm:e};T.lm2=null}fx.delete('small');
    if(ST.scene==='夜')T.time='夜';else if(ST.scene!=='町'){T.season=ST.scene;T.time='昼'}
    if(T.time!=='昼')fx.delete('rainbow');if(T.time==='夜'&&!T.cv.has('estar'))fx.add('nocloud');T.fx=fx;if(ST.scene!=='町')T.tWhy=`比較用の「${T.season}・${T.time}」`;return T};
  const css=document.createElement('style');css.textContent=`
  .zop{margin:0 0 10px;background:#f6f3ec;border:1px solid #d9d2c3;border-radius:14px;padding:8px 12px 10px;font:12.5px/1.4 "Zen Maru Gothic","Hiragino Sans","Noto Sans JP",sans-serif;color:#24231f}
  .zop h2{margin:0 0 6px;font-size:14px;font-weight:900;color:#24231f;display:flex;align-items:center;gap:8px}
  .zop h2::before{content:'';width:22px;height:12px;border-radius:6px 6px 2px 2px;background:linear-gradient(90deg,#e0533c 0 22%,#3f8f45 22% 78%,#e0533c 78%);border:1px solid #9a9488}
  .zop .fx{margin:0 0 6px;font-size:11.5px;color:#4b473f}
  .zop .vs{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:5px}
  .zop .row{display:flex;flex-wrap:wrap;gap:6px 16px;margin-top:8px;align-items:center}
  .zop .gr{display:flex;flex-wrap:wrap;gap:4px;align-items:center}
  .zop .gl{font-size:11px;font-weight:700;color:#6a6355;margin-right:2px}
  .zop button,.zop a.vb{font:inherit;border:1px solid #cfc7b6;background:#fffdf8;color:#24231f;border-radius:999px;padding:3px 10px;min-height:34px;cursor:pointer;text-decoration:none}
  .zop [aria-pressed=true],.zop a.vb[aria-current=true]{background:#24231f;border-color:#24231f;color:#fff}
  .zop button:focus-visible,.zop a:focus-visible{outline:3px solid #2f7d4f;outline-offset:2px}
  .zop a.vb{display:block;width:100%;text-align:left;border-radius:10px;padding:6px 8px;min-height:0}
  .zop .vb b{font-weight:900;display:block}.zop .vb small{display:block;font-size:11px;opacity:.92;margin-top:2px}.zop .vb i{display:block;font-style:normal;font-size:10.5px;opacity:.75;margin-top:3px}
  @media (max-width:900px){.zop .vs{grid-template-columns:repeat(2,minmax(0,1fr))}}
  @media (max-width:520px){.zop .vs{grid-template-columns:repeat(1,minmax(0,1fr))}}`;
  document.head.appendChild(css);
  const bx=document.createElement('section');bx.id='zop';bx.className='zop';bx.setAttribute('aria-label',CFG.title);
  bx.innerHTML=`<h2>${CFG.title}</h2><p class="fx">${CFG.fixes}</p><nav class="vs" aria-label="案">${CFG.cards.map(([v,t,d,r])=>`<a class="vb" data-v="${v}" href="#v${v}"><b>${v} ${t}</b><small>${d}</small>${r?`<i>参考：${r}</i>`:''}</a>`).join('')}</nav>`+
    `<div class="row"><div class="gr" role="group" aria-label="町"><span class="gl">町</span>${CFG.towns.map(([n,b,d],i)=>`<button type="button" data-tw="${i}">${d}</button>`).join('')}</div>`+
    `<div class="gr" role="group" aria-label="場面"><span class="gl">場面</span>${['町','春','夏','秋','冬','夜'].map(t=>`<button type="button" data-sc="${t}">${t==='町'?'町のまま':t}</button>`).join('')}</div>`+
    `<div class="gr" role="group" aria-label="カメラ"><span class="gl">カメラ</span>${CFG.cams.map(([k,t])=>`<button type="button" data-cam="${k}">${t}</button>`).join('')}</div></div>`;
  $('fig').before(bx);
  const sync=()=>{bx.querySelectorAll('[data-v]').forEach(b=>b.setAttribute('aria-current',ST.v===+b.dataset.v));bx.querySelectorAll('[data-tw]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.tw===ST.town));
    bx.querySelectorAll('[data-sc]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.sc===ST.scene));bx.querySelectorAll('[data-cam]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.cam===ST.cam))};
  /* cameras in the zoo's own frame (x to its right, z toward its gate): t target, az from the gate side, el, d; 'path' frames the footpath from the gate to the street (or the zoo's front where there is none), 'all' the app's own first view */
  const camTo=()=>{const R3=window.__R3;if(!R3||!R3.dbg)return;const {world,THREE}=R3.dbg();const F=(window.__lgFoc||[]).find(f=>f.k==='zoo');if(ST.cam==='all'||!F){R3.fitAll();return}
    world.updateMatrixWorld(true);const fa=F.face||0,L=(x,y,z)=>new THREE.Vector3(F.x+x*Math.cos(fa)+z*Math.sin(fa),F.y+y,F.z-x*Math.sin(fa)+z*Math.cos(fa));let C=CFG.camDef[ST.cam],tl=L(...C.t);
    if(ST.cam==='path'){const P=window.__zpPath||[];if(P.length){const xs=P.map(p=>p[0]),zs=P.map(p=>p[2]),ys=P.map(p=>p[1]);tl=new THREE.Vector3((Math.min(...xs)+Math.max(...xs))/2,Math.min(...ys),(Math.min(...zs)+Math.max(...zs))/2);
      C={...C,d:Math.max(8,1.9*Math.max(Math.max(...xs)-Math.min(...xs),Math.max(...zs)-Math.min(...zs)))}}else C=CFG.camDef.front}
    const sc=world.getWorldScale(new THREE.Vector3()).x,az=fa+C.az,off=new THREE.Vector3(Math.sin(az)*Math.cos(C.el),Math.sin(C.el),Math.cos(az)*Math.cos(C.el)).multiplyScalar(C.d);
    R3.dbg().controls.autoRotate=false;R3.dbg().controls.minDistance=Math.min(R3.dbg().controls.minDistance,C.d*sc*.9);R3.setPose({p:world.localToWorld(tl.clone().add(off)),t:world.localToWorld(tl.clone())});window.__lgLock=true};
  window.__lgCam=camTo;
  const rebuild=()=>{if(!town||!R3.ready)return false;flags();window.__lgFoc=[];const tw=CFG.towns[ST.town]||CFG.towns[0];$('n1').value=tw[0];$('b1').value=tw[1];syncMD();
    const v=read();town=makeTown(v.mode,v.n1,v.b1,v.n2,v.b2);town.lay=layout(town);try{apply(town)}catch(e){}
    R3.build(town);camTo();window.__lgBuilt=(window.__lgBuilt||0)+1;return true};
  window.__lgSet=o=>{Object.assign(ST,o);sync();if(o.v!=null&&location.hash!=='#v'+ST.v)history.replaceState(null,'','#v'+ST.v);if(o.cam&&Object.keys(o).length===1){camTo();return true}return rebuild()};
  window.__lgState=()=>({...ST});
  addEventListener('hashchange',()=>{if(parseHash()){sync();rebuild()}else sync()});
  bx.addEventListener('click',e=>{const a=e.target.closest('a.vb');if(a){e.preventDefault();ST.v=+a.dataset.v;history.replaceState(null,'','#v'+ST.v);sync();rebuild();return}
    const b=e.target.closest('[data-tw],[data-sc],[data-cam]');if(!b)return;
    if(b.dataset.tw){ST.town=+b.dataset.tw;sync();rebuild();return}
    if(b.dataset.sc){ST.scene=b.dataset.sc;sync();rebuild();return}ST.cam=b.dataset.cam;sync();camTo()});
  sync();
  {const tw=CFG.towns[ST.town];$('n1').value=tw[0];$('b1').value=tw[1]}syncMD();setMode('one');update();go();
  {let n=0;const w=setInterval(()=>{if(++n>900){clearInterval(w);return}if(window.__R3&&$('mk').hidden&&!R3.busy&&town&&town.lay){clearInterval(w);setTimeout(()=>{camTo();window.__lgReady=1},600)}},100)}
  setTimeout(()=>{$('mk')&&$('mk').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))},300);}
