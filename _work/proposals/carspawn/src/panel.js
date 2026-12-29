/* [carspawn] comparison panel (this page only): cards pick the variant by #v0..#v4 (and #v2a..#v2c); town, scene, road end and camera are buttons; 「出入りさせる」 sends the nearest car out through the shown road end and back in. */
if(window.parent!==window){const f0=document.getElementById('fig');if(f0)f0.scrollIntoView=function(){}}
{const CFG=window.__CSCFG;
  const ST={v:String(CFG.def),town:0,scene:'昼',cam:'out',end:0};
  const parseHash=()=>{const m=location.hash.match(/^#v(\d[a-z]?)$/);if(m&&CFG.cards.some(c=>c[0]===m[1])&&ST.v!==m[1]){ST.v=m[1];return true}return false};
  parseHash();
  const flags=()=>{window.__CSV=ST.v};flags();
  const mk0=makeTown;makeTown=(...a)=>{const T=mk0(...a),fx=new Set(T.fx);T.time=ST.scene==='夜'?'夜':'昼';T.season=ST.scene==='冬'?'冬':'夏';
    if(T.time!=='昼')fx.delete('rainbow');if(T.time==='夜'&&!T.cv.has('estar'))fx.add('nocloud');T.fx=fx;T.tWhy=`比較用の「${T.season}・${T.time}」`;return T};
  const css=document.createElement('style');css.textContent=`
  .csp{margin:0 0 10px;background:#f6f3ec;border:1px solid #d9d2c3;border-radius:14px;padding:8px 12px 10px;font:12.5px/1.4 "Zen Maru Gothic","Hiragino Sans","Noto Sans JP",sans-serif;color:#24231f}
  .csp h2{margin:0 0 6px;font-size:14px;font-weight:900;color:#24231f;display:flex;align-items:center;gap:8px}
  .csp h2::before{content:'';width:22px;height:12px;border-radius:3px;background:linear-gradient(90deg,#e2483d 0 60%,#3a3d42 60% 72%,#e2483d 72%);border:1px solid #9a9488}
  .csp .vs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:5px}
  .csp .row{display:flex;flex-wrap:wrap;gap:6px 16px;margin-top:8px;align-items:center}
  .csp .gr{display:flex;flex-wrap:wrap;gap:4px;align-items:center}
  .csp .gl{font-size:11px;font-weight:700;color:#6a6355;margin-right:2px}
  .csp button,.csp a.vb{font:inherit;border:1px solid #cfc7b6;background:#fffdf8;color:#24231f;border-radius:999px;padding:3px 10px;min-height:34px;cursor:pointer;text-decoration:none}
  .csp [aria-pressed=true],.csp a.vb[aria-current=true]{background:#24231f;border-color:#24231f;color:#fff}
  .csp button:focus-visible,.csp a:focus-visible{outline:3px solid #2f7d4f;outline-offset:2px}
  .csp a.vb{display:block;width:100%;text-align:left;border-radius:10px;padding:6px 8px;min-height:0}
  .csp.fs{margin:10px 0;display:grid;gap:6px}.csp.fs figure{margin:0}.csp.fs figcaption{font-size:11px;font-weight:700;color:#6a6355;margin-bottom:2px}.csp.fs .sc{overflow-x:auto}.csp.fs img{display:block;height:auto;width:100%;min-width:720px;border-radius:8px}
  .csp .vb b{font-weight:900;display:block}.csp .vb small{display:block;font-size:11px;opacity:.92;margin-top:2px}.csp .vb i{display:block;font-style:normal;font-size:10.5px;opacity:.75;margin-top:3px}
  @media (max-width:900px){.csp .vs{grid-template-columns:repeat(2,minmax(0,1fr))}}
  @media (max-width:520px){.csp .vs{grid-template-columns:repeat(1,minmax(0,1fr))}}`;
  document.head.appendChild(css);
  const bx=document.createElement('section');bx.id='csp';bx.className='csp';bx.setAttribute('aria-label',CFG.title);
  bx.innerHTML=`<h2>${CFG.title}</h2><nav class="vs" aria-label="案">${CFG.cards.map(([v,t,d,r])=>`<a class="vb" data-v="${v}" href="#v${v}"><b>${v} ${t}</b><small>${d}</small>${r?`<i>参考：${r}</i>`:''}</a>`).join('')}</nav>`+
    `<div class="row"><div class="gr" role="group" aria-label="町"><span class="gl">町</span>${CFG.towns.map(([n,b,d],i)=>`<button type="button" data-tw="${i}">${d}</button>`).join('')}</div>`+
    `<div class="gr" role="group" aria-label="場面"><span class="gl">場面</span>${['昼','夜','冬'].map(t=>`<button type="button" data-sc="${t}">${t}</button>`).join('')}</div>`+
    `<div class="gr" role="group" aria-label="カメラ"><span class="gl">カメラ</span>${CFG.cams.map(([k,t])=>`<button type="button" data-cam="${k}">${t}</button>`).join('')}<button type="button" data-nx="1">次の端</button></div>`+
    `<div class="gr"><button type="button" data-go="1">出入りさせる</button></div></div>`;
  /* the frame strips go under the live view */const fs=document.createElement('section');fs.className='csp fs';fs.setAttribute('aria-label','コマ送り');
  $('fig').before(bx);$('fig').after(fs);
  const sync=()=>{bx.querySelectorAll('[data-v]').forEach(b=>b.setAttribute('aria-current',ST.v===b.dataset.v));bx.querySelectorAll('[data-tw]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.tw===ST.town));
    bx.querySelectorAll('[data-sc]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.sc===ST.scene));bx.querySelectorAll('[data-cam]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.cam===ST.cam));strips()};
  /* the frame strips of the chosen variant (made on the 海辺 town's first road end, 昼): leaving and coming in seen from beyond the edge, for 0 and 4 also leaving seen from the town; for 2 and 2a-2c close-ups at the same distances and a stacked comparison */
  const strips=()=>{fs.innerHTML=(CFG.strips[ST.v]||[]).map(([f,c])=>`<figure><figcaption>${c}</figcaption><div class="sc"><img src="strips/${f}.jpg" alt="${(CFG.cards.find(x=>x[0]===ST.v)||[])[1]}：${c}（コマ送り）" loading="lazy"></div></figure>`).join('')};
  const end=()=>{const E=(window.__csT||{}).ends||[];return E.length?E[ST.end%E.length]:null};
  /* cameras on the chosen road end: 'out' from beyond the island edge, off to one side (where the cut showed), 'in' from the town looking out along the road */
  const camTo=()=>{const R3=window.__R3;if(!R3||!R3.dbg)return;const {world,THREE,controls}=R3.dbg(),e=end();if(ST.cam==='all'||!e){R3.fitAll();return}
    world.updateMatrixWorld(true);const sc=world.getWorldScale(new THREE.Vector3()).x,o=ST.cam==='out',sx=-e.b,sz=e.a,
      tl=new THREE.Vector3(e.x-e.a*(o?.35:.3),e.y+.1,e.z-e.b*(o?.35:.3)),off=o?new THREE.Vector3(e.a*1.7+sx*.95,1.25,e.b*1.7+sz*.95):new THREE.Vector3(-e.a*1.9+sx*.7,1.0,-e.b*1.9+sz*.7);
    controls.autoRotate=false;controls.minDistance=Math.min(controls.minDistance,off.length()*sc*.9);R3.setPose({p:world.localToWorld(tl.clone().add(off)),t:world.localToWorld(tl.clone())});window.__lgLock=true};
  window.__lgCam=camTo;
  /* the nearest car is sent out through the chosen road end; once it is off the island it comes back in through the same end */
  let demo=null;const send=()=>{const T=window.__csT,e=end();if(!T||!e)return false;let best=null,bd=1e9;T.CARS.forEach(c=>{const d=Math.hypot(c.p.x-e.x,c.p.z-e.z);if(d<bd){bd=d;best=c}});if(!best)return false;
    const din=e.d,c=e.c;best.seg=T.segOf(c,din,din);best.s=0;best.nd=null;best.p=T.pose(best);demo={cs:best,e,out:true};return true};
  window.__csSend=send;
  setInterval(()=>{if(!demo)return;const {cs,e}=demo,T=window.__csT;if(!T||!T.CARS.includes(cs)){demo=null;return}
    if(demo.out&&cs.seg.kind==='in'){const din=T.opp(e.d),sg=T.segOf(e.c,din,din),h=T.DIR[din];cs.seg=T.line([sg.E[0]-h[0]*1.1,sg.E[1]-h[1]*1.1],sg.E,e.c,'in');cs.next=sg;cs.s=0;demo.out=false}
    else if(!demo.out&&!cs.seg.kind)demo=null},50);
  const rebuild=()=>{if(!town||!R3.ready)return false;flags();demo=null;const tw=CFG.towns[ST.town]||CFG.towns[0];$('n1').value=tw[0];$('b1').value=tw[1];syncMD();
    const v=read();town=makeTown(v.mode,v.n1,v.b1,v.n2,v.b2);town.lay=layout(town);try{apply(town)}catch(e){}
    R3.build(town);camTo();window.__lgBuilt=(window.__lgBuilt||0)+1;return true};
  window.__lgSet=o=>{Object.assign(ST,o);if(o.v!=null)ST.v=String(o.v);sync();if(o.v!=null&&location.hash!=='#v'+ST.v)history.replaceState(null,'','#v'+ST.v);if((o.cam||o.end!=null)&&o.v==null&&o.town==null&&!o.scene){camTo();return true}return rebuild()};
  window.__lgState=()=>({...ST,ends:((window.__csT||{}).ends||[]).length});
  addEventListener('hashchange',()=>{if(parseHash()){sync();rebuild()}else sync()});
  bx.addEventListener('click',e=>{const a=e.target.closest('a.vb');if(a){e.preventDefault();ST.v=a.dataset.v;history.replaceState(null,'','#v'+ST.v);sync();rebuild();return}
    const b=e.target.closest('[data-tw],[data-sc],[data-cam],[data-nx],[data-go]');if(!b)return;
    if(b.dataset.go){send();return}
    if(b.dataset.nx){ST.end++;if(ST.cam==='all')ST.cam='out';sync();camTo();return}
    if(b.dataset.tw){ST.town=+b.dataset.tw;ST.end=0;sync();rebuild();return}
    if(b.dataset.sc){ST.scene=b.dataset.sc;sync();rebuild();return}ST.cam=b.dataset.cam;sync();camTo()});
  sync();
  {const tw=CFG.towns[ST.town];$('n1').value=tw[0];$('b1').value=tw[1]}syncMD();setMode('one');update();go();
  {let n=0;const w=setInterval(()=>{if(++n>900){clearInterval(w);return}if(window.__R3&&$('mk').hidden&&!R3.busy&&town&&town.lay){clearInterval(w);setTimeout(()=>{camTo();window.__lgReady=1},600)}},100)}
  setTimeout(()=>{$('mk')&&$('mk').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))},300);}
