/* [bridge2] comparison panel (this page only): cards pick the variant by #v0..#v4; town, scene and camera are buttons; the cameras frame the town's road bridge. */
if(window.parent!==window){const f0=document.getElementById('fig');if(f0)f0.scrollIntoView=function(){}}
{const CFG=window.__BRCFG;
  const ST={v:CFG.def,p:0,town:0,scene:'昼',cam:'near'};
  /* #v1 or #v1p2: the material, then the deck profile (0 when left out) */
  const parseHash=()=>{const m=location.hash.match(/^#v(\d)(?:p(\d))?$/);if(!m)return false;const v=+m[1],p=+(m[2]||0);if(!CFG.cards.some(c=>c[0]===v)||!CFG.pcards.some(c=>c[0]===p)||(ST.v===v&&ST.p===p))return false;ST.v=v;ST.p=p;return true};
  const hashOf=()=>'#v'+ST.v+(ST.p?'p'+ST.p:'');
  parseHash();
  const flags=()=>{window.__BRV=ST.v;window.__BRP=ST.p};flags();
  const mk0=makeTown;makeTown=(...a)=>{const T=mk0(...a),fx=new Set(T.fx);
    T.time=ST.scene==='夜'?'夜':'昼';T.season=ST.scene==='冬'?'冬':'夏';
    if(T.time!=='昼')fx.delete('rainbow');if(T.time==='夜'&&!T.cv.has('estar'))fx.add('nocloud');T.fx=fx;T.tWhy=`比較用の「${T.season}・${T.time}」`;return T};
  const css=document.createElement('style');css.textContent=`
  .crp{margin:0 0 10px;background:#f6f3ec;border:1px solid #d9d2c3;border-radius:14px;padding:8px 12px 10px;font:12.5px/1.4 "Zen Maru Gothic","Hiragino Sans","Noto Sans JP",sans-serif;color:#24231f}
  .crp h2{margin:0 0 6px;font-size:14px;font-weight:900;color:#24231f;display:flex;align-items:center;gap:8px}
  .crp h2::before{content:'';width:22px;height:12px;border-radius:2px;background:linear-gradient(180deg,#d9d2c4 0 35%,#7a5232 35% 55%,#8fb8a0 55%);border:1px solid #9a9488}
  .crp .vs{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:5px}.crp .ps{grid-template-columns:repeat(4,minmax(0,1fr))}
  .crp h3{margin:8px 0 4px;font-size:12.5px;font-weight:900;color:#24231f}
  .crp .row{display:flex;flex-wrap:wrap;gap:6px 16px;margin-top:8px;align-items:center}
  .crp .gr{display:flex;flex-wrap:wrap;gap:4px;align-items:center}
  .crp .gl{font-size:11px;font-weight:700;color:#6a6355;margin-right:2px}
  .crp button,.crp a.vb{font:inherit;border:1px solid #cfc7b6;background:#fffdf8;color:#24231f;border-radius:999px;padding:3px 10px;min-height:34px;cursor:pointer;text-decoration:none}
  .crp [aria-pressed=true],.crp a.vb[aria-current=true]{background:#24231f;border-color:#24231f;color:#fff}
  .crp button:focus-visible,.crp a:focus-visible{outline:3px solid #2f7d4f;outline-offset:2px}
  .crp a.vb{display:block;width:100%;text-align:left;border-radius:10px;padding:6px 8px;min-height:0}
  .crp .vb b{font-weight:900;display:block}.crp .vb small{display:block;font-size:11px;opacity:.92;margin-top:2px}.crp .vb i{display:block;font-style:normal;font-size:10.5px;opacity:.75;margin-top:3px}
  @media (max-width:900px){.crp .vs{grid-template-columns:repeat(2,minmax(0,1fr))}}
  @media (max-width:520px){.crp .vs{grid-template-columns:repeat(1,minmax(0,1fr))}}`;
  document.head.appendChild(css);
  const bx=document.createElement('section');bx.id='crp';bx.className='crp';bx.setAttribute('aria-label',CFG.title);
  bx.innerHTML=`<h2>${CFG.title}</h2><nav class="vs" aria-label="案">${CFG.cards.map(([v,t,d,r])=>`<a class="vb" data-v="${v}" href="#v${v}"><b>${v} ${t}</b><small>${d}</small>${r?`<i>参考：${r}</i>`:''}</a>`).join('')}</nav>`+
    `<h3>橋の反り（縦断）</h3><nav class="vs ps" aria-label="反り">${CFG.pcards.map(([p,t,d,r])=>`<a class="vb" data-p="${p}" href="#v1p${p}"><b>p${p} ${t}</b><small>${d}</small>${r?`<i>参考：${r}</i>`:''}</a>`).join('')}</nav>`+
    `<div class="row"><div class="gr" role="group" aria-label="町"><span class="gl">町</span>${CFG.towns.map(([n,b,d],i)=>`<button type="button" data-tw="${i}">${d}</button>`).join('')}</div>`+
    `<div class="gr" role="group" aria-label="場面"><span class="gl">場面</span>${['昼','夜','冬'].map(t=>`<button type="button" data-sc="${t}">${t}</button>`).join('')}</div>`+
    `<div class="gr" role="group" aria-label="カメラ"><span class="gl">カメラ</span>${CFG.cams.map(([k,t])=>`<button type="button" data-cam="${k}">${t}</button>`).join('')}</div></div>`;
  $('fig').before(bx);
  const sync=()=>{bx.querySelectorAll('[data-v]').forEach(b=>b.setAttribute('aria-current',ST.v===+b.dataset.v));bx.querySelectorAll('[data-p]').forEach(b=>b.setAttribute('aria-current',ST.p===+b.dataset.p));bx.querySelectorAll('[data-tw]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.tw===ST.town));
    bx.querySelectorAll('[data-sc]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.sc===ST.scene));bx.querySelectorAll('[data-cam]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.cam===ST.cam))};
  /* cameras in the bridge's own frame (u along the road, o across it, from the middle of its run at the banks' road level): 'all' is the app's own first view */
  const camTo=()=>{const R3=window.__R3;if(!R3||!R3.dbg)return;const {world,THREE}=R3.dbg(),L=town&&town.lay;const br=L?L.all.filter(c=>c.t==='bridge'):[];if(ST.cam==='all'||!br.length){R3.fitAll();return}
    world.updateMatrixWorld(true);const al=br[0].dir==='i',cx=br.reduce((s,c)=>s+c.i,0)/br.length-L.N/2+.5,cz=br.reduce((s,c)=>s+c.j,0)/br.length-L.N/2+.5,C=CFG.camDef[ST.cam],sc=world.getWorldScale(new THREE.Vector3()).x,
      W=(u,y,o)=>new THREE.Vector3(cx+(al?u:o),y,cz+(al?o:u)),tl=W(C.t[0],C.t[1],C.t[2]),D=C.d*(ST.cam==='flat'?1+.5*(br.length-1):1),OF=(az,el)=>W(Math.sin(az)*Math.cos(el)*D,Math.sin(el)*D,Math.cos(az)*Math.cos(el)*D).sub(W(0,0,0));
    /* of the four mirror views (either side of the river, either bank) take the one with the clearest line of sight to the bridge */
    const rc=new THREE.Raycaster(),ms=[];world.traverse(o=>{if(o.isMesh&&o.visible)ms.push(o)});
    const clear=o=>{const a=world.localToWorld(tl.clone()),b=world.localToWorld(tl.clone().add(o)),dv=b.clone().sub(a),L=dv.length();rc.set(a,dv.normalize());rc.near=.6*sc;rc.far=L;return rc.intersectObjects(ms,false).length};
    /* (a side-on view keeps its height; the others may also look from a little higher) */
    let off=null,best=1e9;for(const el of ST.cam==='flat'?[C.el]:[C.el,C.el+.3])for(const az of [C.az,-C.az,Math.PI-C.az,Math.PI+C.az]){const o=OF(az,el),n=clear(o);if(n<best){best=n;off=o}}
    R3.dbg().controls.autoRotate=false;R3.dbg().controls.minDistance=Math.min(R3.dbg().controls.minDistance,C.d*sc*.9);R3.setPose({p:world.localToWorld(tl.clone().add(off)),t:world.localToWorld(tl.clone())});window.__lgLock=true};
  window.__lgCam=camTo;
  const rebuild=()=>{if(!town||!R3.ready)return false;flags();window.__lgFoc=[];const tw=CFG.towns[ST.town]||CFG.towns[0];$('n1').value=tw[0];$('b1').value=tw[1];syncMD();
    const v=read();town=makeTown(v.mode,v.n1,v.b1,v.n2,v.b2);town.lay=layout(town);try{apply(town)}catch(e){}
    R3.build(town);camTo();window.__lgBuilt=(window.__lgBuilt||0)+1;return true};
  window.__lgSet=o=>{Object.assign(ST,o);sync();if((o.v!=null||o.p!=null)&&location.hash!==hashOf())history.replaceState(null,'',hashOf());if(o.cam&&Object.keys(o).length===1){camTo();return true}return rebuild()};
  window.__lgState=()=>({...ST});
  addEventListener('hashchange',()=>{if(parseHash()){sync();rebuild()}else sync()});
  bx.addEventListener('click',e=>{const a=e.target.closest('a.vb');if(a){e.preventDefault();if(a.dataset.p!=null)ST.p=+a.dataset.p;else ST.v=+a.dataset.v;history.replaceState(null,'',hashOf());sync();rebuild();return}
    const b=e.target.closest('[data-tw],[data-sc],[data-cam]');if(!b)return;
    if(b.dataset.tw){ST.town=+b.dataset.tw;sync();rebuild();return}
    if(b.dataset.sc){ST.scene=b.dataset.sc;sync();rebuild();return}ST.cam=b.dataset.cam;sync();camTo()});
  sync();
  {const tw=CFG.towns[ST.town];$('n1').value=tw[0];$('b1').value=tw[1]}syncMD();setMode('one');update();go();
  {let n=0;const w=setInterval(()=>{if(++n>900){clearInterval(w);return}if(window.__R3&&$('mk').hidden&&!R3.busy&&town&&town.lay){clearInterval(w);setTimeout(()=>{camTo();window.__lgReady=1},600)}},100)}
  setTimeout(()=>{$('mk')&&$('mk').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))},300);}
