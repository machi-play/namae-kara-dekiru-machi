/* [later_rail] comparison panel (this page only): cards pick #v0 (the app as it is) or one of the fixes (#v1…); town, scene and camera are buttons. window.__LRV / __LRT / __LRW switch the fixes on. */
if(window.parent!==window){const f0=document.getElementById('fig');if(f0)f0.scrollIntoView=function(){}}
{const CFG=window.__LRCFG;
  const ST={v:CFG.def,town:0,scene:'昼',cam:CFG.cams[0][0]};
  const parseHash=()=>{const m=location.hash.match(/^#v(\d)$/);if(m&&CFG.cards.some(c=>c[0]===+m[1])&&ST.v!==+m[1]){ST.v=+m[1];return true}return false};
  parseHash();
  /* each card's switches: v the fixes (41・55, 28, 5 and the indicator), t the warning's lead in s (0 = the app's timing), w white arrows */
  const flags=()=>{const f=(CFG.cards.find(c=>c[0]===ST.v)||[])[4]||{};window.__LRV=f.v||0;window.__LRT=f.t||0;window.__LRW=f.w||0};flags();
  const mk0=makeTown;makeTown=(...a)=>{const T=mk0(...a),tw=CFG.towns[ST.town]||CFG.towns[0],e=tw[3]&&[...LM,...LMX].find(l=>l.k===tw[3]),fx=new Set(T.fx);
    if(e){T.A={...T.A,lm:e};T.lm2=null}if(ST.scene==='夜'){T.time='夜';fx.delete('rainbow');if(!T.cv.has('estar'))fx.add('nocloud');T.fx=fx;T.tWhy='比較用の「夜」'}return T};
  const css=document.createElement('style');css.textContent=`
  .lrp{margin:0 0 10px;background:#f6f3ec;border:1px solid #d9d2c3;border-radius:14px;padding:8px 12px 10px;font:12.5px/1.4 "Zen Maru Gothic","Hiragino Sans","Noto Sans JP",sans-serif;color:#24231f}
  .lrp h2{margin:0 0 6px;font-size:14px;font-weight:900;color:#24231f}
  .lrp .vs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:5px}
  .lrp .row{display:flex;flex-wrap:wrap;gap:6px 16px;margin-top:8px;align-items:center}
  .lrp .gr{display:flex;flex-wrap:wrap;gap:4px;align-items:center}
  .lrp .gl{font-size:11px;font-weight:700;color:#6a6355;margin-right:2px}
  .lrp button,.lrp a.vb{font:inherit;border:1px solid #cfc7b6;background:#fffdf8;color:#24231f;border-radius:999px;padding:3px 10px;min-height:34px;cursor:pointer;text-decoration:none}
  .lrp [aria-pressed=true],.lrp a.vb[aria-current=true]{background:#24231f;border-color:#24231f;color:#fff}
  .lrp button:focus-visible,.lrp a:focus-visible{outline:3px solid #2f7d4f;outline-offset:2px}
  .lrp a.vb{display:block;width:100%;text-align:left;border-radius:10px;padding:6px 8px;min-height:0}
  .lrp .vb b{font-weight:900;display:block}.lrp .vb small{display:block;font-size:11px;opacity:.92;margin-top:2px}.lrp .vb i{display:block;font-style:normal;font-size:10.5px;opacity:.75;margin-top:3px}
  .lrp .note{margin-top:6px;font-size:11px;color:#6a6355}
  @media (max-width:520px){.lrp .vs{grid-template-columns:repeat(1,minmax(0,1fr))}}`;
  document.head.appendChild(css);
  const bx=document.createElement('section');bx.id='lrp';bx.className='lrp';bx.setAttribute('aria-label',CFG.title);
  bx.innerHTML=`<h2>${CFG.title}</h2><nav class="vs" aria-label="案">${CFG.cards.map(([v,t,d,r])=>`<a class="vb" data-v="${v}" href="#v${v}"><b>${v} ${t}</b><small>${d}</small>${r?`<i>参考：${r}</i>`:''}</a>`).join('')}</nav>`+
    `<div class="row"><div class="gr" role="group" aria-label="町"><span class="gl">町</span>${CFG.towns.map((t,i)=>`<button type="button" data-tw="${i}">${t[2]}</button>`).join('')}</div>`+
    `<div class="gr" role="group" aria-label="場面"><span class="gl">場面</span>${['昼','夜'].map(t=>`<button type="button" data-sc="${t}">${t}</button>`).join('')}</div>`+
    `<div class="gr" role="group" aria-label="カメラ"><span class="gl">カメラ</span>${CFG.cams.map(([k,t])=>`<button type="button" data-cam="${k}">${t}</button>`).join('')}</div></div><div class="note" id="lrnote"></div>`;
  $('fig').before(bx);
  const sync=()=>{bx.querySelectorAll('[data-v]').forEach(b=>b.setAttribute('aria-current',ST.v===+b.dataset.v));bx.querySelectorAll('[data-tw]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.tw===ST.town));
    bx.querySelectorAll('[data-sc]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.sc===ST.scene));bx.querySelectorAll('[data-cam]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.cam===ST.cam));
    const tw=CFG.towns[ST.town];$('lrnote').textContent=tw[5]||''};
  /* cameras in cell units of the town's grid: [i, y, j] for the target and the eye ('all' = the app's own first view) */
  const camTo=()=>{const R3=window.__R3;if(!R3||!R3.dbg)return;const {world,THREE,N}=R3.dbg();const tw=CFG.towns[ST.town],C=tw[4]&&tw[4][ST.cam];if(ST.cam==='all'||!C){R3.fitAll();return}
    world.updateMatrixWorld(true);const P=a=>world.localToWorld(new THREE.Vector3(a[0]-N/2,a[1],a[2]-N/2)),t=P(C[0]),p=t.clone().lerp(P(C[1]),1.9);/* the app's narrower lens: the eye a little further back */
    R3.dbg().controls.autoRotate=false;R3.dbg().controls.minDistance=Math.min(R3.dbg().controls.minDistance,p.distanceTo(t)*.9);R3.setPose({p,t});window.__lgLock=true};
  const rebuild=()=>{if(!town||!R3.ready)return false;flags();const tw=CFG.towns[ST.town]||CFG.towns[0];$('n1').value=tw[0];$('b1').value=tw[1];syncMD();
    const v=read();town=makeTown(v.mode,v.n1,v.b1,v.n2,v.b2);town.lay=layout(town);try{apply(town)}catch(e){}
    R3.build(town);camTo();return true};
  window.__lgSet=o=>{Object.assign(ST,o);sync();if(o.v!=null&&location.hash!=='#v'+ST.v)history.replaceState(null,'','#v'+ST.v);if(o.cam&&Object.keys(o).length===1){camTo();return true}return rebuild()};
  addEventListener('hashchange',()=>{if(parseHash()){sync();rebuild()}else sync()});
  bx.addEventListener('click',e=>{const a=e.target.closest('a.vb');if(a){e.preventDefault();ST.v=+a.dataset.v;history.replaceState(null,'','#v'+ST.v);sync();rebuild();return}
    const b=e.target.closest('[data-tw],[data-sc],[data-cam]');if(!b)return;
    if(b.dataset.tw){ST.town=+b.dataset.tw;const tw=CFG.towns[ST.town];if(!tw[4]||!tw[4][ST.cam])ST.cam=tw[4]?Object.keys(tw[4])[0]:'all';sync();rebuild();return}
    if(b.dataset.sc){ST.scene=b.dataset.sc;sync();rebuild();return}ST.cam=b.dataset.cam;sync();camTo()});
  sync();
  {const tw=CFG.towns[ST.town];$('n1').value=tw[0];$('b1').value=tw[1]}syncMD();setMode('one');update();go();
  {let n=0;const w=setInterval(()=>{if(++n>900){clearInterval(w);return}if(window.__R3&&R3.ready&&!R3.busy&&town&&town.lay&&R3.dbg().world){clearInterval(w);setTimeout(()=>{camTo();window.__lgReady=1},600)}},100)}}
