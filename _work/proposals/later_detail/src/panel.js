/* [later_detail] comparison panel (this page only): cards pick the version by #v0..#v3 (the page reloads with that version's code); item, town, scene and camera are buttons */
if(window.parent!==window){const f0=document.getElementById('fig');if(f0)f0.scrollIntoView=function(){}}
{const CFG=window.__LDCFG,V=window.__LDV,SS=(()=>{try{return JSON.parse(sessionStorage.getItem('ld')||'{}')}catch(e){return {}}})();
  const ST={tp:CFG.topics.some(t=>t.k===SS.tp)?SS.tp:CFG.topics[0].k,town:SS.town|0,scene:SS.scene||'昼',cam:SS.cam||null};
  const TP=()=>CFG.topics.find(t=>t.k===ST.tp);if(!ST.cam||!TP().cams.some(c=>c[0]===ST.cam))ST.cam=TP().cams[0][0];if(ST.town>=TP().towns.length)ST.town=0;
  const save=()=>{try{sessionStorage.setItem('ld',JSON.stringify(ST))}catch(e){}};
  const mk0=makeTown;makeTown=(...a)=>{const T=mk0(...a),t=TP(),e=t.lm&&[...LM,...LMX].find(l=>l.k===t.lm),fx=new Set(T.fx);
    if(e){T.A={...T.A,lm:e};T.lm2=null}if(ST.scene!=='そのまま'){T.time=ST.scene==='夜'?'夜':'昼';T.season=ST.scene==='冬'?'冬':(t.season||'夏')}
    if(T.time!=='昼')fx.delete('rainbow');if(T.time==='夜'&&!T.cv.has('estar'))fx.add('nocloud');T.fx=fx;T.tWhy=`比較用の「${T.season}・${T.time}」`;return T};
  const css=document.createElement('style');css.textContent=`
  .ldp{margin:0 0 10px;background:#f6f3ec;border:1px solid #d9d2c3;border-radius:14px;padding:8px 12px 10px;font:12.5px/1.35 "Zen Maru Gothic","Hiragino Sans","Noto Sans JP",sans-serif;color:#24231f}
  .ldp h2{margin:0 0 6px;font-size:14px;font-weight:900;color:#24231f}
  .ldp .tp{display:flex;flex-wrap:wrap;gap:5px;margin:0 0 8px}.ldp .tp button{font-weight:700}
  .ldp .vs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:5px}
  .ldp .row{display:flex;flex-wrap:wrap;gap:6px 16px;margin-top:8px;align-items:center}
  .ldp .gr{display:flex;flex-wrap:wrap;gap:4px;align-items:center}
  .ldp .gl{font-size:11px;font-weight:700;color:#6a6355;margin-right:2px}
  .ldp button,.ldp a.vb{font:inherit;border:1px solid #cfc7b6;background:#fffdf8;color:#24231f;border-radius:999px;padding:3px 10px;min-height:34px;cursor:pointer;text-decoration:none}
  .ldp [aria-pressed=true],.ldp a.vb[aria-current=true]{background:#24231f;border-color:#24231f;color:#fff}
  .ldp button:focus-visible,.ldp a:focus-visible{outline:3px solid #2f7d4f;outline-offset:2px}
  .ldp .vb{display:block;width:100%;text-align:left;border-radius:10px;padding:6px 8px;min-height:0}
  .ldp .vb b{font-weight:900;display:block}.ldp .vb small{display:block;font-size:11px;opacity:.9;margin-top:1px}
  @media (max-width:760px){.ldp .vs{grid-template-columns:repeat(1,minmax(0,1fr))}}`;
  document.head.appendChild(css);
  const bx=document.createElement('section');bx.className='ldp';bx.setAttribute('aria-label',CFG.title);
  bx.innerHTML=`<h2>${CFG.title}</h2><div class="tp" role="group" aria-label="項目">${CFG.topics.map(t=>`<button type="button" data-tp="${t.k}">${t.label}</button>`).join('')}</div>`+
    `<nav class="vs" aria-label="案" id="ldcards"></nav><div class="row"><div class="gr" role="group" aria-label="町" id="ldtowns"></div>`+
    `<div class="gr" role="group" aria-label="場面"><span class="gl">場面</span>${['昼','夜','冬'].map(t=>`<button type="button" data-sc="${t}">${t}</button>`).join('')}</div>`+
    `<div class="gr" role="group" aria-label="カメラ" id="ldcams"></div></div>`;
  $('fig').before(bx);
  const sync=()=>{const t=TP();$('ldtowns').innerHTML=`<span class="gl">町</span>`+t.towns.map(([n,b,d],i)=>`<button type="button" data-tw="${i}">${d}</button>`).join('');
    $('ldcams').innerHTML=`<span class="gl">カメラ</span>`+t.cams.map(([k,l])=>`<button type="button" data-cam="${k}">${l}</button>`).join('');
    $('ldcards').innerHTML=CFG.cards.map(([v,n])=>`<a class="vb" href="#v${v}"${v===V?' aria-current="true"':''}><b>${v} ${n}</b><small>${t.cards[v]??'1と同じ'}</small></a>`).join('');
    bx.querySelectorAll('[data-tp]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.tp===ST.tp));bx.querySelectorAll('[data-tw]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.tw===ST.town));
    bx.querySelectorAll('[data-sc]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.sc===ST.scene));bx.querySelectorAll('[data-cam]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.cam===ST.cam));save()};
  /* cameras: w = a spot in the town (az from +z), or t = a spot in the landmark's own frame (x right, y up, z toward its street; az from the street side); 'all' is the app's own first view */
  const camTo=()=>{const R3=window.__R3;if(!R3||!R3.dbg)return;const {world,THREE}=R3.dbg(),c=(TP().cams.find(q=>q[0]===ST.cam)||[])[2];if(!c){R3.fitAll();return}
    world.updateMatrixWorld(true);let tl,az=c.az;if(c.w)tl=new THREE.Vector3(...c.w);else{const F=(window.__lgFoc||[]).find(f=>f.k===TP().lm);if(!F){R3.fitAll();return}const f=F.face||0,[x,y,z]=c.t;
      tl=new THREE.Vector3(F.x+x*Math.cos(f)+z*Math.sin(f),F.y+y,F.z-x*Math.sin(f)+z*Math.cos(f));az+=f}
    const off=new THREE.Vector3(Math.cos(c.el)*Math.sin(az),Math.sin(c.el),Math.cos(c.el)*Math.cos(az)).multiplyScalar(c.d);const {controls}=R3.dbg(),wt=world.localToWorld(tl.clone());/* the distance is in the scene's units */
    controls.autoRotate=false;controls.minDistance=Math.min(controls.minDistance,c.d*.9);R3.setPose({p:wt.clone().add(off),t:wt});window.__lgLock=true};
  const rebuild=()=>{if(!town||!R3.ready)return false;window.__lgFoc=[];const tw=TP().towns[ST.town]||TP().towns[0];$('n1').value=tw[0];$('b1').value=tw[1];syncMD();
    const v=read();town=makeTown(v.mode,v.n1,v.b1,v.n2,v.b2);town.lay=layout(town);try{apply(town)}catch(e){}R3.build(town);camTo();window.__lgBuilt=(window.__lgBuilt||0)+1;return true};
  window.__ldSet=o=>{Object.assign(ST,o);if(o.tp){if(o.town==null)ST.town=0;if(o.cam==null)ST.cam=TP().cams[0][0]}sync();if(o.cam&&Object.keys(o).length===1){camTo();return true}return rebuild()};
  window.__ldState=()=>({...ST,v:V});
  addEventListener('hashchange',()=>{const m=location.hash.match(/^#v(\d)$/);if(m&&+m[1]!==V)location.reload()});
  bx.addEventListener('click',e=>{const a=e.target.closest('a.vb');if(a){e.preventDefault();save();if(location.hash===a.getAttribute('href'))return;location.hash=a.getAttribute('href');return}
    const b=e.target.closest('[data-tp],[data-tw],[data-sc],[data-cam]');if(!b)return;
    if(b.dataset.tp){window.__ldSet({tp:b.dataset.tp});return}if(b.dataset.tw){ST.town=+b.dataset.tw;sync();rebuild();return}
    if(b.dataset.sc){ST.scene=b.dataset.sc;sync();rebuild();return}ST.cam=b.dataset.cam;sync();camTo()});
  sync();
  {const tw=TP().towns[ST.town];$('n1').value=tw[0];$('b1').value=tw[1]}syncMD();setMode('one');update();go();
  {let n=0;const w=setInterval(()=>{if(++n>900){clearInterval(w);return}if(window.__R3&&$('mk').hidden&&!R3.busy&&town&&town.lay){clearInterval(w);setTimeout(()=>{camTo();window.__lgReady=1},600)}},100)}
  setTimeout(()=>{$('mk')&&$('mk').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}))},300);}
