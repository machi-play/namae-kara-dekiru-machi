/* [lookout] comparison panel (this page only): cards pick the design (#v1..#v3; #v0 is the app as it is, on its own page); town, scene and camera are buttons.
   The three hill towns are given the lookout park; the fourth town shows what happens to a name that asks for it in a town with no hill (タワーにする / 丘にする). */
if(window.parent!==window){const f0=document.getElementById('fig');if(f0)f0.scrollIntoView=function(){}}
{const CFG=window.__LKCFG,BASE=!!CFG.base;
  const ST={v:BASE?0:CFG.def,town:0,scene:'春',cam:'near',fb:'tower'};
  const parseHash=()=>{const m=location.hash.match(/^#v(\d)$/);if(!m)return false;const v=+m[1];if(!BASE&&v===0||BASE&&v>0){location.replace((BASE?CFG.main:CFG.base0)+'#v'+v);return false}if(!BASE&&CFG.cards.some(c=>c[0]===v)&&ST.v!==v){ST.v=v;return true}return false};
  parseHash();
  const flags=()=>{window.__LKOPT={v:ST.v||1,fb:ST.fb}};flags();
  const SC={春:['春','昼'],夏:['夏','昼'],秋:['秋','昼'],冬:['冬','昼'],夜:['夏','夜']};
  const mk0=makeTown;makeTown=(...a)=>{const T=mk0(...a),tw=CFG.towns[ST.town],fx=new Set(T.fx),[se,tm]=SC[ST.scene];
    if(tw[3]&&!BASE){const e=[...LM,...LMX].find(l=>l.k==='lookout');if(e){T.A={...T.A,lm:e};T.lm2=null}}
    T.time=tm;T.season=se;if(se==='冬')fx.add('snow');else fx.delete('snow');if(T.time!=='昼')fx.delete('rainbow');if(T.time==='夜'&&!T.cv.has('estar'))fx.add('nocloud');T.fx=fx;T.tWhy=`比較用の「${T.season}・${T.time}」`;return T};
  const css=document.createElement('style');css.textContent=`
  .lkp{margin:0 0 10px;background:#f6f3ec;border:1px solid #d9d2c3;border-radius:14px;padding:8px 12px 10px;font:12.5px/1.4 "Zen Maru Gothic","Hiragino Sans","Noto Sans JP",sans-serif;color:#24231f}
  .lkp h2{margin:0 0 6px;font-size:14px;font-weight:900;color:#24231f}
  .lkp .vs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:5px}
  .lkp .row{display:flex;flex-wrap:wrap;gap:6px 16px;margin-top:8px;align-items:center}
  .lkp .gr{display:flex;flex-wrap:wrap;gap:4px;align-items:center}
  .lkp .gl{font-size:11px;font-weight:700;color:#6a6355;margin-right:2px}
  .lkp button,.lkp a.vb{font:inherit;border:1px solid #cfc7b6;background:#fffdf8;color:#24231f;border-radius:999px;padding:3px 10px;min-height:34px;cursor:pointer;text-decoration:none}
  .lkp [aria-pressed=true],.lkp a.vb[aria-current=true]{background:#24231f;border-color:#24231f;color:#fff}
  .lkp button:focus-visible,.lkp a:focus-visible{outline:3px solid #2f7d4f;outline-offset:2px}
  .lkp a.vb{display:block;width:100%;text-align:left;border-radius:10px;padding:6px 8px;min-height:0}
  .lkp .vb b{font-weight:900;display:block}.lkp .vb small{display:block;font-size:11px;opacity:.92;margin-top:2px}.lkp .vb i{display:block;font-style:normal;font-size:10.5px;opacity:.75;margin-top:3px}
  .lkp .nb{margin-top:8px;font-size:11.5px;color:#4a4439}.lkp table{border-collapse:collapse;margin-top:4px}.lkp td,.lkp th{border:1px solid #d9d2c3;padding:2px 6px;text-align:right}.lkp th{background:#efe9dd}.lkp td:first-child{text-align:left}
  @media (max-width:900px){.lkp .vs{grid-template-columns:repeat(2,minmax(0,1fr))}}
  @media (max-width:520px){.lkp .vs{grid-template-columns:repeat(1,minmax(0,1fr))}}`;
  document.head.appendChild(css);
  const bx=document.createElement('section');bx.id='lkp';bx.className='lkp';bx.setAttribute('aria-label',CFG.title);
  bx.innerHTML=`<h2>${CFG.title}</h2><nav class="vs" aria-label="案">${CFG.cards.map(([v,t,d,r])=>`<a class="vb" data-v="${v}" href="${v===0?CFG.base0:CFG.main}#v${v}"><b>${v} ${t}</b><small>${d}</small>${r?`<i>参考：${r}</i>`:''}</a>`).join('')}</nav>`+
    `<div class="row"><div class="gr" role="group" aria-label="町"><span class="gl">町</span>${CFG.towns.map(([n,b,d],i)=>`<button type="button" data-tw="${i}">${d}</button>`).join('')}</div>`+
    `<div class="gr" role="group" aria-label="場面"><span class="gl">場面</span>${Object.keys(SC).map(t=>`<button type="button" data-sc="${t}">${t}</button>`).join('')}</div>`+
    `<div class="gr" role="group" aria-label="カメラ"><span class="gl">カメラ</span>${CFG.cams.map(([k,t])=>`<button type="button" data-cam="${k}">${t}</button>`).join('')}</div>`+
    (BASE?'':`<div class="gr" role="group" aria-label="丘のない町"><span class="gl">丘のない町で</span><button type="button" data-fb="tower">タワーにする</button><button type="button" data-fb="hill">丘にする</button></div>`)+`</div>`+
    `<div class="nb">${CFG.note}</div>`;
  $('fig').before(bx);
  const sync=()=>{bx.querySelectorAll('[data-v]').forEach(b=>b.setAttribute('aria-current',ST.v===+b.dataset.v));bx.querySelectorAll('[data-tw]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.tw===ST.town));
    bx.querySelectorAll('[data-sc]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.sc===ST.scene));bx.querySelectorAll('[data-cam]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.cam===ST.cam));bx.querySelectorAll('[data-fb]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.fb===ST.fb))};
  /* cameras, round the lookout's site (its spot taken from this town's build, or for #v0 the spot it would have): 'near' the park from its street side, 'view' from behind, looking out over the edge,
     'route' the footpath and its flights from the side, 'all' the app's own first view */
  const camTo=()=>{const R3=window.__R3;if(!R3||!R3.dbg)return;const {world,THREE}=R3.dbg();const tw=CFG.towns[ST.town],F=(window.__lgFoc||[]).find(f=>f.k==='lookout')||tw[4];if(ST.cam==='all'||!F){R3.fitAll();return}
    world.updateMatrixWorld(true);const C=CFG.camDef[ST.cam],sc=world.getWorldScale(new THREE.Vector3()).x,fa=F.face||0,
      L=(x,y,z)=>new THREE.Vector3(F.x+x*Math.cos(fa)+z*Math.sin(fa),F.y+y,F.z-x*Math.sin(fa)+z*Math.cos(fa));let tl,az;
    if(ST.cam==='route'&&F.path){const p=F.path[Math.min(F.path.length-1,Math.floor(F.path.length/2))];tl=new THREE.Vector3(p[0],p[1],p[2]);az=fa+C.az}else{tl=L(...C.t);az=fa+C.az+(ST.cam==='view'&&F.lv?Math.atan2(F.lv[0],F.lv[1])+Math.PI:0)}
    const off=new THREE.Vector3(Math.sin(az)*Math.cos(C.el),Math.sin(C.el),Math.cos(az)*Math.cos(C.el)).multiplyScalar(C.d);
    R3.dbg().controls.autoRotate=false;R3.dbg().controls.minDistance=Math.min(R3.dbg().controls.minDistance,C.d*sc*.9);R3.setPose({p:world.localToWorld(tl.clone().add(off)),t:world.localToWorld(tl.clone())});window.__lgLock=true};
  window.__lgCam=camTo;
  const rebuild=()=>{if(!town||!R3.ready)return false;flags();window.__lgFoc=[];window.__lgReady=0;const tw=CFG.towns[ST.town]||CFG.towns[0];$('n1').value=tw[0];$('b1').value=tw[1];syncMD();
    const v=read();town=makeTown(v.mode,v.n1,v.b1,v.n2,v.b2);town.lay=layout(town);try{apply(town)}catch(e){}
    R3.build(town);waitReady();return true};
  const waitReady=()=>{let n=0;const w=setInterval(()=>{if(++n>6000){clearInterval(w);return}const m=$('mk');if(m&&!m.hidden&&m.classList.contains('can'))m.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}));if(window.__R3&&!R3.busy&&town&&town.lay&&m.hidden&&$('done').hidden){clearInterval(w);setTimeout(()=>{camTo();window.__lgReady=1},700)}},100)};
  window.__lgSet=o=>{Object.assign(ST,o);sync();if(o.cam&&Object.keys(o).length===1){camTo();return true}return rebuild()};
  window.__lgState=()=>({...ST});
  addEventListener('hashchange',()=>{if(parseHash()){sync();rebuild()}else sync()});
  bx.addEventListener('click',e=>{const a=e.target.closest('a.vb');if(a){const v=+a.dataset.v;if(BASE!==(v===0))return;e.preventDefault();ST.v=v;history.replaceState(null,'','#v'+ST.v);sync();rebuild();return}
    const b=e.target.closest('[data-tw],[data-sc],[data-cam],[data-fb]');if(!b)return;
    if(b.dataset.tw){ST.town=+b.dataset.tw;sync();rebuild();return}
    if(b.dataset.sc){ST.scene=b.dataset.sc;sync();rebuild();return}
    if(b.dataset.fb){ST.fb=b.dataset.fb;sync();rebuild();return}ST.cam=b.dataset.cam;sync();camTo()});
  sync();
  {const tw=CFG.towns[ST.town];$('n1').value=tw[0];$('b1').value=tw[1]}syncMD();setMode('one');update();go();waitReady();
  setTimeout(()=>{$('mk')&&$('mk').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))},300);}
