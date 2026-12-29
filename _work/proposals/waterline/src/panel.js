/* [waterline] comparison panel (this page only): cards pick the variant by #v0..#v2; town, scene and camera are buttons. The camera looks at a bridge's bank end where the river runs on beside it. */
if(window.parent!==window){const f0=document.getElementById('fig');if(f0)f0.scrollIntoView=function(){}}
{const CFG=window.__WLCFG;
  const ST={v:CFG.def,town:0,scene:'昼',cam:'end'};
  const parseHash=()=>{const m=location.hash.match(/^#v(\d)$/);if(m&&CFG.cards.some(c=>c[0]===+m[1])&&ST.v!==+m[1]){ST.v=+m[1];return true}return false};
  parseHash();
  const flags=()=>{window.__WLV=ST.v};flags();
  const SC={'昼':['昼','夏'],'夕方':['夕方','秋'],'夜':['夜','夏'],'冬':['昼','冬']};
  const mk0=makeTown;makeTown=(...a)=>{const T=mk0(...a),fx=new Set(T.fx),[tm,se]=SC[ST.scene];T.time=tm;T.season=se;
    if(T.time!=='昼')fx.delete('rainbow');if(T.time==='夜'&&!T.cv.has('estar'))fx.add('nocloud');T.fx=fx;T.tWhy=`比較用の「${T.season}・${T.time}」`;return T};
  const css=document.createElement('style');css.textContent=`
  .wlp{margin:0 0 10px;background:#f6f3ec;border:1px solid #d9d2c3;border-radius:14px;padding:8px 12px 10px;font:12.5px/1.4 "Zen Maru Gothic","Hiragino Sans","Noto Sans JP",sans-serif;color:#24231f}
  .wlp h2{margin:0 0 6px;font-size:14px;font-weight:900;color:#24231f;display:flex;align-items:center;gap:8px}
  .wlp h2::before{content:'';width:22px;height:12px;border-radius:2px;background:linear-gradient(180deg,#c2b9a7 0 45%,#7fcfcc 45%);border:1px solid #9a9488}
  .wlp .vs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:5px}
  .wlp .row{display:flex;flex-wrap:wrap;gap:6px 16px;margin-top:8px;align-items:center}
  .wlp .gr{display:flex;flex-wrap:wrap;gap:4px;align-items:center}
  .wlp .gl{font-size:11px;font-weight:700;color:#6a6355;margin-right:2px}
  .wlp button,.wlp a.vb{font:inherit;border:1px solid #cfc7b6;background:#fffdf8;color:#24231f;border-radius:999px;padding:3px 10px;min-height:34px;cursor:pointer;text-decoration:none}
  .wlp [aria-pressed=true],.wlp a.vb[aria-current=true]{background:#24231f;border-color:#24231f;color:#fff}
  .wlp button:focus-visible,.wlp a:focus-visible{outline:3px solid #2f7d4f;outline-offset:2px}
  .wlp a.vb{display:block;width:100%;text-align:left;border-radius:10px;padding:6px 8px;min-height:0}
  .wlp .vb b{font-weight:900;display:block}.wlp .vb small{display:block;font-size:11px;opacity:.92;margin-top:2px}.wlp .vb i{display:block;font-style:normal;font-size:10.5px;opacity:.75;margin-top:3px}
  @media (max-width:700px){.wlp .vs{grid-template-columns:repeat(1,minmax(0,1fr))}}`;
  document.head.appendChild(css);
  const bx=document.createElement('section');bx.id='wlp';bx.className='wlp';bx.setAttribute('aria-label',CFG.title);
  bx.innerHTML=`<h2>${CFG.title}</h2><nav class="vs" aria-label="案">${CFG.cards.map(([v,t,d,r])=>`<a class="vb" data-v="${v}" href="#v${v}"><b>${v} ${t}</b><small>${d}</small>${r?`<i>参考：${r}</i>`:''}</a>`).join('')}</nav>`+
    `<div class="row"><div class="gr" role="group" aria-label="町"><span class="gl">町</span>${CFG.towns.map(([n,b,d],i)=>`<button type="button" data-tw="${i}">${d}</button>`).join('')}</div>`+
    `<div class="gr" role="group" aria-label="場面"><span class="gl">場面</span>${Object.keys(SC).map(t=>`<button type="button" data-sc="${t}">${t}</button>`).join('')}</div>`+
    `<div class="gr" role="group" aria-label="カメラ"><span class="gl">カメラ</span>${CFG.cams.map(([k,t])=>`<button type="button" data-cam="${k}">${t}</button>`).join('')}</div></div>`;
  $('fig').before(bx);
  const sync=()=>{bx.querySelectorAll('[data-v]').forEach(b=>b.setAttribute('aria-current',ST.v===+b.dataset.v));bx.querySelectorAll('[data-tw]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.tw===ST.town));
    bx.querySelectorAll('[data-sc]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.sc===ST.scene));bx.querySelectorAll('[data-cam]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.cam===ST.cam))};
  /* the first bridge (in reading order) with a bank end that has the river running on beside it; cameras in that end's frame: u along the road (toward the bridge's middle +), o across it (toward the river beside +) */
  const spot=()=>{const L=town.lay,N=L.N,C=L.C,br=L.all.filter(c=>c.t==='bridge').sort((p,q)=>(p.i+p.j)-(q.i+q.j));
    for(const c of br){const al=c.dir==='i';for(const e of [-1,1]){const nx=al?C[c.i+e]?.[c.j]:C[c.i]?.[c.j+e];if(nx&&nx.t==='bridge')continue;
      for(const s of [1,-1]){const sd=al?C[c.i]?.[c.j+s]:C[c.i-s]?.[c.j];if(!sd||sd.t!=='river')continue;const x0=c.i-N/2+.5,z0=c.j-N/2+.5;
        return (u,y,o)=>{const U=-e*u,O=s*o;return al?[x0+U,y,z0+O]:[x0-O,y,z0+U]}}}}return null};
  const camTo=()=>{const R3=window.__R3;if(!R3||!R3.dbg)return;const {world,THREE,controls}=R3.dbg();const W=town&&town.lay&&spot();if(ST.cam==='all'||!W){R3.fitAll();return}
    world.updateMatrixWorld(true);const C=CFG.camDef[ST.cam],p=world.localToWorld(new THREE.Vector3(...W(...C.p))),t=world.localToWorld(new THREE.Vector3(...W(...C.t)));
    controls.autoRotate=false;controls.minDistance=Math.min(controls.minDistance,p.distanceTo(t)*.9);R3.setPose({p,t});window.__wlLock=true};
  window.__wlCam=camTo;
  const rebuild=()=>{if(!town||!R3.ready)return false;flags();const tw=CFG.towns[ST.town]||CFG.towns[0];$('n1').value=tw[0];$('b1').value=tw[1];syncMD();
    const v=read();town=makeTown(v.mode,v.n1,v.b1,v.n2,v.b2);town.lay=layout(town);try{apply(town)}catch(e){}
    R3.build(town);camTo();window.__wlBuilt=(window.__wlBuilt||0)+1;return true};
  window.__wlSet=o=>{Object.assign(ST,o);sync();if(o.v!=null&&location.hash!=='#v'+ST.v)history.replaceState(null,'','#v'+ST.v);if(o.cam&&Object.keys(o).length===1){camTo();return true}return rebuild()};
  addEventListener('hashchange',()=>{if(parseHash()){sync();rebuild()}else sync()});
  bx.addEventListener('click',e=>{const a=e.target.closest('a.vb');if(a){e.preventDefault();ST.v=+a.dataset.v;history.replaceState(null,'','#v'+ST.v);sync();rebuild();return}
    const b=e.target.closest('[data-tw],[data-sc],[data-cam]');if(!b)return;
    if(b.dataset.tw){ST.town=+b.dataset.tw;sync();rebuild();return}
    if(b.dataset.sc){ST.scene=b.dataset.sc;sync();rebuild();return}ST.cam=b.dataset.cam;sync();camTo()});
  sync();
  {const tw=CFG.towns[ST.town];$('n1').value=tw[0];$('b1').value=tw[1]}syncMD();setMode('one');update();go();
  {let n=0;const w=setInterval(()=>{if(++n>900){clearInterval(w);return}if(window.__R3&&$('mk').hidden&&!R3.busy&&town&&town.lay){clearInterval(w);setTimeout(()=>{camTo();window.__wlReady=1},600)}},100)}
  setTimeout(()=>{$('mk')&&$('mk').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))},300);}
